---
"checkpickerupper-skills": minor
---

**`antimatter-code-quality-review`** reports code that waits on another machine once per item.

The performance lens now flags a loop that sends one database statement, HTTP request or subprocess per item. Its fix is one set-based statement per batch (a multi-row insert, `json_each`, `unnest` or `IN`, with `RETURNING` when the code needs to know which rows were new), and independent requests run concurrently under a bound and handled in their original order. Each finding states the round trips per run before and after.
