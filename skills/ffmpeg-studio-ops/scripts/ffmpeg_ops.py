#!/usr/bin/env python3
"""Local FFmpeg workflows. Emit one JSON document on stdout."""
import argparse
from contextlib import nullcontext
import json
import math
import re
import os
import subprocess
import sys
import tempfile
from fractions import Fraction
from pathlib import Path


def run(args):
    result = subprocess.run(args, capture_output=True, text=True, errors="replace")
    if result.returncode:
        raise ValueError(result.stderr[-1800:] or f"{args[0]} failed")
    return result


def media(path):
    file = Path(path).resolve()
    if not file.is_file():
        raise ValueError(f"Missing file: {file}")
    return str(file)


def inspect(path):
    data = json.loads(run(["ffprobe", "-v", "error", "-show_format",
                           "-show_streams", "-of", "json", path]).stdout)
    streams = data["streams"]
    video = next((s for s in streams if s["codec_type"] == "video"
                  and not s.get("disposition", {}).get("attached_pic")), None)
    audio = next((s for s in streams if s["codec_type"] == "audio"), None)
    return data, video, audio


FF = ["ffmpeg", "-nostdin", "-hide_banner", "-nostats", "-n"]




def arguments():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dry-run", action="store_true", help="Inspect and plan without encoding")
    sub = parser.add_subparsers(dest="op", required=True)
    for op in ("probe", "loudnorm", "trim", "reframe", "contact-sheet", "social-master", "burn-subs"):
        p = sub.add_parser(op)
        p.add_argument("--dry-run", action="store_true", default=argparse.SUPPRESS)
        p.add_argument("input")
        if op == "burn-subs":
            p.add_argument("subs")
        if op != "probe":
            p.add_argument("output", type=Path)
        if op == "trim":
            for key in ("start", "end"):
                p.add_argument("--"+key, type=float, required=True)
            p.add_argument("--copy", action="store_true")
        elif op == "loudnorm":
            for key, default in (("i", -14), ("tp", -1), ("lra", 11)):
                p.add_argument("--target-"+key, type=float, default=default)
        elif op == "reframe":
            p.add_argument("--aspect", choices=["9:16", "16:9", "1:1"], required=True)
            p.add_argument("--mode", choices=["crop", "blur", "pad"], required=True)
        elif op == "contact-sheet":
            for key, default in (("cols", 4), ("rows", 3), ("width", 1920)):
                p.add_argument("--"+key, type=int, default=default)
        elif op == "social-master":
            p.add_argument("--preset", choices=["youtube", "reels", "x"], default="youtube")
            p.add_argument("--hw", choices=["auto", "off"], default="auto")
    return parser.parse_args()


def measure(path, target, report):
    cmd = FF + ["-i", path, "-map", "0:a:0", "-af", target+":print_format=json",
                "-f", "null", "-"]
    report["commands"].append(cmd)
    if report["dry_run"]:
        return {}
    log = run(cmd).stderr
    return json.loads(log[log.rindex("{"):log.rindex("}")+1])


def layout(aspect, mode):
    w, h = {"9:16": (1080, 1920), "16:9": (1920, 1080), "1:1": (1080, 1080)}[aspect]
    fill = f"scale={w}:{h}:force_original_aspect_ratio=increase,crop={w}:{h}"
    fit = f"scale={w}:{h}:force_original_aspect_ratio=decrease:force_divisible_by=2"
    graph = {"crop": fill, "pad": fit+f",pad={w}:{h}:(ow-iw)/2:(oh-ih)/2",
             "blur": f"split[bg][fg];[bg]{fill},gblur=sigma=30[b];"
                     f"[fg]{fit}[f];[b][f]overlay=(W-w)/2:(H-h)/2"}[mode]
    return "scale=trunc(iw*sar/2)*2:ih,setsar=1,"+graph+",setsar=1"


