#!/usr/bin/env bash
# Runs a hook script with a real Python 3 (works in Git Bash on Windows and on Linux cloud runs).
# If no Python 3 is found, the guard must fail CLOSED: exit 2 blocks the tool call.
script="$(dirname "$0")/$1"
# Claude Code talks to hooks in UTF-8. Windows Python would otherwise use the local code page
# (e.g. cp1256) and crash on characters such as the check mark in run-log lines.
export PYTHONIOENCODING=utf-8
for py in python3 python; do
  if command -v "$py" >/dev/null 2>&1 && "$py" -c 'import sys; sys.exit(0 if sys.version_info >= (3, 8) else 1)' >/dev/null 2>&1; then
    exec "$py" "$script"
  fi
done
if command -v py >/dev/null 2>&1; then
  exec py -3 "$script"
fi
echo "[co-lead] Python 3 not found: blocking for safety. Install Python 3.8+." >&2
exit 2
