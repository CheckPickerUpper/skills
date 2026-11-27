---
"checkpickerupper-skills": patch
---

**`to-issues-clearly`** loads its decision-issue and wide-refactor rules only once an issue is classified as one of those.

Every rule is unchanged. The decision title shape, template, question wording and decision record move to `references/decision-issues.md`, and the expand, migrate, contract sequence moves to `references/wide-refactor.md`. The skill reads each file at the step that classifies the issue, so filing an ordinary bug or change loads 83 fewer lines.
