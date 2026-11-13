---
"checkpickerupper-skills": minor
---

**`compose-goal`** goals now open with the skills the executing agent loads and a section on working in parallel.

Every goal it writes names the coding, type-design and review skills the repository's and the user's instructions require, and orders every subagent brief to load them, so code is right when first written. When the work splits across files, the goal also tells the agent to run workers side by side in their own worktrees and to run the named reviews on each diff and on landed code the work touches.
