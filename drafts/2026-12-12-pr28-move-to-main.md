# Move FloRouter (PR 28) from provider-integration-clean to main (draft for the lead, 2026-12-12)

Facts, confirmed live on GitHub 2026-12-12 10:01 UTC:
- PR 28 (ahsans-branch) was merged into provider-integration-clean on 2026-12-11 19:44 UTC as merge commit 435619d. That is the newest commit there; before it the branch was at 45a0f88.
- ahsans-branch has 4 FloRouter/FloBench commits (dfabb88, 2e137e2, 62d35f6, 39918fc) on top of d912554, a provider-integration-clean commit of 25 Nov.
- main does not contain d912554 or 9b1a84b (T5.6). So a PR from ahsans-branch to main would also bring the unfinished provider integration into main, not just FloRouter.

Plan:
1. Revert PR 28 on provider-integration-clean with the GitHub Revert button (revert PR into provider-integration-clean, then merge it). Branch goes back to the content of 45a0f88.
2. Ahsan makes a new branch from main, cherry-picks only his 4 commits, and opens a new PR into main. Do not reuse ahsans-branch, and do not merge main into ahsans-branch: that would carry the provider work into main.
3. The lead reviews and merges the new PR into main. Merging to main deploys to EC2.

Discord draft to Ahsan is in the chat reply of 2026-12-12.
