#!/usr/bin/env python3
"""Co-lead write guard (PreToolUse hook, runs before EVERY tool call).

Policy (see README.md, "Safety layers"):
  * read tools                -> allow
  * writes, cloud mode        -> deny
  * writes, laptop mode       -> ask the lead (after the link check)
  * protected config files    -> deny everywhere
  * reader subagents          -> deny anything that is not a read
  * anything unknown          -> deny (cloud) / ask (laptop)
  * any internal error        -> block (exit 2)

Only standard library. Python 3.8+.
"""
import json
import os
import re
import sys
import datetime
from urllib.parse import urlparse

HOOK_DIR = os.path.dirname(os.path.abspath(__file__))
READER_AGENTS = {"meeting-analyst", "repo-tracker", "notion-reader"}
STATE_BRANCH = os.environ.get("COLEAD_STATE_BRANCH", "state")

# Built-in tools that never change anything outside the session.
SAFE_BUILTINS = {
    "Read", "Grep", "Glob", "LS", "Agent", "Task", "Skill", "ToolSearch",
    "TodoWrite", "TaskCreate", "TaskUpdate", "TaskList", "TaskGet",
    "ExitPlanMode", "EnterPlanMode", "AskUserQuestion",
    "ListMcpResourcesTool", "ReadMcpResourceTool", "ReadMcpResourceDirTool",
    # A subagent returns its report to the main agent with SubagentHandback, and the main agent
    # reads finished background work with ReadNotifications. Both stay inside the session.
    # (Blocking SubagentHandback made every reader subagent end without a report in cloud runs.)
    "SubagentHandback", "ReadNotifications",
}
FILE_WRITE_TOOLS = {"Write", "Edit", "MultiEdit", "NotebookEdit"}
WEB_TOOLS = {"WebFetch", "WebSearch"}

# MCP tool names: mcp__<server>__<tool>. A tool is a READ when its verb is one of these.
READ_VERBS = {"fetch", "search", "get", "list", "query", "find", "read", "view",
              "describe", "download", "lookup", "count", "check"}
# MCP write tools that reach people (messages, comments, shares) are never allowed.
MESSAGE_WORDS = {"send", "reply", "forward", "share", "invite", "publish", "post",
                 "message", "comment", "email", "notify", "draft"}
VENDOR_PREFIXES = {"notion", "zoom", "github", "gh", "google", "drive", "sheets",
                   "calendar", "gmail", "slack", "discord"}

# Paths nobody but the lead may change (relative to the project root).
PROTECTED = ("CLAUDE.md", ".claude/", "reference/", ".github/", ".mcp.json")
INSTRUCTION_FILES = {"claude.md", "claude.local.md", "skill.md", ".mcp.json", "agents.md"}
CLOUD_WRITABLE = (".state/snapshots/", ".state/briefs/", ".state/drafts/",
                  ".state/logs/", ".state/run-log.md")

# Bash: one plain git command, no shell tricks.
SHELL_META = re.compile(r"[;&|<>`\n\r]|\$\(")
MSG = r'"[A-Za-z0-9 _.,:/#()\-]{1,120}"'
SAFE_GIT = [re.compile(p) for p in (
    r"^git( -C \.state)? (status|log|diff|show|branch|rev-parse|remote -v)( [A-Za-z0-9_./:~^@=\- ]*)?$",
    r"^git( -C \.state)? fetch( origin)?( [A-Za-z0-9_./\-]+)?$",
    r"^git( -C \.state)? pull( --ff-only)?( origin [A-Za-z0-9_./\-]+)?$",
    r"^git -C \.state pull --no-rebase origin " + re.escape(STATE_BRANCH) + r"$",
    r"^git worktree (list|add \.state " + re.escape(STATE_BRANCH) + r")$",
    r"^git -C \.state add -A$",
    r"^git -C \.state commit -m " + MSG + r"$",
    r"^git -C \.state push origin " + re.escape(STATE_BRANCH) + r"$",
)]
LAPTOP_GIT = [re.compile(p) for p in (
    r"^git add memory(/[A-Za-z0-9_.\-]+)?$",
    r"^git commit -m " + MSG + r"$",
    r"^git switch (main|-c proposal/[A-Za-z0-9_.\-]+)$",
    r"^git push (-u )?origin proposal/[A-Za-z0-9_.\-]+$",
    r"^gh pr (list|view|status)( [A-Za-z0-9_.#\-= ]*)?$",
    r"^gh auth status$",
)]
LAPTOP_GIT_ASK = [re.compile(p) for p in (
    r"^gh pr create .*$",  # opening a PR is a GitHub write: always ask
)]
# Any other git/gh use, or anything touching credentials or the GitHub API, is denied outright
# (laptop too): merging, approving, `gh api`, switching accounts, reading tokens, pushing to main.
GIT_GH_ANYWHERE = re.compile(r"(^|[\s/\\\"'(])(gh|git)(\.exe)?([\s\"')]|$)", re.IGNORECASE)
CREDENTIAL_WORDS = re.compile(
    r"credential|gh_token|github_token|github_ro_token|auth token|api\.github\.com|"
    r"githubcopilot\.com|\.git-credentials|hosts\.yml|keyring|cmdkey", re.IGNORECASE)

