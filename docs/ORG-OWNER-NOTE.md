Hi! I'm setting up GitHub security and an AI assistant for the Multimodal Perception team, and I found a few org-level things that only an owner can change. Could you help with these?

1. Base permission is "Admin" (most important)
Every org member is currently Admin on every org repo (GitHub shows "Mixed roles ... because of base permission"). That means any of our 50 members, or anyone who gets one of their passwords or tokens, can change repo settings, turn off branch protection, delete repos and read every private repo.
Proposal, in 3 steps so nobody loses access they need:
a) Today: Org Settings > Member privileges > Base permissions: Admin -> Write. Everyone can still push as today; only the admin powers go away. It's one setting and can be reverted in seconds.
b) This week: check that each team (we already have 45) has Write on its own repos.
c) Then: Base permissions: Write -> No permission.

2. multi-modal-perception is public
Is that intended? If yes, I'll turn on GitHub's free secret scanning and push protection and scan the history for leaked keys. If not, could you make it private?

3. 2FA
If it isn't on yet: Org Settings > Authentication security > require two-factor authentication for everyone.

4. Account "Mkaj02"
It has Admin on multi-modal-perception and isn't on our team list. Do you know who it is?

5. Owner role for me
Could you make me an org owner (People > my name > Change role > Owner)? Then I can handle these settings, plus the new private repo and branch rules for my team, without asking you each time. If you'd rather not give full owner, the "Security manager" organization role plus admin on my team's repos would cover most of it.

FYI: I'll create a private repo "mmp-co-lead" for the team's assistant and add a bot account "flolabs-colead-bot" as an outside collaborator (read-only on multi-modal-perception, write only on mmp-co-lead).

Thanks a lot!
