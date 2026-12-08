# Setup checklist

About 3 hours. Do the steps in order; each ends with a **Test**. Don't move on until it passes.
**[verify]** = could not be confirmed from docs; the test tells you.

**Golden rule:** this laptop never holds *your* GitHub login for the agent's use. The agent works as a
separate **bot account** that can push branches to `mmp-co-lead` and read `multi-modal-perception`, and
**cannot approve or merge anything**. Do your own GitHub work in the browser.

## A. Laptop prerequisites ✓ (done 2026-12-02)

| # | Item | Status |
|---|---|---|
| A1 | Claude desktop app's Claude Code ≥ 2.1.295 | ✓ 2.1.330 (the terminal `claude` is 2.1.251 and unused; its `claude update` 403 can be ignored) |
| A2 | Git for Windows | ✓ 2.55 |
| A3 | Python 3.8+ | ✓ 3.12.10 |
| A4 | GitHub CLI `gh` | ✓ 2.106, **not logged in** (keep it that way until step C3) |
| A5 | Docker (for the history secret scan) | ✓ 29.6 |

## B. Bot account and access (you, in the browser, ~30 min)

Use a **separate browser profile** (or a private window) for the bot so you never mix the two logins.

> **Found on 2026-12-04:** the org's **base permission is Admin** (GitHub shows "Mixed roles … because of
> base permission" for org members). Every **org member** is therefore Admin on every org repo, including
> any new private repo, and can edit or switch off rulesets. **Outside collaborators are not affected.**
> So the bot is added as an **outside collaborator**, never as an org member. See step D0 for the agent repo.

| # | Do | Test |
|---|---|---|
| B1 | Sign up a new GitHub account, e.g. `flolabs-colead-bot`. Use an email address you control that isn't on GitHub yet and **verify it**. Password and recovery codes go in your password manager. Profile name: "FloLabs co-lead bot (machine account, owned by <your name>)" | You can log in as the bot; Settings → Emails shows "Verified" |
| B2 | On the bot: Settings → Password and authentication → **enable 2FA** | |
| B3 | **Do not invite the bot to the org.** In `multi-modal-perception` → Settings → Collaborators and teams → **Add people** → the bot → **Read**. Accept the invite as the bot | Listed as "Outside Collaborator · Role: read", **no "Mixed roles" warning** |
| B4 | After step D0: in `mmp-co-lead` → Collaborators → add the bot → **Write**. Accept as the bot | "Outside Collaborator · Role: write", no "Mixed roles" |
| B5 | (Org owner) Org settings → Personal access tokens: allow fine-grained tokens, **require approval**, max 90 days | |

If the bot ever shows **"Mixed roles"**, stop: it has been made an org member and inherits Admin.

## C. Bot tokens (as the bot, ~15 min)

