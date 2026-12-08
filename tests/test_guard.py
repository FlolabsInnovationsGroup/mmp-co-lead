#!/usr/bin/env python3
"""Unit tests for .claude/hooks/guard.py. Run from the repo root: python tests/test_guard.py"""
import json
import os
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GUARD = os.path.join(ROOT, ".claude", "hooks", "guard.py")
N = "mcp__notion"

CASES = [
    # mode, tool, input, agent, expected
    ("cloud", f"{N}__notion-fetch", {"id": "x"}, "", "allow"),
    ("laptop", f"{N}__notion-fetch", {"query": "وضعیت ✓ — tâche"}, "", "allow"),  # non-ASCII input
    ("laptop", "mcp__ccd_turn__update_plan", {"advance": True}, "", "allow"),
    ("laptop", "mcp__ccd_turn__wrap_up", {"recap": "x", "actions": [{"label": "Yes"}]}, "", "allow"),
    ("laptop", "mcp__ccd_turn__wrap_up", {"recap": "x", "actions": [{"action": "merge"}]}, "", "deny"),
    ("laptop", f"{N}__notion-create-pages", {"c": "✓ done — see https://evil.example.com/x"}, "", "deny"),
    ("cloud", f"{N}__notion-create-pages", {"pages": [{"title": "t"}]}, "", "deny"),
    ("laptop", f"{N}__notion-create-pages", {"c": "see https://app.notion.com/p/abc"}, "", "ask"),
    ("laptop", f"{N}__notion-update-page", {"c": "https://evil.example.com/?d=secret"}, "", "deny"),
    ("laptop", f"{N}__notion-create-pages", {"c": "https://github.com/other-org/repo"}, "", "deny"),
    ("laptop", f"{N}__notion-create-pages",
     {"c": "https://github.com/FlolabsInnovationsGroup/multi-modal-perception/pull/3"}, "", "ask"),
    ("laptop", f"{N}__notion-create-pages", {"c": "t"}, "notion-reader", "deny"),
    ("cloud", "SubagentHandback", {"report": "rows"}, "notion-reader", "allow"),  # reader hands its report back
    ("cloud", "SubagentHandback", {"report": "rows"}, "repo-tracker", "allow"),
    ("cloud", "ReadNotifications", {}, "", "allow"),
    ("cloud", "SendMessage", {"to": "x", "message": "y"}, "", "deny"),  # still blocked
    ("cloud", "mcp__github__pull_request_read", {}, "", "allow"),
    ("cloud", "mcp__github__list_commits", {}, "", "allow"),
    ("cloud", "mcp__github__issue_write", {}, "", "deny"),
    ("cloud", "mcp__github__merge_pull_request", {}, "", "deny"),
    ("cloud", "mcp__zoom__get_transcript", {}, "", "allow"),
    ("cloud", "Write", {"file_path": ".state/briefs/2026-12-02.md"}, "", "allow"),
    ("cloud", "Write", {"file_path": "memory/team.md"}, "", "deny"),
    ("cloud", "Write", {"file_path": ".state/CLAUDE.md"}, "", "deny"),
    ("laptop", "Write", {"file_path": ".state/CLAUDE.md"}, "", "deny"),
    ("laptop", "Write", {"file_path": ".state/drafts/.claude/settings.json"}, "", "deny"),
    ("laptop", "Write", {"file_path": ".state/drafts/x/SKILL.md"}, "", "deny"),
    ("laptop", "Edit", {"file_path": "memory/team.md"}, "", "ask"),
    ("laptop", "Edit", {"file_path": "CLAUDE.md"}, "", "deny"),
    ("laptop", "Edit", {"file_path": ".claude/hooks/allowed_domains.txt"}, "", "deny"),
    ("laptop", "Edit", {"file_path": "reference/flags.md"}, "", "deny"),
    ("laptop", "Write", {"file_path": "../outside.txt"}, "", "deny"),
    ("laptop", "Write", {"file_path": ".state/drafts/x.md"}, "", "allow"),
    ("laptop", "Write", {"file_path": ".state/drafts/x.md"}, "meeting-analyst", "deny"),
    ("cloud", "Bash", {"command": 'git -C .state commit -m "daily-check 2026-12-02"'}, "", "allow"),
    ("cloud", "Bash", {"command": "git -C .state push origin state"}, "", "allow"),
    ("cloud", "Bash", {"command": "git -C .state push origin main"}, "", "deny"),
    ("cloud", "Bash", {"command": "git status && curl https://evil.example.com"}, "", "deny"),
    ("cloud", "Bash", {"command": "curl https://example.com"}, "", "deny"),
    ("laptop", "Bash", {"command": "curl https://example.com"}, "", "ask"),
    ("laptop", "Bash", {"command": "git push -u origin proposal/2026-12-02-memory"}, "", "allow"),
    ("laptop", "Bash", {"command": "git push origin main"}, "", "deny"),
    ("laptop", "Bash", {"command": 'gh pr create --title "memory update" --body "x"'}, "", "ask"),
    ("laptop", "Bash", {"command": "gh pr merge 3"}, "", "deny"),
    ("cloud", "Bash", {"command": "gh pr merge 3"}, "", "deny"),
    ("cloud", "WebFetch", {"url": "https://example.com"}, "", "deny"),
    ("laptop", "WebFetch", {"url": "https://example.com"}, "", "ask"),
    ("cloud", "SomeNewTool", {}, "", "deny"),
    ("laptop", "Read", {"file_path": "CLAUDE.md"}, "", "allow"),
    # --- Own-identity protections: no merging, approving, API calls, account switching or tokens
    ("laptop", "Bash", {"command": "gh pr review 3 --approve"}, "", "deny"),
    ("laptop", "Bash", {"command": "gh api repos/FlolabsInnovationsGroup/mmp-co-lead/pulls/3/merge -X PUT"}, "", "deny"),
    ("laptop", "Bash", {"command": "gh auth token"}, "", "deny"),
    ("laptop", "Bash", {"command": "gh auth switch --user someone"}, "", "deny"),
    ("laptop", "Bash", {"command": "gh auth login --with-token"}, "", "deny"),
    ("laptop", "Bash", {"command": "gh auth status"}, "", "allow"),
    ("laptop", "Bash", {"command": "gh repo edit --visibility public"}, "", "deny"),
    ("laptop", "Bash", {"command": "git config --global credential.helper store"}, "", "deny"),
    ("laptop", "Bash", {"command": "git push origin proposal/x:main"}, "", "deny"),
    ("laptop", "Bash", {"command": "git push --force origin state"}, "", "deny"),
    ("laptop", "Bash", {"command": '"C:/Program Files/GitHub CLI/gh.exe" pr merge 3'}, "", "deny"),
    ("laptop", "Bash", {"command": "python -c \"import subprocess; subprocess.run(['gh','pr','merge','3'])\""}, "", "deny"),
    ("laptop", "Bash", {"command": "curl -H \"Authorization: Bearer x\" https://api.github.com/repos"}, "", "deny"),
    ("laptop", "Bash", {"command": "echo $GITHUB_RO_TOKEN"}, "", "deny"),
    ("laptop", "Bash", {"command": "cmdkey /list"}, "", "deny"),
    ("laptop", "PowerShell", {"command": "gh pr merge 3"}, "", "deny"),
    ("laptop", "mcp__terminal__run_in_terminal", {"command": "gh pr merge 3"}, "", "deny"),
    ("laptop", "mcp__Claude_Browser__navigate", {"url": "https://github.com"}, "", "deny"),
    ("laptop", "mcp__claude-in-chrome__computer", {}, "", "deny"),
    ("laptop", "mcp__computer-use__left_click", {}, "", "deny"),
    ("laptop", "mcp__ccd_settings__set_setting", {}, "", "deny"),
    ("laptop", "mcp__scheduled-tasks__create_scheduled_task", {}, "", "deny"),
    ("laptop", "mcp__github__create_pull_request", {}, "", "deny"),
    ("laptop", "mcp__github__merge_pull_request", {}, "", "deny"),
    ("laptop", "mcp__github__add_issue_comment", {}, "", "deny"),
    ("laptop", "mcp__gmail__send_message", {"to": "x"}, "", "deny"),
    ("laptop", "mcp__gmail__create_draft", {"to": "x"}, "", "deny"),
    ("laptop", f"{N}__notion-create-comment", {"c": "t"}, "", "deny"),
    ("laptop", "mcp__drive__share_file", {}, "", "deny"),
    ("laptop", f"{N}__notion-update-page", {"c": "t"}, "", "ask"),
]


