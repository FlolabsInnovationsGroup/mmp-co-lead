# Config patch for the .state sync (proposals of 2026-12-08)

For the lead to apply on a branch and merge through a PR. The agent does not edit these files.
Line numbers are from main at 00b63d5.

## 1. `.claude/hooks/guard.py`

Add one allowlist line in `SAFE_GIT` (after line 61, the `pull` line):

```python
    r"^git -C \.state pull --no-rebase origin " + re.escape(STATE_BRANCH) + r"$",
```

Replace the start of `log()` (line 183) so each machine writes its own file:

```python
def log(entry, name="actions.jsonl"):
    """Append to .state/logs/ (or ./logs/ before the state worktree exists). Never raises."""
    machine = "cloud" if (os.environ.get("COLEAD_MODE", "").lower() == "cloud"
                          or os.environ.get("CLAUDE_CODE_REMOTE", "").lower() == "true") else "laptop"
    name = name.replace(".jsonl", f"-{machine}.jsonl")
    root = project_root()
    # rest unchanged
```

## 2. `.claude/hooks/scan.py` (line 57)

```python
        machine = "cloud" if (os.environ.get("COLEAD_MODE", "").lower() == "cloud"
                              or os.environ.get("CLAUDE_CODE_REMOTE", "").lower() == "true") else "laptop"
        with open(os.path.join(d, f"suspicious-{machine}.jsonl"), "a", encoding="utf-8") as fh:
```

## 3. `.claude/hooks/session_start.py`

Line 91, merge instead of fast-forward only:

```python
        code, msg = git("pull", "--no-rebase", "origin", STATE_BRANCH, cwd=state)
```

Line 150, one health file per machine:

```python
            with open(os.path.join(logs, f"health-{'cloud' if cloud else 'laptop'}.jsonl"), "a", encoding="utf-8") as fh:
```

## 4. `CLAUDE.md`

Start routine, step 2: `In laptop mode run git -C .state pull as well.` becomes
`In laptop mode run git -C .state pull --no-rebase origin state as well.`

End routine, step 3 becomes:
`3. Commit and push .state: git -C .state add -A, git -C .state commit -m "<skill> <date>", git -C .state pull --no-rebase origin state, git -C .state push origin state.`

## Why it works
- Each machine only appends to its own log files, so the remote never changes the file the guard has just written, and git no longer refuses the pull.
- `.state/.gitattributes` (already on the state branch) merges `run-log.md` and `logs/*.jsonl` by keeping both sides, so the merge has no conflicts.
- The old `logs/actions.jsonl`, `health.jsonl` and `suspicious.jsonl` stay as history.

## Test after merging
1. Start a laptop session: the start notes must not show "WARNING: could not update .state".
2. Run any skill: the end routine's pull and push must both succeed.
3. After the next cloud run, start a laptop session again and check the same.
