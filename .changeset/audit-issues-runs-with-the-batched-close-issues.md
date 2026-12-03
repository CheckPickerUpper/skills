---
"checkpickerupper-skills": patch
---

**`audit-issues`** runs again with the current `close-issues`.

Since `close-issues` stopped handling decision issues and began reading every issue's landed commits once, `audit-issues` refused to start: it imported a procedure `close-issues` had removed. It now starts, `plan` checks each closing issue's checklist lines against the landed commits, and `apply` closes through `close-issues` as before.
