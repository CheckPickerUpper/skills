---
"checkpickerupper-skills": major
---

**`ruthless-bottleneck-destroyer`** keeps a test only when the user asked for it and stated its expected result, and lists every other test for the user to delete.

The skill used to keep any test that failed when its rule was broken on purpose. That proof passes a test that copies the code's own constant, seed or offset, because such a test fails on every change to that value, so agent-written tests that only repeat the implementation were kept and made faster. Now each test needs the user's request quoted, with the expected result in the user's words. A test without one goes on a deletion list, grouped by what it checks (copied constants, diagnostics, developer tooling, comparisons with an old version, look and feel, internal plumbing) with file counts, line counts and recorded times, and the user approves what is deleted.

- The skill writes no test the user did not ask for. It asks instead, saying what the user would see go wrong without the test and how long the test takes to run.
- A slow test with no request is listed for deletion, never made fast.
- Each proved test's report line now starts with the user's request.
- **`correct-by-construction`** no longer writes a test to prove a closed class. Its proof is the static check that refuses the old shape, plus a test only when the user asked for one and stated its expected result.

Upgrade: suites built under the old rule will produce a long deletion list on the first run. Review it by group before approving.
