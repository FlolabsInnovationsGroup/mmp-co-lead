# GitHub security and quality rules (GitHub Team plan, organization FlolabsInnovationsGroup)

Branch protection is one layer. This is the full list, in the order to apply it.
**[verify]** marks things I could not confirm for your exact plan; check them in the GitHub UI.

## 0. Finding (2026-12-04): org base permission is **Admin**

GitHub's "Mixed roles … because of base permission" on org members (e.g. on `multi-modal-perception`)
means every **org member** is Admin on **every** org repo. An Admin can edit or turn off rulesets, change
settings, add people and delete the repo, so every ruleset below is advisory for org members until this
changes. Outside collaborators are not affected.

**Fix (org owner), in this order, so nobody loses access:**
1. Create a team per project (e.g. "Multimodal Perception"), add its members, give the team **Write** on
   its repos. Do the same for every other team's repos (check with those leads first).
2. Member privileges → **Base permissions → Read** (or No permission).
3. Check a few members' access pages: "Mixed roles" warnings should be gone.

Until then: keep the agent repo out of reach of org-wide admins (see SETUP step D0), and keep the bot
an outside collaborator.

## 1. Organization settings (Settings → org)

| Setting | Value | Why |
|---|---|---|
| Authentication security → Require two-factor authentication | On | Stolen passwords alone can't push code |
| Member privileges → Base permissions | **Read** (or No permission). **Currently Admin: see section 0** | People get write only on repos they work on |
| Member privileges → Repository creation | Private only / admins | Prevents accidental public repos |
| Member privileges → Forking of private repos | Off | Keeps code inside the org |
| Third-party / GitHub Apps → install policy | Owners approve; "Only select repositories" | The Claude GitHub App gets **only** `mmp-co-lead` |
| Personal access tokens → fine-grained tokens | Require approval; max lifetime 90 days | You see every token that can touch org repos |
| Actions → General → Allowed actions | GitHub-made + verified creators, or an explicit list | Blocks random third-party actions |
| Actions → Workflow permissions | **Read repository contents** (default `GITHUB_TOKEN` read-only) | A compromised workflow cannot push |
| Actions → Fork PR workflows | Require approval for all outside collaborators | |
| Audit log | Review monthly (`/monthly-tidy` reminds you) | Shows App, token and ruleset changes |

## 2. Product repo `multi-modal-perception`

| Rule | Where | Notes |
|---|---|---|
| Ruleset on `main` | Settings → Rules → Rulesets → New → **Import** `product-repo-main.ruleset.json` | PR required, **1 approval**, code-owner review, re-approval after new pushes, conversations resolved, no force-push/delete, `secret-scan` must pass |
| Bypass list | **Empty** | Nobody (including admins) skips review. If you must hotfix, temporarily disable, then re-enable |
| CODEOWNERS | copy `product-repo/.github/CODEOWNERS` | Add a **second technical reviewer**: GitHub won't let you approve your own PRs, and it removes you as the only bottleneck |
| PR template | copy `product-repo/.github/PULL_REQUEST_TEMPLATE.md` | The **Notion task link** in every PR powers the co-lead's "Done without code" check |
| Secret scan in CI | copy `product-repo/.github/workflows/secret-scan.yml` | Free gitleaks scan. GitHub's own Secret Protection and Code Security are **paid add-ons** for private repos on Team [verify current pricing] |
| One-off history scan | run gitleaks once on the full history (setup step G3) | Your notes mention credential confusion in the deploy pipeline: check nothing was committed. Rotate any key it finds |
| Dependabot alerts + security updates | Settings → Code security → enable both; copy `dependabot.yml` | Free for private repos |
| Merge button | Allow **squash** only; auto-delete head branches | Clean history, no leftover branches |
| Tests in CI | add a `tests` job when the repo has tests, then add `tests` to the required checks | Quality gate. I did not write it because I have not seen the repo's stack yet |
| Deployment secrets | Store per environment (Settings → Environments), never in code | Required reviewers on environments for private repos may need Enterprise [verify] |
| Collaborator access | Team members: **Write**; only you: Admin/Maintain | Write can open PRs but rulesets stop direct pushes to `main` |

## 3. Agent repo `mmp-co-lead`

| Rule | Where | Notes |
|---|---|---|
| Ruleset on `main` | Import `agent-repo-main.ruleset.json` | PR required, **1 approval from a code owner (you)**, re-approval after any new push, linear history, no force-push/delete. Bypass: **Repository admin, "for pull requests only"** (so you can merge your own config PRs; nobody can push to `main` directly) |
| Ruleset on `state` | Import `agent-repo-state.ruleset.json` | No force-push/delete, so the history of every snapshot is kept |
| CODEOWNERS | `.github/CODEOWNERS` (replace the username) | You are the required approver |
| Access | You: Admin. **Bot: Write.** Nobody else | It holds team notes |
| Bot account | **Outside collaborator** (never an org member while the base permission is Admin): **Write** here, **Read** on the product repo, nothing else. Fine-grained tokens if the org allows them for outside collaborators, otherwise classic `repo` tokens; 90-day expiry | The agent never uses your login. GitHub never lets the bot approve its own PRs, and it can't merge without your approval |
| Claude GitHub App | Installed on **this repo only** | Cloud runs can't push anywhere else |
| Notifications | Watch → All activity | You see every push to `state` and every proposal PR |

### Who can do what

| Actor | Push `state` / `proposal/*` | Push `main` | Approve a PR | Merge a PR |
|---|---|---|---|---|
| Laptop agent (as the bot) | Yes | **No** (ruleset) | **No** (GitHub: authors can't approve; guard denies `gh pr review`) | **No** (needs your approval; guard denies `gh pr merge` / `gh api`) |
| Cloud runs (Claude GitHub App, on your behalf) | Yes | **No** (ruleset: direct pushes blocked even for bypass) | Guard denies; no `gh`, no web access | Guard denies. **Residual:** the app acts as you, and you are on the PR-only bypass list, so this rests on the guard [verify after setup with test G6] |
| You | Yes | Only by merging a PR | Yes (not your own PRs) | Yes |

Your personal GitHub login is never stored where the agent can use it: `gh` on the laptop is logged in as
the bot, the repo's own git settings use only the bot's credentials, and the guard denies `gh auth`,
`git config`, credential commands, terminal, browser and desktop-control tools.

### Why no "restrict file paths" push ruleset?
Push rulesets apply to every branch, including the ones you use to change `CLAUDE.md` yourself, so they
would block you too. Instead: config only loads from `main` (PR-gated), the guard blocks instruction
files anywhere, and the session-start check warns if a `CLAUDE.md`/`.claude/` ever appears in `state`.
