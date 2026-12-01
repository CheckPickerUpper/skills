---
"checkpickerupper-skills": minor
---

**`close-issues`** accepts repeatable `--issue` flags on `ready` and `sync` and cuts redundant GitHub and Git work across every command.

Checking or syncing several issues now runs as one batch over a shared GraphQL read, one filtered Git fetch and log, and one commit-proof index, while single-issue and push commands overlap network and Git work and skip redundant lookups.

- `ready` and `sync` accept repeated `--issue N` flags, share one issue read and commit scan across the batch, and report each issue in order.
- Repository default-branch discovery comes from GraphQL `defaultBranchRef` instead of a separate REST call, `pre-push` skips all GitHub calls when outgoing commits reference no issues, and `git log` filters to the target issue numbers.
- `push_plan` merges outgoing and previously landed commit proofs on fast-forward pushes instead of scanning local history twice, and `complete-push`, `pre-push`, and assessment commands prefetch moved checklist target bodies in one body-only GraphQL batch.
- `out-of-date` and `not-planned` save their body section and closed reason in one REST PATCH, `duplicate` fetches both issues in one lightweight GraphQL call, and `sync` updates bodies via REST PATCH.
- Removed-line and derived-tick checks check O(1) commit proofs and exact wording matches first, rank similarity candidates by word overlap, and parse matched checklist lines directly.