def encoders(auto):
    if auto:
        available = run(["ffmpeg", "-hide_banner", "-encoders"]).stdout
        for name in ("h264_videotoolbox", "h264_nvenc", "h264_vaapi"):
            if name in available and (name != "h264_vaapi" or Path("/dev/dri/renderD128").exists()):
                yield name, ["-b:v", "8M"]
    yield "libx264", ["-crf", "18", "-preset", "medium"]


def main():
    a = arguments()
    src = media(a.input)
    data, v, audio = inspect(src)
    op = a.op
    report = dict(operation=op, dry_run=a.dry_run, source=data, commands=[])
    if op == "probe":
        if v:
            cmd = FF + ["-i", src, "-map", "0:V:0", "-vf", "vfrdet", "-f", "null", "-"]
            report["commands"].append(cmd)
            if not a.dry_run:
                report["cadence"] = re.findall(r"VFR:.*", run(cmd).stderr)[-1:]
        return report
    out = a.output.absolute()
    if out.exists() or out.is_symlink() or not out.parent.is_dir():
        raise ValueError("Use a fresh output in an existing directory")
    if not v and op not in ("loudnorm", "trim"):
        raise ValueError("Video required")
    if not (audio or v):
        raise ValueError("No playable stream")
    duration = float(data["format"].get("duration", 0))
    base = FF + ["-i", src]
    maps = ["-map", "0:V:0?", "-map", "0:a:0?"]
    vf = ""
    af = ""
    copy = getattr(a, "copy", False)
    sheet = op == "contact-sheet"
    social = op == "social-master"
    normalize = op == "loudnorm" or (social and audio)
    if op == "trim":
        if not 0 <= a.start < a.end <= (duration or math.inf) or not math.isfinite(a.end):
            raise ValueError("Invalid trim range")
        base = FF + ["-ss", str(a.start), "-i", src, "-t", str(a.end-a.start)]
        if copy:
            report["warning"] = "Stream copy may retain frames from the preceding keyframe"
    elif op == "reframe":
        vf = layout(a.aspect, a.mode)
    elif social:
        aspect = {"youtube": "16:9", "reels": "9:16", "x": "1:1"}[a.preset]
        vf = layout(aspect, "pad")+",fps=30"
    elif sheet:
        if min(a.cols, a.rows, a.width) < 1 or a.cols*a.rows > 400 or duration <= 0:
            raise ValueError("Need positive duration and 1 to 400 tiles")
        w = a.width // a.cols
        h = 2*round(w*9/32)
        if w < 16 or a.width > 16384 or h*a.rows > 16384:
            raise ValueError("Invalid sheet dimensions")
        vf = (f"fps={a.cols*a.rows}/{duration}:start_time=0:round=up,"
              f"scale={w}:{h}:force_original_aspect_ratio=decrease,"
              f"pad={w}:{h}:(ow-iw)/2:(oh-ih)/2,setsar=1,tile={a.cols}x{a.rows},"
              f"pad={a.width}:{h*a.rows}")
        maps = ["-map", "0:V:0", "-frames:v", "1", "-q:v", "2"]
    if normalize:
        if not audio:
            raise ValueError("Audio required")
        i, tp, lra = (-14, -1, 11) if social else (a.target_i, a.target_tp, a.target_lra)
        if not (-70 <= i <= -5 and -9 <= tp <= 0 and 1 <= lra <= 50):
            raise ValueError("Targets outside loudnorm range")
        target = f"aresample=48000,aformat=channel_layouts=stereo,loudnorm=I={i}:TP={tp}:LRA={lra}"
        first = measure(src, target, report)
        report["pass1"] = first
        af = target
        for key, field in zip(("measured_I", "measured_TP", "measured_LRA", "measured_thresh", "offset"),
                              ("input_i", "input_tp", "input_lra", "input_thresh", "target_offset")):
            if first and not math.isfinite(float(first[field])):
                raise ValueError("Cannot normalize silent or unmeasurable audio")
            af += f":{key}={first.get(field, '{'+field+'}')}"
        af += ":linear=true:print_format=json,aresample=48000"
    stage = nullcontext(out.parent) if a.dry_run else tempfile.TemporaryDirectory(dir=out.parent)
    with stage as folder:
        tmp = Path(folder)/("render"+out.suffix)
        if op == "burn-subs":
            subs = Path(media(a.subs))
            if subs.suffix.lower() not in (".srt", ".ass"):
                raise ValueError("Expected SRT or ASS")
            alias = Path(folder)/("captions"+subs.suffix.lower())
            if not a.dry_run:
                alias.symlink_to(subs)
            vf = "subtitles="+alias.name
            report["subtitle_source"] = str(subs)
        for codec, opts in encoders(social and a.hw == "auto"):
            cmd = base + maps
            filters = vf
            if sheet:
                cmd += ["-f", "image2"]
            elif copy:
                cmd += ["-c", "copy"]
            else:
                if v and op == "loudnorm":
                    cmd += ["-c:v", "copy"]
                elif v:
                    if codec == "h264_vaapi":
                        cmd = FF + ["-vaapi_device", "/dev/dri/renderD128"] + cmd[len(FF):]
                        filters += ",format=nv12,hwupload"
                    else:
                        cmd += ["-pix_fmt", "yuv420p"]
                    cmd += ["-c:v", codec] + opts
                if audio:
                    cmd += ["-c:a", "pcm_s16le" if out.suffix.lower()==".wav" else "aac", "-ar", "48000"]
                    if af:
                        cmd += ["-af", af]
                if out.suffix.lower() in (".mp4", ".m4a", ".mov"):
                    cmd += ["-movflags", "+faststart"]
            if filters:
                cmd += ["-vf", filters]
            cmd.append(str(out if a.dry_run else tmp))
            report["commands"].append(cmd)
            if a.dry_run:
                return report
            try:
                result = subprocess.run(cmd, cwd=folder, capture_output=True, text=True, errors="replace")
                if result.returncode or not tmp.is_file():
                    raise ValueError(result.stderr[-1200:])
                break
            except ValueError as error:
                if codec == "libx264":
                    raise
                report.setdefault("fallbacks", []).append([codec, str(error)])
                tmp.unlink(missing_ok=True)
        if normalize:
            report["pass2"] = json.loads(result.stderr[result.stderr.rindex("{"):result.stderr.rindex("}")+1])
            final = measure(str(tmp), target, report)
            report["loudness"] = final
            if abs(float(final["input_i"])-i) > .5 or float(final["input_tp"]) > tp:
                report["warning"] = "Encoded loudness or peak outside target"
        info, picture, sound = inspect(str(tmp))
        report["output"] = info
        if (v and not picture) or (audio and not sheet and not sound):
            raise ValueError("Expected stream missing")
        if social and (picture["pix_fmt"] != "yuv420p" or Fraction(picture["avg_frame_rate"]) != 30):
            raise ValueError("Unexpected social master format")
        if social or op == "reframe":
            expected = {"9:16": (1080, 1920), "16:9": (1920, 1080), "1:1": (1080, 1080)}
            if (picture["width"], picture["height"]) != expected[aspect if social else a.aspect]:
                raise ValueError("Incorrect canvas size")
        if not sheet:
            goal = a.end-a.start if op == "trim" else duration
            actual = float(info["format"].get("duration", 0))
            if goal and abs(actual-goal) > .1:
                report["duration_warning"] = {"expected": goal, "actual": actual}
        os.link(tmp, out)
        report["output"]["format"]["filename"] = str(out)
    return report


if __name__ == "__main__":
    try:
        print(json.dumps(main(), indent=2, allow_nan=False))
    except (ValueError, KeyError, OSError, OverflowError) as error:
        print(json.dumps({"error": str(error)}), file=sys.stderr)
        sys.exit(1)