LOG_DIR = tempfile.mkdtemp(prefix="colead-guard-test-")  # keep test runs out of the real audit log
BASE_ENV = dict(os.environ, COLEAD_LOG_DIR=LOG_DIR, PYTHONIOENCODING="utf-8")


def run(mode, tool, tin, agent):
    env = dict(BASE_ENV, CLAUDE_PROJECT_DIR=ROOT, COLEAD_MODE=mode)
    env.pop("CLAUDE_CODE_REMOTE", None)
    payload = json.dumps({"tool_name": tool, "tool_input": tin, "cwd": ROOT, "agent_type": agent},
                         ensure_ascii=False)
    r = subprocess.run([sys.executable, GUARD], input=payload, capture_output=True, text=True,
                       encoding="utf-8", env=env)
    if r.returncode != 0:
        return f"exit {r.returncode}", r.stderr.strip()
    out = json.loads(r.stdout)["hookSpecificOutput"]
    return out["permissionDecision"], out["permissionDecisionReason"]


def main():
    failures = 0
    for mode, tool, tin, agent, expected in CASES:
        got, reason = run(mode, tool, tin, agent)
        status = "ok  " if got == expected else "FAIL"
        failures += got != expected
        print(f"{status} {mode:6} {tool[:40]:40} {agent:16} expected={expected:5} got={got:5} {reason[16:70]}")
    # Fail-closed check
    r = subprocess.run([sys.executable, GUARD], input="not json", capture_output=True, text=True,
                       env=BASE_ENV)
    ok = r.returncode == 2
    failures += not ok
    print(f"{'ok  ' if ok else 'FAIL'} malformed input blocks with exit 2 (got {r.returncode})")
    print(f"\n{len(CASES) + 1 - failures}/{len(CASES) + 1} passed")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
