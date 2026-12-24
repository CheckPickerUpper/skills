---
"checkpickerupper-skills": patch
---

**`anti-ai-slop-writing`** and **`be-concise`** separate document-prose rules from compact chat replies and tighten guidance against filler, number spam, and weak Choices.

`anti-ai-slop-writing` scopes prose-linter, multi-clause prose, and inline-header rules to documents while adding voice-preservation guidance against spec-sheet number spam. `be-concise` trims internal reference dumps, bans duplicate sections and empty-field filler, preserves concrete specifics when shortening a reply, and rejects anti-pattern or filler options in Choices. It also keeps only real failures and undone parts of a request, where it used to keep every unchecked item, which filled replies with reminders the reader already knew.
