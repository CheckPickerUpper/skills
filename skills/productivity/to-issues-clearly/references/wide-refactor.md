# Wide refactors

Read this once step 3 has found a wide refactor: doing the change in one commit would break call sites in files the issue does not name. It is the exception to vertical slicing.

A **wide refactor** is one mechanical change — rename a field, retype a shared symbol, split a union — whose blast radius fans across the whole codebase. A single edit breaks hundreds of call sites at once, so no vertical slice can land green and forcing one produces an issue nobody can finish.

Sequence it **expand → migrate → contract** as ordered checklist lines of one issue:

1. **Expand.** Add the new form beside the old. Nothing breaks, because everything still uses the old one. This line lands green on its own.
2. **Migrate**, in batches sized by blast radius — per package, per directory, per feature. **Each batch is its own line, landed after the expand.** CI stays green batch to batch because the old form still exists.
3. **Contract.** Delete the old form once no caller remains. The last line, landed after every batch.

A batch becomes a sub-issue only when another person or agent migrates it in parallel.

When even a batch cannot stay green alone, keep the sequence but let the batches share an integration branch, and end with an integrate-and-verify line. Green is promised only there — say so in that line rather than implying each batch is independently green.
