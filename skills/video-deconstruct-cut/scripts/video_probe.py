#!/usr/bin/env python3
"""Local FFmpeg workflows. Emit one JSON document on stdout."""
import argparse
from fractions import Fraction
import json
import math
import re
import shlex
import subprocess
import sys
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

NUMBER = r"[-+\d.eE]+"


def silence(path, args, duration):
    effect = f"silencedetect=n={args.silence_db}dB:d={args.silence_min},volumedetect"
    log = run(FF + ["-i", path, "-map", "0:a:0", "-af", effect, "-f", "null", "-"]).stderr
    spans = []
    start = None
    for kind, seconds in re.findall(r"silence_(start|end): (" + NUMBER + ")", log):
        t = min(duration, max(0, float(seconds)))
        if kind == "start":
            start = t
        elif start is not None and t > start:
            spans.append([start, t])
            start = None
    if start is not None and start < duration:
        spans.append([start, duration])
    levels = dict(re.findall(r"(mean_volume|max_volume): (\S+) dB", log))
    return spans, levels


def plan(path, duration, spans, audio, args, rate):
    pad = args.pad_ms / 1000
    drops = [(0 if a == 0 else a + pad, duration if duration-b < .001 else b-pad)
             for a, b in spans]
    for pair in args.remove:
        a, b = pair
        if not 0 <= a < b <= duration:
            raise ValueError("Removal must lie within video")
        drops.append(pair)
    keep = []
    cursor = 0
    for a, b in sorted(drops):
        if b <= max(cursor, a):
            continue
        if a > cursor:
            keep.append([cursor, a])
        cursor = b
    if cursor < duration:
        keep.append([cursor, duration])
    if not keep:
        raise ValueError("No material left after cuts")
    parts = []
    count = len(keep)
    fade = .015 if audio else 0
    elapsed = 0
    frames = 0
    for i, (a, b) in enumerate(keep):
        if b-a < .05 and count > 1:
            raise ValueError("Keep shorter than 50 ms. Adjust removals or padding.")
        # Share the overlap equally between adjacent picture edges.
        left = a + (fade/2 if i else 0)
        right = b - (fade/2 if i+1 < count else 0)
        elapsed += right-left
        next_frame = round(elapsed*rate)
        if next_frame <= frames:
            raise ValueError("Segment too short for output frame rate")
        parts.append(f"[0:V:0]trim=start={left:.6f}:end={right:.6f},setpts=PTS-STARTPTS,"
                     f"fps={rate}:round=up,tpad=stop_mode=clone:stop={next_frame-frames},"
                     f"trim=end_frame={next_frame-frames},setpts=N/({rate}*TB)[v{i}]")
        frames = next_frame
        if audio:
            parts.append(f"[0:a:0]aresample=48000:async=1:first_pts=0,apad=whole_dur={duration:.6f},"
                         f"atrim=start={a:.6f}:end={b:.6f},asetpts=PTS-STARTPTS[a{i}]")
    parts.append("".join(f"[v{i}]" for i in range(count)) + f"concat=n={count}:v=1:a=0,setpts=N/({rate}*TB)[v]")
    last = "a0"
    for i in range(1, count) if audio else ():
        parts.append(f"[{last}][a{i}]acrossfade=d=0.015:c1=tri:c2=tri[m{i}]")
        last = f"m{i}"
    cmd = FF + ["-i", path, "-filter_complex", ";".join(parts), "-map", "[v]"]
    if audio:
        cmd += ["-map", f"[{last}]", "-c:a", "aac"]
    cmd += ["-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p",
            "-movflags", "+faststart", "rough-cut.mp4"]
    return dict(output_rate=str(rate), keep_segments=keep, silence=spans, argv=cmd, command=shlex.join(cmd),
                expected_seconds=sum(b-a for a, b in keep)-fade*(count-1))


