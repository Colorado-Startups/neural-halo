#!/usr/bin/env bash
# PostToolUse router: run the voice gate on a file Claude just wrote.
#
# Wired in .claude/settings.json under PostToolUse, matcher "Write|Edit".
# Delegates all rule grading to .claude/hooks/pm-check-voice.sh.
# Exit is always 0.

set -uo pipefail

HOOK_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

payload="$(cat)"

path="$(printf '%s' "$payload" | python3 -c '
import json, sys
try:
    data = json.load(sys.stdin)
except Exception:
    print(""); raise SystemExit
ti = data.get("tool_input") or {}
print(ti.get("file_path") or ti.get("notebook_path") or "")
' 2>/dev/null)"

[ -n "$path" ] || exit 0
[ -r "$path" ] || exit 0

script="$HOOK_DIR/pm-check-voice.sh"
if [ -r "$script" ]; then
  out="$(bash "$script" "$path" 2>&1)" || true
  out="$(printf '%s\n' "$out" \
    | grep -vE ': clean$|: [0-9]+ FAIL, [0-9]+ WARN$' || true)"
  if [ -n "$out" ]; then
    # Claude Code ignores stderr on exit 0 for PostToolUse; emit additionalContext JSON on stdout.
    printf '%s' "$out" | python3 -c 'import json, sys; print(json.dumps({"hookSpecificOutput": {"hookEventName": "PostToolUse", "additionalContext": sys.stdin.read()}}))'
  fi
fi

exit 0