# Tools the co-lead never needs and that could get around the Bash rules or act as the lead
# in a browser or on the desktop. Denied in every mode.
DENIED_TOOLS = [re.compile(p) for p in (
    r"^PowerShell$",
    r"^mcp__terminal__",
    r"^mcp__computer-use__",
    r"^mcp__claude-in-chrome__",
    r"^mcp__Claude_Browser__",
    r"^mcp__ccd_settings__",
    r"^mcp__ccd_session_mgmt__",
    r"^mcp__scheduled-tasks__",
    r"^mcp__ccd_directory__",
)]

URL_RE = re.compile(r"https?://[^\s\"'<>)\]]+", re.IGNORECASE)


def win_path(p):
    """On Windows, turn Git Bash style /c/Users/... into C:/Users/... ."""
    if p and os.name == "nt":
        m = re.match(r"^/([a-zA-Z])(/.*)?$", p)
        if m:
            return m.group(1).upper() + ":" + (m.group(2) or "/")
    return p


def project_root():
    return os.path.realpath(win_path(os.environ.get("CLAUDE_PROJECT_DIR")) or os.getcwd())


def is_cloud():
    return (os.environ.get("COLEAD_MODE", "").lower() == "cloud"
            or os.environ.get("CLAUDE_CODE_REMOTE", "").lower() == "true")


def rel_path(path, cwd):
    """Project-relative path with forward slashes, or None if outside the project."""
    if not path:
        return None
    path = win_path(path)
    base = win_path(cwd) if cwd and os.path.isdir(win_path(cwd)) else project_root()
    full = os.path.realpath(path if os.path.isabs(path) else os.path.join(base, path))
    root = project_root()
    if os.path.normcase(full) != os.path.normcase(root) and not os.path.normcase(full).startswith(
            os.path.normcase(root + os.sep)):
        return None
    return os.path.relpath(full, root).replace("\\", "/")


def starts(rel, prefixes):
    low = rel.lower()
    return any(low == p.lower().rstrip("/") or low.startswith(p.lower()) for p in prefixes)


def mcp_is_read(tool_name):
    short = tool_name.split("__")[-1].lower()
    tokens = [t for t in re.split(r"[-_]", short) if t]
    while tokens and tokens[0] in VENDOR_PREFIXES:
        tokens = tokens[1:]
    if not tokens:
        return False
    return tokens[0] in READ_VERBS or tokens[-1] == "read"


def load_allowed_domains():
    allowed = []
    try:
        with open(os.path.join(HOOK_DIR, "allowed_domains.txt"), encoding="utf-8") as fh:
            for line in fh:
                line = line.split("#", 1)[0].strip().lower()
                if line:
                    allowed.append(line)
    except OSError:
        pass
    return allowed


def bad_links(payload):
    """URLs in the payload whose host (and path prefix, if given) is not allowlisted."""
    allowed = load_allowed_domains()
    bad = []
    for url in URL_RE.findall(json.dumps(payload, ensure_ascii=False)):
        url = url.rstrip(".,;:")
        p = urlparse(url)
        host = (p.hostname or "").lower()
        path = p.path.lower()
        ok = False
        for entry in allowed:
            dom, _, pre = entry.partition("/")
            if host == dom or host.endswith("." + dom):
                if not pre or path.startswith("/" + pre):
                    ok = True
                    break
        if not ok:
            bad.append(url)
    return bad


def log(entry, name="actions.jsonl"):
    """Append to .state/logs/ (or ./logs/ before the state worktree exists). Never raises."""
    machine = "cloud" if (os.environ.get("COLEAD_MODE", "").lower() == "cloud"
                          or os.environ.get("CLAUDE_CODE_REMOTE", "").lower() == "true") else "laptop"
    name = name.replace(".jsonl", f"-{machine}.jsonl")
    root = project_root()
    d = os.environ.get("COLEAD_LOG_DIR") or (
        os.path.join(root, ".state", "logs") if os.path.isdir(os.path.join(root, ".state"))
        else os.path.join(root, "logs"))
    try:
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, name), "a", encoding="utf-8") as fh:
            fh.write(json.dumps(entry, ensure_ascii=False) + "\n")
    except OSError:
        pass


