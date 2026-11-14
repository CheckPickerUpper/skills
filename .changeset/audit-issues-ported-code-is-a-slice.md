---
"checkpickerupper-skills": patch
---

**`audit-issues`** no longer closes an issue as out of date only because the code it names was ported to another language or framework.

When the behaviour such an issue asks for is still missing, the audit files it as a slice of the issue that owns the new code: its requirement becomes a `## Done when` line there, written without the old code's file, crate or component names, and nothing it asked for is lost when it closes.
