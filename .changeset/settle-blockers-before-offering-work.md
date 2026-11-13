---
"checkpickerupper-skills": minor
---

**`settle-blockers`** runs before an agent offers to start an issue, and checks a "now unblocked" claim against the code.

An agent no longer offers you work it cannot begin: before it asks whether to start an issue, it settles that issue's blockers, offers only what can start now, and for a blocked issue says what it waits on and who delivers it. A message saying a blocker was cleared is confirmed by opening the delivered thing before it is repeated.
