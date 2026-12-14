# Follow-up drafts 2026-12-14 (not sent; the lead sends them)

## 1. Arsema Mandefro Zegeye: PR #26 (Aws auth)
Why: PR open since 7 Dec; automated review of 11 Dec says it conflicts with main and is superseded by api/service_auth.py (source: PR #26 review, 2026-12-11).

```
Hi Arsema, thanks for PR 26 (Aws auth). Main now has the shared service key check (api/service_auth.py, Authorization Bearer), so the automated review says this PR conflicts with it and would replace it with an X-API-Key header that FloBrain does not send. Could you either close it, or rebase it onto main and keep only pytest.ini plus httpx in a dev requirements file? Please tell me which one you prefer. Here is the PR: https://github.com/FlolabsInnovationsGroup/multi-modal-perception/pull/26
```
