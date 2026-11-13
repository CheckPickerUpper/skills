---
"checkpickerupper-skills": minor
---

**`antimatter-code-quality-review`** checks that test-only code and dependencies stay out of what ships.

The types and boundaries dimension now traces each new dependency through the resolved dependency graph of every target that ships. Code and dependencies used only by tests are reported when a shipped target carries them at runtime, with the fix of moving them into a test or test-host target.
