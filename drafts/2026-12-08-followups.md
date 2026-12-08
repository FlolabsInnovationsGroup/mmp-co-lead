# Follow-up drafts: 2026-12-08

Drafts only. Nothing has been sent. The lead sends them on Discord after editing.

## Current draft

```json
{"to": "Arsema Mandefro Zegeye", "discord": "TBD", "reason_flag": "PR_CHECK_FAILING",
 "text": "Hi Arsema! Automatic checks on PR #21 are green now, nice. Two things still stop me from merging it:\n\n1. The Claude AI review job fails with \"Could not fetch an OIDC token\" because the action gets no GitHub token. Could you add `github_token: ${{ github.token }}` under `with:` in the \"Run Claude PR review\" step of `.github/workflows/pr-gate.yml`? Please also check that the `ANTHROPIC_API_KEY` repo secret is set. If the next run says the briefing comment was not found, it is because `--disallowedTools` blocks all Bash, so Claude cannot post its comment: allow only `Bash(gh pr comment:*)`, `Bash(gh pr diff:*)`, `Bash(gh pr view:*)` and `mcp__github_inline_comment__create_inline_comment`, and drop `Bash` from the disallowed list.\n\n2. The scheduled Claude PR reviewer is turned off. Could you turn it back on and tell me once it is running?\n\nFailing run: https://github.com/FlolabsInnovationsGroup/multi-modal-perception/actions/runs/48058548390/job/147450720879?pr=21\nPR: https://github.com/FlolabsInnovationsGroup/multi-modal-perception/pull/21\n\nThanks!",
 "sources": ["PR 21 Claude AI review job log, screenshots from the lead 2026-12-08", ".github/workflows/pr-gate.yml at 0819679 on chore/pr-review-gate (read live 2026-12-08)", "scheduled reviewer is off: the lead, in chat 2026-12-08 (not checked by the co-lead)"]}
```

## Superseded

The earlier Arsema draft about `test_symlinks_are_not_followed` is no longer needed: Automatic checks on PR 21 are green (Actions screenshots from the lead, 2026-12-08). Patch kept for reference:

```python
@pytest.mark.skipif(sys.platform == "win32", reason="symlink creation requires extra privileges")
def test_symlinks_are_not_followed(tmp_path):
    scan_root = tmp_path / "repo"
    scan_root.mkdir()
    target = tmp_path / "outside"  # outside the scanned folder
    target.write_text("ghp_" + ("c" * 36), encoding="utf-8")
    link = scan_root / "alias.py"
    link.symlink_to(target)

    assert scanner.scan_tree(scan_root) == []
```
