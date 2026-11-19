---
"checkpickerupper-skills": minor
---

**`close-issues`** evaluates progress references at push and verifies the recorded completion proof when reading an issue back.

The pre-push command combines landed and outgoing checklist proof, requires a closing keyword when a default-branch push completes an issue, and exposes its findings as JSON for shared push workflows. Partial work remains pushable.

- `complete-push` verifies the pushed tip on the actual landing remote, assesses current proof, and saves completion proof and state together before reading them back. Child issues are verified before their parents and identified across repositories by GitHub node ID.
- One fetched history and one parsed commit index serve every issue in a phase. Issue bodies and their first edit-history pages share batched reads; closed-state verification is batched too.
- Manual completion requires positive checklist, decision or reproduction proof. Unrelated references, empty decision sections and incomplete issue pagination cannot establish completion. Reproduction writes are read back and must retain the exact new rerun.