def analyze(path, out, data, duration, spans, levels, args):
    out.mkdir(parents=True, exist_ok=True)
    if any(out.iterdir()):
        raise ValueError("Choose an empty analysis directory")
    effect = f"select='gt(scene,{args.scene_threshold})',showinfo"
    log = run(FF + ["-i", path, "-map", "0:V:0", "-vf", effect, "-f", "null", "-"]).stderr
    cuts = sorted({float(t) for t in re.findall(r"pts_time:\s*(" + NUMBER + ")", log)
                   if 0 < float(t) < duration})
    boundaries = [0, *cuts, duration]
    sheet = (f"fps=12/{duration}:start_time=0:round=up,scale=480:270:"
             "force_original_aspect_ratio=decrease,pad=480:270:(ow-iw)/2:(oh-ih)/2,"
             "setsar=1,tile=4x3")
    run(FF + ["-i", path, "-map", "0:V:0", "-vf", sheet, "-frames:v", "1",
              "-q:v", "2", str(out/"storyboard.jpg")])
    if not (out/"storyboard.jpg").is_file():
        raise ValueError("No storyboard decoded")
    shots = []
    lines = ["# VIDEO", "", f"{duration:.3f} s | mean shot {duration/(len(cuts)+1):.3f} s",
             "", "![Overview](storyboard.jpg)", "", "## Hook 0–3 s",
             "Visual / verbal / interrupt / payoff:", "", "## Timeline",
             "| ID | In | Out | Evidence | Class | Action | Transition | Audio |",
             "|---|---|---|---|---|---|---|---|"]
    for i, (a, b) in enumerate(zip(boundaries, boundaries[1:]), 1):
        frames = []
        if not args.no_frames:
            # Decode backwards from the desired endpoint by reversing a bounded window.
            for label, t in zip(("start", "mid", "end"), (a, (a+b)/2, b)):
                name = f"{i:05}-{label}.jpg"
                start = max(a, t-1) if label == "end" else t
                vf = "scale=640:-2"
                if label == "end":
                    vf += f",trim=end={b-start:.8f},reverse"
                cmd = FF + ["-ss", f"{start:.8f}", "-i", path, "-map", "0:V:0"]
                run(cmd + ["-vf", vf, "-frames:v", "1", str(out/name)])
                if not (out/name).is_file() and frames:
                    (out/name).write_bytes((out/frames[-1]).read_bytes())
                if not (out/name).is_file():
                    raise ValueError(f"Cannot decode {name}. Check source timestamps.")
                frames.append(name)
        shots.append(dict(id=i, start=a, end=b, frames=frames))
        links = " ".join(f"[{n}]({file})" for n, file in enumerate(frames, 1))
        lines.append(f"| {i} | {a:.6f} | {b:.6f} | {links} | | | | |")
    lines += ["", "## Voice / BGM / SFX / room tone", "", "## Beats and retention",
              "", "## Cast, wardrobe and scene locks", "", "## Remake and delivery"]
    report = dict(metadata=data, boundaries=boundaries, shots=shots, silence=spans,
                  volume_db=levels, storyboard="storyboard.jpg", scene_threshold=args.scene_threshold)
    (out/"VIDEO.md").write_text("\n".join(lines)+"\n", encoding="utf-8")
    (out/"analysis.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    subs = parser.add_subparsers(dest="mode", required=True)
    for mode in ("analyze", "cut-plan"):
        p = subs.add_parser(mode)
        p.add_argument("input_video")
        p.add_argument("--silence-db", type=float, default=-35)
        p.add_argument("--silence-min", type=float, default=.35)
        if mode == "analyze":
            p.add_argument("--out", type=Path, required=True)
            p.add_argument("--scene-threshold", type=float, default=.32)
            p.add_argument("--no-frames", action="store_true")
        else:
            p.add_argument("--pad-ms", type=int, default=80)
            p.add_argument("--remove", type=float, nargs=2, action="append", default=[],
                           metavar=("IN", "OUT"), help="Also excise this source interval in seconds")
            p.add_argument("--manual-only", action="store_true", help="Skip silence removal")
    args = parser.parse_args()
    if not (-150 <= args.silence_db <= 0 and 0 < args.silence_min <= 86400
            and 0 <= getattr(args, "scene_threshold", 0) <= 1
            and 0 <= getattr(args, "pad_ms", 0) <= 60000):
        parser.error("Invalid threshold, minimum or padding")
    path = media(args.input_video)
    data, video, audio = inspect(path)
    if not video:
        raise ValueError("Video stream required")
    duration = float(video.get("duration", data["format"].get("duration", 0)))
    if not 0 < duration < math.inf:
        raise ValueError("Finite video duration required")
    spans, levels = (silence(path, args, duration) if audio and
                     not getattr(args, "manual_only", False) else ([], {}))
    if args.mode == "cut-plan":
        raw_rate = video.get("avg_frame_rate", "0/0")
        if raw_rate in ("0/0", "0/1"):
            raw_rate = video.get("r_frame_rate")
        if not raw_rate or raw_rate == "0/0" or Fraction(raw_rate) <= 0:
            raise ValueError("Cannot determine output cadence")
        return plan(path, duration, spans, audio, args, Fraction(raw_rate))
    return analyze(path, args.out, data, duration, spans, levels, args)


if __name__ == "__main__":
    try:
        print(json.dumps(main(), indent=2, allow_nan=False))
    except (ValueError, KeyError, OSError, OverflowError) as error:
        print(json.dumps({"error": str(error)}), file=sys.stderr)
        sys.exit(1)