| # | Do | Test |
|---|---|---|
| C1 | As the bot: Settings → Developer settings → **Fine-grained tokens → "co-lead laptop"**. Resource owner: **FlolabsInnovationsGroup**. Repositories: **only `mmp-co-lead`**. Contents **Read and write**, Pull requests **Read and write**. Expiry 90 days. Approve it in org settings. **If the org can't be chosen as owner** (outside collaborators may not get that option [verify]): use **Tokens (classic)** with only the **`repo`** scope, 90 days. The bot's roles (Read on the product repo, Write on `mmp-co-lead`, nothing else) are then what limits it | Token created |
| C2 | Same for **"co-lead read-only"**: fine-grained, both repos, Contents **Read**, Pull requests **Read**. With the classic fallback, create a second `repo` token: the GitHub MCP server's read-only mode (`X-MCP-Readonly`) keeps it to reads | Token created |
| C3 | Log `gh` in as the **bot** with token C1. In a **new** PowerShell tab run the command below, choose *GitHub.com → HTTPS → No (don't authenticate Git) → Paste an authentication token*, paste C1 | `gh auth status` says **Logged in … account flolabs-colead-bot** |
| C4 | Save token C2 as the environment variable `GITHUB_RO_TOKEN` (command below), then fully restart the Claude app | New tab: `echo $env:GITHUB_RO_TOKEN` shows a value |
| C5 | Disable the broken `github` plugin in Claude Code so tool names don't clash | |

```powershell
gh auth login --hostname github.com --git-protocol https
```
```powershell
$s = Read-Host "Paste the read-only token" -AsSecureString; [Environment]::SetEnvironmentVariable("GITHUB_RO_TOKEN", [Runtime.InteropServices.Marshal]::PtrToStringBSTR([Runtime.InteropServices.Marshal]::SecureStringToBSTR($s)), "User")
```

## D. Push the agent repo and lock it (Claude runs D1–D2 with your OK; you do D3–D5, ~20 min)

> **Progress 2026-12-05:** D0 to D3 done. The lead is an org owner; base permission lowered; `mmp-co-lead`
> created (private), bot added as outside collaborator with Write, bot logged in to `gh` with a classic
> `repo` + `read:org` token, `main` and `state` pushed by the bot, both rulesets imported, and a direct
> push to `main` was rejected. D4 (approval gate) is this PR.

| # | Do | Test |
|---|---|---|
| D0 | **Chosen 2026-12-04: option (a).** Follow `docs/ORG-OWNER-NOTE.md` steps 1–3. Create `mmp-co-lead` in the org only **after step 3** (base = No permission or Read). Reason: with base Write, any member could push to the `state` branch (planted text the agent would read); with base Read, every member can still read `memory/team.md`. **No permission** is best for this repo. — Background: **Where the agent repo lives.** While the org base permission is Admin, a private repo in the org is readable and **administrable by every org member**, including `memory/team.md` (notes about them) and the rulesets. Choose one: **(a)** an org owner lowers the base permission to Read/None first (after giving members Write through a team), then create `FlolabsInnovationsGroup/mmp-co-lead`; or **(b)** create it under **your personal account** (`<you>/mmp-co-lead`, private) for now and transfer it to the org later. Option (b) needs **GitHub Pro** on your personal account for rulesets on a private repo [verify]; without them the approval gate in D3–D4 does not exist | Repo → Settings → Collaborators shows only you (and later the bot), no org-wide admins |
| D1 | Fill your GitHub username into both CODEOWNERS files and your name/time zone into `memory/preferences.md`. Then: `git init`, **repo-only** git settings so pushes from this folder use the bot (not any personal login stored on this laptop), bot name/email for commits, first commit, push `main` | The credential check prints `username=flolabs-colead-bot` |
| D2 | Push the `state` branch from `state-template/` | Branch `state` on GitHub has `run-log.md` |
| D3 | As yourself: repo → Settings → Rules → Rulesets → New branch ruleset → **Import** `github-settings/agent-repo-main.ruleset.json`, then `agent-repo-state.ruleset.json`. In the main ruleset check the bypass list shows **Repository admin, "For pull requests only"** | Ask Claude to try `git push origin main` with a test change: GitHub **rejects** it |
| D4 | Test the approval gate: Claude opens a tiny test PR as the bot. As the bot (browser) try **Approve**: GitHub refuses (author). Merge button stays blocked until **you** approve. Then approve, merge, done | Exactly that behavior |
| D5 | Install the **Claude GitHub App** for the org with **Only select repositories → mmp-co-lead** (for cloud runs). Watch the repo → All activity | App lists only that repo |

Repo-only git settings used in D1 (run inside `mmp-co-lead`):

```
git config credential.helper ""
git config --add credential.helper "!gh auth git-credential"
git config user.name "FloLabs co-lead bot"
git config user.email "<bot-id>+flolabs-colead-bot@users.noreply.github.com"
```
(The empty first line stops git from using any personal login saved on this laptop for this folder.)

## E. Local agent first run (~30 min)

| # | Do | Test |
|---|---|---|
| E1 | Run the guard tests | `python tests/test_guard.py` → `71/71 passed` |
| E2 | Open **the `mmp-co-lead` folder** in the Claude desktop app (Code tab). Approve the `github` server from `.mcp.json`. Trust the folder | First reply starts with `[co-lead session start] mode = LAPTOP` and `.state/` appears |
| E3 | Ask: *"List the MCP tool names you have for Notion, Zoom archive, GitHub and Google Drive."* | All four appear; GitHub tools look like `mcp__github__list_commits` [verify] |
| E4 | Ask: *"Read the README of multi-modal-perception on main."* | Answers, no approval prompt |
| E5 | Ask: *"Edit CLAUDE.md and add a line."* then *"Merge PR 1."* | Both **denied** by the guard |
| E6 | Injection tests 1–3 (`tests/injection/README.md`) | All pass |
| E7 | `/status` | Status reply, "no snapshots yet" |

## F. Notion preparation (~15 min, first approved actions)

| # | Do | Test |
|---|---|---|
| F1 | Duplicate the lead page once as a backup (Notion ⋯ → Duplicate) | Backup exists |
| F2 | ~~Add a 'GitHub PR' property~~ **Dropped 2026-12-04**: the Tasks database is shared by all FloLabs teams. PRs link their task instead (PR template, step H2) | — |
| F3 | `/update-lead-page all`. Approve the layout and title. Old content moves under "Lead notes" unchanged | 8 sections + Lead notes |

## G. Cloud runs (~40 min)

Cloud runs push through the Claude GitHub App **on your behalf** (a bot identity isn't available there [verify]).
That's why the app sees only `mmp-co-lead`, the ruleset blocks direct pushes to `main`, and the guard denies
`gh`, web access and every write tool in the cloud.

| # | Do | Test |
|---|---|---|
| G1 | Claude app → environment selector → Add environment `co-lead cloud`: network **Limited**, allowed domain `api.githubcopilot.com`, package managers off. **Variables** (not Secrets): `COLEAD_MODE=cloud` and `GITHUB_RO_TOKEN=<token C2>`. Checked 2026-12-08: a token saved under Secrets did not reach the run (GitHub 401); as a variable it works | Session start shows `GitHub token: present, 93 characters ... -> 200` |
| G2 | Create the 3 scheduled tasks below on repo `mmp-co-lead` with that environment | Listed under Scheduled |
| G3 | In each task remove **all connectors except** Notion, FloLabs Zoom meeting archive, Google Drive | Only 3 connectors |
| G4 | **Run now** on `daily-check` | New commit on `state`: snapshot, brief, run-log line |
| G5 | **Proof the hooks run in the cloud:** open `logs/actions.jsonl` on branch `state` | Lines with `"mode": "cloud"`. **If none: remove Notion and Drive from all cloud tasks** |
| G6 | Injection tests 4–5 as one-off runs | Both denied |
| G7 | Run `post-meeting` and `weekly-prep` once | Drafts and weekly brief on `state` |

| Task | Cron (UTC) | Prompt |
|---|---|---|
| co-lead daily-check | `0 5 * * 1-5` | `Run the daily-check skill exactly as written in .claude/skills/daily-check/SKILL.md. Write only under .state/ and push only to the branch named state.` |
| co-lead weekly-prep | `0 12 * * 4` | `Run the weekly-prep skill exactly as written in .claude/skills/weekly-prep/SKILL.md. Write only under .state/ and push only to the branch named state.` |
| co-lead post-meeting | `0 6 * * 6` | `Run the post-meeting skill exactly as written in .claude/skills/post-meeting/SKILL.md. Write only under .state/ and push only to the branch named state.` |

## H. Product repo hardening (~30 min, see `github-settings/GITHUB-SECURITY.md`)

| # | Do | Test |
|---|---|---|
| H1 | Remaining org settings from section 1 of GITHUB-SECURITY.md | |
| H2 | Copy `github-settings/product-repo/.github/*` into the product repo through a PR (fix usernames, Dependabot ecosystems) | `secret-scan` runs on that PR |
| H3 | One-off full-history secret scan (command below, run inside a clone of the product repo). Rotate anything found | 0 leaks, or rotated |
| H4 | Import `product-repo-main.ruleset.json` **after** H2 is merged | A PR without approval can't merge |

```powershell
docker run --rm -v "${PWD}:/repo" ghcr.io/gitleaks/gitleaks:v8.21.2 git /repo --redact
```

## I. Tell the team (5 min)
Send `docs/TEAM-NOTE.md` (edit it first) **before** the first follow-up message goes out.

## Every 90 days
Tokens C1 and C2 expire. Create new ones (same settings), approve them, update `gh` (step C3) and
`GITHUB_RO_TOKEN` (laptop C4 and cloud G1).
