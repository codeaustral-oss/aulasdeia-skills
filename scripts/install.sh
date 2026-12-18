#!/usr/bin/env bash
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
SKILLS_DIR="$REPO_ROOT/skills"
DRY_RUN=0
UNINSTALL=0

for arg in "$@"; do
  case "$arg" in
    --dry-run) DRY_RUN=1 ;;
    --uninstall) UNINSTALL=1 ;;
    -h|--help)
      echo "Usage: $(basename "$0") [--dry-run] [--uninstall]"
      echo "Links every skill in $SKILLS_DIR into Antigravity, Claude Code, Codex, and OpenCode."
      exit 0
      ;;
    *)
      echo "Unknown option: $arg" >&2
      exit 2
      ;;
  esac
done

TARGETS=(
  "$HOME/.gemini/config/skills"
  "$HOME/.claude/skills"
  "$HOME/.codex/skills"
  "$HOME/.config/opencode/skills"
)

if [[ ! -d "$SKILLS_DIR" ]]; then
  echo "No skills/ directory at $SKILLS_DIR" >&2
  exit 1
fi

linked=0
skipped=0
removed=0

for skill_path in "$SKILLS_DIR"/*; do
  [[ -d "$skill_path" ]] || continue
  [[ -f "$skill_path/SKILL.md" ]] || continue
  skill_name="$(basename "$skill_path")"

  for target_root in "${TARGETS[@]}"; do
    [[ -d "$target_root" ]] || continue
    dest="$target_root/$skill_name"

    if [[ "$UNINSTALL" -eq 1 ]]; then
      if [[ -L "$dest" && "$(readlink "$dest")" == "$skill_path" ]]; then
        if [[ "$DRY_RUN" -eq 1 ]]; then
          echo "[dry-run] rm $dest"
        else
          rm "$dest"
        fi
        removed=$((removed + 1))
      fi
      continue
    fi

    if [[ -L "$dest" ]]; then
      current="$(readlink "$dest")"
      if [[ "$current" == "$skill_path" ]]; then
        skipped=$((skipped + 1))
        continue
      fi
      echo "WARN: skipping $dest (symlink points elsewhere: $current)" >&2
      skipped=$((skipped + 1))
      continue
    elif [[ -e "$dest" ]]; then
      echo "WARN: skipping $dest (non-symlink already exists)" >&2
      skipped=$((skipped + 1))
      continue
    fi

    if [[ "$DRY_RUN" -eq 1 ]]; then
      echo "[dry-run] ln -s $skill_path $dest"
    else
      ln -s "$skill_path" "$dest"
    fi
    linked=$((linked + 1))
  done
done

if [[ "$UNINSTALL" -eq 1 ]]; then
  echo "Done: removed=$removed (dry_run=$DRY_RUN)"
else
  echo "Done: linked=$linked skipped=$skipped (dry_run=$DRY_RUN)"
fi
