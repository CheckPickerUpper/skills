---
"checkpickerupper-skills": major
---

**`ruthless-bottleneck-destroyer`** stops trusting the tests agents write for themselves: a new test is written only when the user asked for it and stated its expected result, and existing tests that repeat the code or guard nothing are listed for deletion.

When an agent writes both the code and its tests, both come from the same reading of what the user wants. The tests agree with the code because one author wrote both, and they check nothing about whether that reading was right. The skill used to prove a test by breaking the code on purpose, and that proof cannot tell these tests from useful ones: a test that asserts the code's own constant, seed or offset fails on every change to that value, so it passes. Suites built this way cost minutes on every run and tokens on every change, and protect nothing the user asked for.

The rule is blunt, and it will delete some tests that would have caught a real bug. It has still worked far better than spending that time and those tokens on tests that guard nothing. It is the rule for now: it stands until agents write tests that check intent instead of repeating the code, or until there is a better way to tell the two apart.

- Each test needs the user's request quoted, with the expected result in the user's words. Expected values never come from the code, its constants or a run of it.
- Existing tests, which usually have no record of who asked for them, are audited from one run of the suite with per-test coverage and one read of each test file, with no per-test break runs. A test without a request is flagged as a duplicate (another test covers its lines and asserts the same result), a copied value (its expected values come from the code under test) or nothing at stake (a user sees nothing go wrong if its code breaks). Flagged tests go on a deletion list the user approves by group, with file counts, line counts and recorded times. Unflagged tests without a request go on a decision list with what a user would see go wrong without them, and the user keeps or deletes each. The fixtures, helpers and production code only the deleted tests used go with them.
- The skill writes no test the user did not ask for. It asks instead, saying what the user would see go wrong without the test and how long the test takes to run.
- A slow test is audited before anyone makes it fast, and only a test with a request is made fast.
- Each proved test's report line starts with the user's request.
- **`correct-by-construction`** no longer writes a test to prove a closed class. Its proof is the static check that refuses the old shape, plus a test only when the user asked for one and stated its expected result.

Upgrade: the first run on a suite built under the old rule produces a long deletion list. Review it group by group before approving.