def now():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def decide(data):
    tool = data.get("tool_name", "")
    tin = data.get("tool_input") or {}
    cwd = data.get("cwd")
    agent = data.get("agent_type") or ""
    cloud = is_cloud()
    write_verdict = "deny" if cloud else "ask"

    # 1. Reader subagents may only read.
    reader = agent in READER_AGENTS

    if any(r.match(tool) for r in DENIED_TOOLS):
        return "deny", "this tool is never available to the co-lead (terminal, browser, desktop or app control)"

    if tool in SAFE_BUILTINS:
        return "allow", "read-only tool"

    # Claude desktop app's task list and next-step box: display only, no external effect.
    # App action buttons (commit, create_pr, merge, ...) are not allowed in the next-step box.
    if tool == "mcp__ccd_turn__update_plan":
        return "allow", "task list display"
    if tool == "mcp__ccd_turn__wrap_up":
        acts = tin.get("actions") if isinstance(tin, dict) else None
        if isinstance(acts, list) and any(isinstance(a, dict) and a.get("action") for a in acts):
            return "deny", "no app action buttons (commit, PR, merge): use plain reply buttons only"
        return "allow", "next-step box display"

    if tool.startswith("mcp__"):
        if mcp_is_read(tool):
            return "allow", "MCP read"
        if reader:
            return "deny", f"subagent '{agent}' is read-only"
        if tool.lower().startswith("mcp__github__"):
            return "deny", "GitHub writes are off: the agent only reads GitHub (PRs go through gh pr create)"
        tokens = set(re.split(r"[-_]", tool.split("__")[-1].lower()))
        if tokens & MESSAGE_WORDS:
            return "deny", "the co-lead never sends, shares or comments: draft it and the lead sends it"
        links = bad_links(tin)
        if links:
            return "deny", ("link not on the allowlist (.claude/hooks/allowed_domains.txt): "
                            + ", ".join(links[:3]) + ". Remove it, or the lead adds the domain.")
        if cloud:
            return "deny", "cloud runs are read-and-draft only: write it to .state/drafts/ instead"
        return "ask", "WRITE to an external system. Check the preview before approving."

    if tool in FILE_WRITE_TOOLS:
        if reader:
            return "deny", f"subagent '{agent}' is read-only"
        path = tin.get("file_path") or tin.get("notebook_path")
        rel = rel_path(path, cwd)
        if rel is None:
            return "deny", "writes outside the agent repo are not allowed"
        # Claude Code loads CLAUDE.md, .claude/ and skills from sub-folders too (e.g. .state/CLAUDE.md),
        # so instruction files are protected wherever they appear.
        base = rel.lower().rsplit("/", 1)[-1]
        if starts(rel, PROTECTED) or base in INSTRUCTION_FILES or "/.claude/" in "/" + rel.lower():
            return "deny", ("protected file: only the lead changes it, via a GitHub PR. "
                            "Put your proposal in .state/drafts/config-proposals.md")
        if cloud:
            if starts(rel, CLOUD_WRITABLE):
                return "allow", "cloud writes to its own notebook"
            return "deny", "cloud runs may only write under .state/ (snapshots, briefs, drafts, logs, run-log.md)"
        if rel.startswith(".state/"):
            return "allow", "laptop writes to the state notebook"
        if rel.startswith("memory/"):
            return "ask", "MEMORY change: memory is read at the start of every run. Check it."
        return "ask", "file change inside the agent repo"

    if tool == "Bash":
        cmd = (tin.get("command") or "").strip()
        if reader:
            return "deny", f"subagent '{agent}' may not run commands"
        if SHELL_META.search(cmd):
            return "deny", "one plain command only: no ; & | > < backticks or $( )"
        if CREDENTIAL_WORDS.search(cmd):
            return "deny", "commands touching credentials, tokens or the GitHub API are never allowed"
        if any(r.match(cmd) for r in SAFE_GIT):
            return "allow", "allowlisted git command"
        if not cloud and any(r.match(cmd) for r in LAPTOP_GIT):
            return "allow", "allowlisted laptop git command"
        if not cloud and any(r.match(cmd) for r in LAPTOP_GIT_ASK):
            links = bad_links(cmd)
            if links:
                return "deny", "link not on the allowlist: " + ", ".join(links[:3])
            return "ask", "GITHUB WRITE (opens a PR). Check title and body."
        if GIT_GH_ANYWHERE.search(cmd):
            return "deny", ("git/gh command outside the allowlist (merging, approving, gh api, "
                            "switching accounts and pushing to main are never allowed)")
        return write_verdict, "command is not on the allowlist"

    if tool in WEB_TOOLS:
        if reader or cloud:
            return "deny", "web access is off in cloud runs and for reader subagents"
        return "ask", "web request: check the URL does not carry project data"

    # Unknown tool.
    if reader:
        return "deny", f"unknown tool for read-only subagent '{agent}'"
    return write_verdict, "unknown tool: blocked by default"


def main():
    raw = sys.stdin.read()
    data = json.loads(raw) if raw.strip() else {}
    verdict, reason = decide(data)
    if verdict != "allow" or not data.get("tool_name", "").startswith(("Read", "Grep", "Glob")):
        log({
            "ts": now(),
            "mode": "cloud" if is_cloud() else "laptop",
            "agent": data.get("agent_type") or "main",
            "tool": data.get("tool_name"),
            "verdict": verdict,
            "reason": reason,
            "input_preview": json.dumps(data.get("tool_input"), ensure_ascii=False)[:300],
        })
    print(json.dumps({"hookSpecificOutput": {
        "hookEventName": "PreToolUse",
        "permissionDecision": verdict,
        "permissionDecisionReason": "[co-lead guard] " + reason,
    }}))
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as exc:  # fail closed
        sys.stderr.write(f"[co-lead guard] internal error, blocking: {exc}\n")
        sys.exit(2)
