# checkpickerupper-skills

## 5.0.1

### Patch Changes

- [`d6c5b74`](https://github.com/CheckPickerUpper/skills/commit/d6c5b74f7c4ca1eef3b7e46f1164d3945bc69f0a) **`explain-diff`**, **`antimatter-code-quality-review`** and **`ruthless-bottleneck-destroyer`** label each comparison with red BEFORE and green AFTER.

  The headings stay with their examples in a two-column view, on a narrow screen and in Markdown. The words identify each version even when the reader can't distinguish the colors.

- [`4d38f43`](https://github.com/CheckPickerUpper/skills/commit/4d38f437c66c8fa80c3bc8188004f03c3c3fac1f) **`anti-ai-slop-writing`** and **`be-concise`** separate document-prose rules from compact chat replies and tighten guidance against filler, number spam, and weak Choices.

  `anti-ai-slop-writing` scopes prose-linter, multi-clause prose, and inline-header rules to documents while adding voice-preservation guidance against spec-sheet number spam. `be-concise` trims internal reference dumps, bans duplicate sections and empty-field filler, preserves concrete specifics when shortening a reply, and rejects anti-pattern or filler options in Choices. It also keeps only real failures and undone parts of a request, where it used to keep every unchecked item, which filled replies with reminders the reader already knew.

## 5.0.0

### Major Changes

- [`b5d2c8e`](https://github.com/CheckPickerUpper/skills/commit/b5d2c8e7f82126f469b559f4ffef4a5bc09234ce) **`facts-as-data`** finds its leads with three ripgrep searches instead of its `buried_facts.py` script.

  The census runs three searches the skill writes out: names joined in a regex alternation, comparisons against literals joined by `||` or `or`, and literal lists of names. Runs of branches keyed by a literal are now read by hand with the other shapes no search shows. It reports its groups and decisions in the user's own reply layout instead of a census file.

  - Upgrade: calls to `scripts/buried_facts.py`, including `--record` and `--since`, stop working. Use the searches in the skill.

- [`a5e2e11`](https://github.com/CheckPickerUpper/skills/commit/a5e2e1119e7764cf249e09c066d953229710b6de) **`correct-by-construction`** deletes a saved copy of a fact, together with the generator and check that kept it current, instead of recommending them.

  When a fact is stored twice, the one-fact sweep used to offer generating the copy, or keeping both with a check that fails when they disagree. Agents took those rungs, so each drift fix left a saved file, a generator and a push check that cost time on every change and blocked unrelated work. The sweep now treats the copy, its generator and its check as one finding and deletes all three. Readers read the source, or compute from it when they read.

  - A saved copy stays only when a tool outside the repository reads that file from disk. The build writes it, and nothing compares it with its source.
  - A new first category, copy plus guard, finds saved files kept current by a generator and a check.
  - The report names what the change deletes, not a check that compares copies.

  Upgrade: a sweep that used to propose a reconciling check now lists that check for deletion along with its copy.

### Patch Changes

- [`dec8251`](https://github.com/CheckPickerUpper/skills/commit/dec82515126aec12784ed8b4bee67568d2ffb22b) **`antimatter-code-quality-review`** drops a line telling the reviewer to use its own search and file tools; the review does the same as before.

- [`80834bc`](https://github.com/CheckPickerUpper/skills/commit/80834bc390c1cdbe6488d806e315f06095097d24) **`antimatter-codebase-structure-review`**, **`ruthless-bottleneck-destroyer`** and **`dependency-trace`** report in the user's own reply layout.

  Each skill used to set its own report form: labelled fields, verdict words and fixed lists. Each now says which facts its report covers and leaves the layout to the reply rules the user's instructions set.

- [`b5d2c8e`](https://github.com/CheckPickerUpper/skills/commit/b5d2c8e7f82126f469b559f4ffef4a5bc09234ce) **`issues-to-outcomes`**, **`to-issues-clearly`**, **`audit-issues`**, **`settle-blockers`** and **`close-issues`** stop restating what their scripts print.

  Each skill says when to run its script and what to do with the findings, and leaves the list of what the script checks to the script's own output.

- [`26a900c`](https://github.com/CheckPickerUpper/skills/commit/26a900ca25e06b24870c767abac4cd6c924f0120) **`anti-ai-slop-writing`**, **`ruthless-bottleneck-destroyer`**, **`antimatter-code-quality-review`**, **`correct-by-construction`** and the other published skills read as plain lists, with filler cut.

  Tables became bulleted lists whose items say what each column said, so an agent reads one sentence per rule instead of decoding columns. Rules padded with restatement were rewritten shorter, keeping every fact, link and example. Each skill does what it did before.

## 4.3.1

### Patch Changes

- [`8586916`](https://github.com/CheckPickerUpper/skills/commit/858691682f7b4d53840481bc11e69584687d0808) **`correct-by-construction`** and **`ruthless-bottleneck-destroyer`** descriptions fit the 1,024-character limit.

  Both descriptions ran past the limit clients enforce, so a client could cut off the triggers at the end. Each now keeps the same triggers in fewer words, and each `correct-by-construction` reference file opens with a list of its sections.

- [`ecbaaa3`](https://github.com/CheckPickerUpper/skills/commit/ecbaaa3f33ec7138a418574a744760b024057b43) **`antimatter-code-quality-review`** and **`compose-goal`** load in one read.

  The review's construction, generalization and performance lenses, and the goal composer's drafting rules, now sit in each skill's `SKILL.md` instead of separate reference files, so an agent that loads the skill has every rule it applies without opening another file.

## 4.3.0

### Minor Changes

- [`a155fc8`](https://github.com/CheckPickerUpper/skills/commit/a155fc8fb6bb1ef1a38de012e101d27a290bc671) **Be concise** puts traceable references on one final line.

  The explanation says what happened and what the reader can do. Paths, identifiers and links stay together where the reader can open them if needed.

  **Anti-AI-slop writing** keeps a reported example distinct from a rule. An agreed rule starts with real examples and says when it applies.

- [`8e1a9c8`](https://github.com/CheckPickerUpper/skills/commit/8e1a9c8b3af8532efa85369cd6b543dc96639915) **`correct-by-construction`** now distinguishes simultaneous changes from operations that must run in sequence.

  The skill follows each resource to the end of its owner's lifetime and preserves the reason each recipient succeeded or was refused. **`antimatter-code-quality-review`** and **`antimatter-codebase-structure-review`** now check whether a dependency lets one operation trigger cleanup too early or decide policy for another owner.

### Patch Changes

- [`43962fa`](https://github.com/CheckPickerUpper/skills/commit/43962fa84c84516a7cd1be7d23442d6816fe82b5) **`antimatter-code-quality-review`** and **`antimatter-codebase-structure-review`** select coding rules from the repository under review.

  Reviewers use the target repository's instructions and manifests to identify the rules for the languages and library versions in scope.

## 4.2.0

### Minor Changes

- [`67426db`](https://github.com/CheckPickerUpper/skills/commit/67426db9b5f033bcd65b2d506c677d98631baf9b) **`antimatter-code-quality-review`** and **`antimatter-codebase-structure-review`** check the coding rules that apply to the code under review.

  Reviewers load the applicable rules before inspecting the change. Effect reviews use the installed version's guidance. Foldkit reviews check both Foldkit and Effect rules. Findings cite the rule they violate, and reports identify any required source the reviewer could not read.

## 4.1.1

### Patch Changes

- [`bb156c2`](https://github.com/CheckPickerUpper/skills/commit/bb156c2579a740dbc463523958ea8ae38efbaddf) **`audit-issues`** runs again with the current `close-issues`.

  Since `close-issues` stopped handling decision issues and began reading every issue's landed commits once, `audit-issues` refused to start: it imported a procedure `close-issues` had removed. It now starts, `plan` checks each closing issue's checklist lines against the landed commits, and `apply` closes through `close-issues` as before.

## 4.1.0

### Minor Changes

- [`a94c2e9`](https://github.com/CheckPickerUpper/skills/commit/a94c2e9e93b0b00736eccd8ee211a94089059bcf) **`close-issues`** accepts repeatable `--issue` flags on `ready` and `sync` and cuts redundant GitHub and Git work across every command.

  Checking or syncing several issues now runs as one batch over a shared GraphQL read, one filtered Git fetch and log, and one commit-proof index, while single-issue and push commands overlap network and Git work and skip redundant lookups.

  - `ready` and `sync` accept repeated `--issue N` flags, share one issue read and commit scan across the batch, and report each issue in order.
  - Repository default-branch discovery comes from GraphQL `defaultBranchRef` instead of a separate REST call, `pre-push` skips all GitHub calls when outgoing commits reference no issues, and `git log` filters to the target issue numbers.
  - `push_plan` merges outgoing and previously landed commit proofs on fast-forward pushes instead of scanning local history twice, and `complete-push`, `pre-push`, and assessment commands prefetch moved checklist target bodies in one body-only GraphQL batch.
  - `out-of-date` and `not-planned` save their body section and closed reason in one REST PATCH, `duplicate` fetches both issues in one lightweight GraphQL call, and `sync` updates bodies via REST PATCH.
  - Removed-line and derived-tick checks check O(1) commit proofs and exact wording matches first, rank similarity candidates by word overlap, and parse matched checklist lines directly.

## 4.0.0

### Major Changes

- [`eed4bc3`](https://github.com/CheckPickerUpper/skills/commit/eed4bc390defc9969d03d5814f5788a696b277c5) **`cut-extraneous-load`** is renamed **`be-concise`**.

  The skill does the same job under a name that says what it does: cut words, keep facts. It also checks a reported bug's sibling places before answering, and edits a paragraph as a whole so the links between its facts survive.

  Upgrade: invoke `/be-concise` where you used `/cut-extraneous-load`.

- [`7243335`](https://github.com/CheckPickerUpper/skills/commit/72433356798cdaed4de1026f8b3eba6178d4a7fd) **`readonly`** is removed.

  Agents now understand the word "read-only" on its own, so loading a whole skill for it costs more than it adds.

  Upgrade: write "read-only" in your prompt where you used `/readonly`.

- [`5ed8166`](https://github.com/CheckPickerUpper/skills/commit/5ed8166b51dcdb2ad9ba6d2e7da990a7ec9fdb69) **`ruthless-bottleneck-destroyer`** stops trusting the tests agents write for themselves: a new test is written only when the user asked for it and stated its expected result, and existing tests that repeat the code or guard nothing are listed for deletion.

  When an agent writes both the code and its tests, both come from the same reading of what the user wants. The tests agree with the code because one author wrote both, and they check nothing about whether that reading was right. The skill used to prove a test by breaking the code on purpose, and that proof cannot tell these tests from useful ones: a test that asserts the code's own constant, seed or offset fails on every change to that value, so it passes. Suites built this way cost minutes on every run and tokens on every change, and protect nothing the user asked for.

  The rule is blunt, and it will delete some tests that would have caught a real bug. It has still worked far better than spending that time and those tokens on tests that guard nothing. It is the rule for now: it stands until agents write tests that check intent instead of repeating the code, or until there is a better way to tell the two apart.

  - Each test needs the user's request quoted, with the expected result in the user's words. Expected values never come from the code, its constants or a run of it.
  - Existing tests, which usually have no record of who asked for them, are audited from one run of the suite with per-test coverage and one read of each test file, with no per-test break runs. A test without a request is flagged as a duplicate (another test covers its lines and asserts the same result), a copied value (its expected values come from the code under test) or nothing at stake (a user sees nothing go wrong if its code breaks). Flagged tests go on a deletion list the user approves by group, with file counts, line counts and recorded times. Unflagged tests without a request go on a decision list with what a user would see go wrong without them, and the user keeps or deletes each. The fixtures, helpers and production code only the deleted tests used go with them.
  - The skill writes no test the user did not ask for. It asks instead, saying what the user would see go wrong without the test and how long the test takes to run.
  - A slow test is audited before anyone makes it fast, and only a test with a request is made fast.
  - Each proved test's report line starts with the user's request.
  - **`correct-by-construction`** no longer writes a test to prove a closed class. Its proof is the static check that refuses the old shape, plus a test only when the user asked for one and stated its expected result.

  Upgrade: the first run on a suite built under the old rule produces a long deletion list. Review it group by group before approving.

### Minor Changes

- [`2caf437`](https://github.com/CheckPickerUpper/skills/commit/2caf437ef8d386d56c439dc36e9c73f689c973de) **`anti-ai-slop-writing`** now checks answers, paragraphs and closing sentences, and bans windup openers, corporate verbs, privatives and abstraction laundering.

  The skill is now the one place an agent looks for every sign of AI writing, in prose, comments and docstrings. Drafting starts from one developing thought per paragraph, and the sweep checks every closing sentence and callout with a delete test: if removing the sentence loses no fact, it was decoration.

  - A new Answering table refuses answers to a nearby easier question, facts that stop before saying what they mean for the reader, comparisons with no numbers, invented facts, example lists where one statement covers them, and both-sides hedging.
  - A first sentence that clears its throat ("I've spent the last few years...") or tells readers their own situation back to them is refused; sentence one carries the point.
  - Inflated business verbs (owning, leveraging, spearheading, "in my wheelhouse") become the plain action that happened.
  - Privatives ("stops being your emergency"), abstraction laundering, essentialising predication ("X is a property of Y"), two-beat antitheses, adjective pairs, pivot phrases and uplift outros are hits, and so is literary framing: objects given human acts ("pixels only whisper"), ideas cast as characters ("a quiet moat") and contrasts the reader has to decode.
  - Any trailing participial phrase (", doing X, preventing Y") is a hit; each real result gets its own sentence.
  - Topic labels that open a sentence ("On the X side,") are replaced by the relation that links the idea to the one before, and a paragraph of shuffleable short statements is rewritten around how its ideas relate.
  - The rule of three now bans padded triads only; a list keeps as many facts as the explanation needs.
  - Notes to the writer, self-assessments for reviewers, pre-filled status markers, text cut off mid-sentence, made-up rule citations and assistant protocol tokens are refused.

- [`2596e53`](https://github.com/CheckPickerUpper/skills/commit/2596e53d3c6db48e4acc6bd3cf1bf8247fe4bf62) **`antimatter-code-quality-review`** reports code that waits on another machine once per item.

  The performance lens now flags a loop that sends one database statement, HTTP request or subprocess per item. Its fix is one set-based statement per batch (a multi-row insert, `json_each`, `unnest` or `IN`, with `RETURNING` when the code needs to know which rows were new), and independent requests run concurrently under a bound and handled in their original order. Each finding states the round trips per run before and after.

- [`49e9c29`](https://github.com/CheckPickerUpper/skills/commit/49e9c29f588bf02afdf14e658dcf6e6d4a20ad5e) **`antimatter-code-quality-review`** checks that test-only code and dependencies stay out of what ships.

  The types and boundaries dimension now traces each new dependency through the resolved dependency graph of every target that ships. Code and dependencies used only by tests are reported when a shipped target carries them at runtime, with the fix of moving them into a test or test-host target.

- [`d4a1391`](https://github.com/CheckPickerUpper/skills/commit/d4a139162a60b1a3527b2e11a4a5d15dbf72c9d6) **`compose-goal`** goals now open with the skills the executing agent loads and a section on working in parallel.

  Every goal it writes names the coding, type-design and review skills the repository's and the user's instructions require, and orders every subagent brief to load them, so code is right when first written. When the work splits across files, the goal also tells the agent to run workers side by side in their own worktrees and to run the named reviews on each diff and on landed code the work touches.

- [`3b28904`](https://github.com/CheckPickerUpper/skills/commit/3b2890455034e43677ea0e78ce9c31c21a94a0a3) **`correct-by-construction`** sends a fix back to its owner when a new site turns up, and refuses a language-limit claim or text-search closure without compiler proof.

  When a reviewer, worker, test or search finds another site of a class already being fixed, the skill now stops site-by-site fixing and returns to step 6 to move the rule to an earlier owner. A claim that the type system cannot express a rule must carry the pasted compiler output for each type-level form tried: a parameter typed as the domain object instead of its id, a non-string type for a value that must not be printed, a tagged template or function whose parameter types refuse the bad value, a generic constraint, and a closed union.

  - The closure sweep in step 14 uses a mechanism that can see the property, such as the type checker for a property of a type. A text search no longer counts as proof that a type-level class is closed.
  - A recurring class gets a type, never a new checker script per finding.

- [`30f309d`](https://github.com/CheckPickerUpper/skills/commit/30f309dbdb91e01aacc5f5f826d124ce9b82aa15) **`close-issues`** evaluates progress references at push and verifies the recorded completion proof when reading an issue back.

  The pre-push command combines landed and outgoing checklist proof, requires a closing keyword when a default-branch push completes an issue, and exposes its findings as JSON for shared push workflows. Partial work remains pushable.

  - `complete-push` verifies the pushed tip on the actual landing remote, assesses current proof, and saves completion proof and state together before reading them back. Child issues are verified before their parents and identified across repositories by GitHub node ID.
  - One fetched history and one parsed commit index serve every issue in a phase. Issue bodies and their first edit-history pages share batched reads; closed-state verification is batched too.
  - Manual completion requires positive checklist, decision or reproduction proof. Unrelated references, empty decision sections and incomplete issue pagination cannot establish completion. Reproduction writes are read back and must retain the exact new rerun.

- [`7e87abe`](https://github.com/CheckPickerUpper/skills/commit/7e87abed3560530a62d77e876374d20a3abc078e) **`correct-by-construction`** and **`antimatter-code-quality-review`** search for implicit state machines.

  Both skills now look for a lifecycle the code runs without naming it: stages spelled as booleans, nullable fields, timestamps or a free-text status, several writers that each set the next stage, a call order kept by convention, and readers that repeat checks such as `sent && !paid`. Each finding lists the stages, the writers that move between them and a forbidden move the code still permits. The fix it gives is one closed type of states with one transition function per allowed move as the only writer.

- [`af5681a`](https://github.com/CheckPickerUpper/skills/commit/af5681a3df60263e052bb4f3765fa80ddde6695b) **`settle-blockers`** runs before an agent offers to start an issue, and checks a "now unblocked" claim against the code.

  An agent no longer offers you work it cannot begin: before it asks whether to start an issue, it settles that issue's blockers, offers only what can start now, and for a blocked issue says what it waits on and who delivers it. A message saying a blocker was cleared is confirmed by opening the delivered thing before it is repeated.

- [`2db2480`](https://github.com/CheckPickerUpper/skills/commit/2db2480c14ef859952e71b52050e262eaca3996c) **`to-issues-clearly`** links only to issues and pull requests in the issue's own repository.

  A link or `OWNER/REPO#N` reference to another repository's issue adds a "mentioned this" entry to that issue's timeline, naming the repository that linked it, and the entry stays after the link is edited out. The skill now states what the other repository's issue taught in words instead of linking it.

- [`62aeb11`](https://github.com/CheckPickerUpper/skills/commit/62aeb11c17105c47ed7aa0ae917ec841dbde7832) **`to-issues-clearly`** files what the user specced as one thing as one issue, and keeps a piece in the issue whose outcome makes it worth using.

  A spec, a spec page or a request the user wrote about one feature is now one issue, with each of its parts a checklist line, even when some part could be used alone. The skill splits it only where the spec itself names separate deliverables or the user asks for the split, so no issue closes having delivered part of what the user specced.

  Before finalizing a split, the skill also asks of each issue whether the user would use its result if no other issue ever shipped, answered from the user's spec. A piece whose value comes only from another piece, filed or not, joins that piece's issue as a checklist line, and the piece that delivers the value sets the outcome. A step toward an outcome, such as saving an answer as a note on the way to writing a memo from saved answers, is a line of that issue, never an outcome of its own.

- [`e4ccdb7`](https://github.com/CheckPickerUpper/skills/commit/e4ccdb70f5470c3b6782cc6011e8f231a88a4825) **`zen-of-checkpickerupper`** adds eight lines on drift, decisions, closed sets, collections, where operations live, hidden inputs and names.

  The skill now judges prose that restates another source, ternaries and one-case `if` checks, fixed-size arrays beside a count, operations put on the data they read, functions that read hidden state, and names a stranger cannot read. Each new line has a short explanation with a before-and-after example.

  - "A restatement is a copy, and copies drift" extends one owner per fact to comments and docs: history belongs to version control, behavior to the code, and comments carry only the reason the code cannot show.

### Patch Changes

- [`e1174da`](https://github.com/CheckPickerUpper/skills/commit/e1174da3f24140bdce30b2ddb0ba509860987375) **`audit-issues`** no longer closes an issue as out of date only because the code it names was ported to another language or framework.

  When the behaviour such an issue asks for is still missing, the audit files it as a slice of the issue that owns the new code: its requirement becomes a `## Done when` line there, written without the old code's file, crate or component names, and nothing it asked for is lost when it closes.

- [`6f34543`](https://github.com/CheckPickerUpper/skills/commit/6f345435310c31f3d6851183a5b20f534f15c26b) **`correct-by-construction`** ends its report with **What needs you:** only when the user must decide or do something.

  A closing line that says "nothing" costs the reader a line without a fact, so the report now leaves it out when nothing waits on the user.

- [`7e72945`](https://github.com/CheckPickerUpper/skills/commit/7e729457ae1558cc0de2adac8a367418c27643cc) **`to-issues-clearly`** loads its decision-issue and wide-refactor rules only once an issue is classified as one of those.

  Every rule is unchanged. The decision title shape, template, question wording and decision record move to `references/decision-issues.md`, and the expand, migrate, contract sequence moves to `references/wide-refactor.md`. The skill reads each file at the step that classifies the issue, so filing an ordinary bug or change loads 83 fewer lines.

- [`70ea961`](https://github.com/CheckPickerUpper/skills/commit/70ea9615819ef80cb0e08016e19bfafd0bd9a344) **`to-issues-clearly`** no longer contradicts itself about when issues are filed.

  The wide-refactor step said to publish an obvious breakdown straight away, while the review step says nothing is filed until the user has seen the set. An obvious breakdown is now drafted without questions and still shown before it is filed.

## 3.2.0

### Minor Changes

- [`ddde002`](https://github.com/CheckPickerUpper/skills/commit/ddde00211ebed0ba9e2f0f50899f2a2020cf6078) **`ruthless-bottleneck-destroyer`** answers slow tests by making them fast, never with a gate, and names the exact operation that makes a test slow.

  A list of slow tests is now answered by fixing each one's shared cause. The skill no longer offers a time limit that fails the run or refuses a push as the response, because that only stops slow tests from landing while they still exist.

  - A test that starts a process, creates a repository or file tree, boots a world, runtime or browser, or compiles a program, just to check a decision, gets that decision pulled out as a function of plain values. That function is tested in-process, and one test per claim still runs the real boundary.
  - The skill refuses to call a cost "expensive" without naming which of those operations it is, because a vague word leaves the reader to guess what to remove.

- [`7808be8`](https://github.com/CheckPickerUpper/skills/commit/7808be84bf5f8c445cd2f84de31e2f8d857ec575) **`to-issues-clearly`** offers only real options in a decision issue.

  An option the issue's own reasoning calls wrong is deleted rather than offered. Options that are only different settings of one behaviour become a control the user changes on screen, and the decision is that the control exists. A choice about what a screen shows names the component the project already has for it, and offers only what that component can draw.

## 3.1.0

### Minor Changes

- [`297a05e`](https://github.com/CheckPickerUpper/skills/commit/297a05ee168e72ce8f572aaf66a6d9d67e067650) **`correct-by-construction`** loads before work on a change repeated across members, and reports a family in three lines.

  The skill now triggers before an agent works an issue or checklist line that repeats one change across languages, clients, rules or packages. When it finds a family, the report opens with three lines: what differs per member, the one owner of every other step, and the action with its single test over every member. It no longer lists each member's copy of a shared step.

- [`cfcd38a`](https://github.com/CheckPickerUpper/skills/commit/cfcd38aef979941adc2b5389efde3ab387a05d70) **`ruthless-bottleneck-destroyer`** answers why work takes so long to land.

  When you ask why issues take so long to become pushed commits, the skill traces each piece of work from issue to close and reports only what happened more than once: a bug that came back after its fix, work that was redone, a check rerun with nothing changed. Each item names the issues and commits, the step that let the repeat back in, and the fix that stops it. Machine load, agent thinking time and waiting stay out of the answer, as before.

  - A bug that comes back after its fix now counts as repeated work. A bug fixed once is still written off.

- [`297a05e`](https://github.com/CheckPickerUpper/skills/commit/297a05ee168e72ce8f572aaf66a6d9d67e067650) **`to-issues-clearly`** runs a family check before splitting one change across members.

  When an issue's fix would be the same change made in each language, client, rule or package, the skill no longer files one checklist line per member. It lists what really differs per member (one data row each) and gives everything else one shared owner, filed as the line that lands first, proved by one test over every member, and recorded under `## Family` in the issue body. A bug already filed against one member points at that shared line.

- [`3902bdc`](https://github.com/CheckPickerUpper/skills/commit/3902bdc821cf5b3a6043a50c9ccf2cca24ae7006) **`zen-of-checkpickerupper`** grows to twenty-three lines and cites only published skills.

  Two new lines judge how a value moves through code: "Decide once; downstream takes the piece, not the whole" (branch on the case at one boundary and pass the narrower piece, so a case without it cannot be passed in) and "Return the thing, not whether you have it" (a yes/no that guards data it does not hold can disagree with it). Line 1 now gives the test for placing a field: does it mean something for every case, or is a value on the wrong case nonsense. Line 6 adds two duplicate-owner examples: two accessors answering "has it" for the same cases, and one value reachable through two fields.

  - Each expansion now names `correct-by-construction` or `antimatter-code-quality-review` as its source instead of skills that were never published.

## 3.0.0

### Major Changes

- [`355aaa1`](https://github.com/CheckPickerUpper/skills/commit/355aaa18ae8caacb089c65f3e517e3a6196a2fb4) Retire **`test-hygiene`** and ship **`ruthless-bottleneck-destroyer`** in the **Engineering** bucket in its place.

  **`ruthless-bottleneck-destroyer`** (model-invoked) holds everything `test-hygiene` did and more: every test, hook, gate and CI job has something to catch, catches its break, is the only check that does, runs only when its inputs change, and costs only what its claim needs.

  - Upgrade: anything that loads `test-hygiene` by name loads `ruthless-bottleneck-destroyer` instead.

### Patch Changes

- [`78277d7`](https://github.com/CheckPickerUpper/skills/commit/78277d73dc64f41958609e39a5c0586bfea47bd3) **`anti-ai-slop-writing`** bans seven more signs and drafts in exact words, the field's standard terms and real names, instead of plain everyday words:

  - stacked "ever", "anyone" and "anything" used only for force ("no one ever has to check");
  - slogan cadence, the short all-covering sentence that reads like a maxim whether or not it is true ("Every answer cites the exact page or minute.");
  - anaphora, clause after clause opening with the same word;
  - the benefit tail, a "before" or "so no one has to" clause that sells by picturing a bad moment ("catches errors before the code ships"), with a delete-the-tail test and the fact to write instead;
  - placeholder nouns, category words such as "record", "item", "entity" or "kind" standing in for the thing the reader knows by name, including in questions to the reader;
  - figures of speech for literal facts, such as "wipes out" for overwrites or "its own machine" for the client;
  - terms invented in the project or the conversation, used as if the reader knows them.

- [`78277d7`](https://github.com/CheckPickerUpper/skills/commit/78277d73dc64f41958609e39a5c0586bfea47bd3) **`audit-issues`**: two audits of the same repository running at once no longer crash with a missing-file error while saving the local issue copy; each write uses its own temporary file and the copy is always whole.

- [`78277d7`](https://github.com/CheckPickerUpper/skills/commit/78277d73dc64f41958609e39a5c0586bfea47bd3) **`audit-issues`**: an issue that closes as done or out of date with open checklist lines now says in the plan where each line goes (moved to a cause that stays open, or dropped with a reason), the approval page lists those fates, and `apply` makes the edits itself: it adds each moved line to its cause, records each move or drop, removes the lines and any heading they leave empty, then closes. **`close-issues`** recognises a moved line that gained a line id in its new issue, so close-issues accepts the close on the first run instead of refusing it after the owner approved.

- [`78277d7`](https://github.com/CheckPickerUpper/skills/commit/78277d73dc64f41958609e39a5c0586bfea47bd3) **`audit-issues`** sends no progress reports before its approval page, gives every cause in no milestone a proposed milestone on that page instead of asking the owner to group them, and names every issue as a link with its title.

- [`78277d7`](https://github.com/CheckPickerUpper/skills/commit/78277d73dc64f41958609e39a5c0586bfea47bd3) **`audit-issues`** reads and changes open issues only. It no longer lists closed issues with unticked checklist lines, open sub-issues, a decision with no `## Decision` section or a duplicate with no original, and never asks to reopen or edit one; on a large tracker those turned an audit of the open issues into a sweep of every issue ever closed. An open issue under a closed parent is still listed, to move under an open parent or to the top level.

- [`78277d7`](https://github.com/CheckPickerUpper/skills/commit/78277d73dc64f41958609e39a5c0586bfea47bd3) Settle the order for **`close-issues`** when a "Done when" line can only pass once the commit exists: the commit says `Part of #N`, the line is ticked after the real pass, and the script closes the issue with that commit as proof.

- [`78277d7`](https://github.com/CheckPickerUpper/skills/commit/78277d73dc64f41958609e39a5c0586bfea47bd3) **`close-issues`**: `completed` on a reopened issue adds its proof to the existing `## Proof` section instead of replacing it, and running it again with the same proof adds no duplicate line.

- [`78277d7`](https://github.com/CheckPickerUpper/skills/commit/78277d73dc64f41958609e39a5c0586bfea47bd3) **`close-issues`** no longer reports a checklist line as lost when it is given a line id (`- [ ] <id>: <same text>`), so an issue's lines can get ids before the commit that proves them. A line deleted outright is still refused.

- [`78277d7`](https://github.com/CheckPickerUpper/skills/commit/78277d73dc64f41958609e39a5c0586bfea47bd3) **`close-issues`** reads a checklist line id that contains an underscore, such as `- [ ] all_or_none: <text>`, and a commit saying `Part of #N: all_or_none` proves it. Before, such a line was read as having no id and stayed open no matter which commit claimed it.

- [`78277d7`](https://github.com/CheckPickerUpper/skills/commit/78277d73dc64f41958609e39a5c0586bfea47bd3) **`correct-by-construction`** reports each class as a short block instead of three paragraphs: the answer in one bold sentence, then for each class a bold label naming what happens and one-line bullets for Now, Where, Class, Fix, Can't come back and Proof, ending with what needs the reader. It also never prescribes a runtime limit, counter or alarm that fires if the bad state returns: the bad state is made unwritable, and the proof is a test or static check that runs before the code lands.

- [`78277d7`](https://github.com/CheckPickerUpper/skills/commit/78277d73dc64f41958609e39a5c0586bfea47bd3) **`correct-by-construction`** now handles a family of things built the same way, such as discount types, transaction types or form submissions. It lists the steps every member goes through, marks each step as shared or written per member, and calls a class closed only when its step is one shared function that members configure by declaration. When one member runs in two places, such as a client and a server, values may differ but code paths may not. The report opens with that list of steps as a table. A new reference, `references/family-steps.md`, works through four families.

- [`78277d7`](https://github.com/CheckPickerUpper/skills/commit/78277d73dc64f41958609e39a5c0586bfea47bd3) **`facts-as-data`**: the census reads code in every language (Zig, Odin, Nim, Julia, OCaml, Vue, extensionless scripts and any other text file) instead of a fixed list of extensions, skipping only prose, data, lockfiles, minified or generated files, media and binaries. A path that gives it nothing to read (a typo, test files only, or only files that are not code) now exits 2 naming the path and what it matched, instead of reporting "No unsettled leads".

- [`78277d7`](https://github.com/CheckPickerUpper/skills/commit/78277d73dc64f41958609e39a5c0586bfea47bd3) **`issues-to-outcomes`** groups a report by who notices each change (the people who use the product, the staff who run it), and writes each item as a short bold headline followed by one "When you do X, Y no longer happens; now Z" scenario, so the reader can scan the headlines and picture each change.

- [`78277d7`](https://github.com/CheckPickerUpper/skills/commit/78277d73dc64f41958609e39a5c0586bfea47bd3) **`ruthless-bottleneck-destroyer`** fixes only the measured cause of a slowdown: a new script, hook, service or check that measures or guards the slow thing is not a speed fix and is built only when the user asks. Before a long run it checks the checkout holds the development branch's latest commits, so it never measures code that is already gone.

- [`78277d7`](https://github.com/CheckPickerUpper/skills/commit/78277d73dc64f41958609e39a5c0586bfea47bd3) **`to-issues-clearly`** now loads every time an issue is about to be filed or reshaped, including a bug an agent finds in the middle of other work and files on the spot, not only when a plan or audit is turned into issues. A decision issue's questions now name the actual thing the reader would see instead of words like "record" or "kind", open with one line on what the thing is for and one concrete case, and give two or three correct options, each with its trade-off in one plain clause and no unmeasured numbers; one option may be marked recommended while the user still decides. A behavior title now refuses code-flow verbs such as "reaches", "passes" or "wired", and a behavior issue's Outcome and Done when say what a person does and sees, with type, function and file names kept to the implementer's section. Titles and bodies are written in exact words: the field's standard terms and the real names, with no invented terms, figures of speech, or categories standing in for the thing. Each issue's Outcome ends with a What changes list in the shape `issues-to-outcomes` reports: a bold headline and one "When you do X, Y no longer happens; now Z" sentence per change, grouped by who notices it.

## 2.2.0

### Minor Changes

- [`e0c3025`](https://github.com/CheckPickerUpper/skills/commit/e0c302584ee36a29e6630f238128e0c5901f38fa) anti-ai-slop-writing: a new skill that loads whenever an agent writes or edits prose for people, such as web copy, articles, documents, emails and release notes. It bans the signs of AI writing, including puffed-up significance, promotional tone, "not X but Y", overused AI words, em dashes, chatbot talk, unfilled placeholders and "In conclusion" endings, and adds a hard ban on lists of three. Each sign comes with what to write instead.

### Patch Changes

- [`754a51a`](https://github.com/CheckPickerUpper/skills/commit/754a51a9daef0e0aae371313b74e1263401f6ab9) cut-extraneous-load: asked to redo an answer, it now only cuts and rewords, never adding facts, code references, tables, options or recommendations the first answer lacked. It also stops putting `file:line` references beside claims the reader will never open, such as answers about what something does.

## 2.1.1

### Patch Changes

- [`b0c2ee6`](https://github.com/CheckPickerUpper/skills/commit/b0c2ee65b76dfbf85b4aac9d2abefb1362d2e674) close-issues: a close that leaves its milestone with no open issue now closes the milestone too. GitHub never closes a milestone by itself, so a milestone whose every issue was done stayed open and kept showing as 100% wherever open milestones are listed. `close_issue.py` reads the issue's milestone after every close (completed, duplicate, out-of-date or not planned) and closes it when nothing in it is still open.

## 2.1.0

### Minor Changes

- [`ab284be`](https://github.com/CheckPickerUpper/skills/commit/ab284be083bd9d62636d7f7840a449a31001d2b4) Ship **`correct-by-construction`** in the **Engineering** bucket, so it installs with `npx skills` and loads from the Claude Code plugin.

  `correct-by-construction` (model-invoked) makes a whole class of invalid states impossible to write, starting from the type system: it traces the writer of the bad state, strips the incident's names to find the class, moves the rule to the earliest owner that can refuse it, deletes every bypass, and proves the former bad shape fails the type checker. `zen-of-checkpickerupper` already cited it as a source.

- [`7e5906e`](https://github.com/CheckPickerUpper/skills/commit/7e5906e9ebcc4ffa2d4fe18cee59ef71195ee299) Ship **`cut-extraneous-load`** in the **Productivity** bucket, so it installs with `npx skills` and loads from the Claude Code plugin.

  `cut-extraneous-load` (model-invoked) changes how an agent writes, never what it does: every sentence serves the reader's question, never the writer's need to show its work. It cuts restated questions, narration, repeated points, phrases that need translating, hedges in place of a lookup and bare numbers, keeps every reason and one checkable pointer per claim, and never cuts a finding to look short.

### Patch Changes

- [`5aeb593`](https://github.com/CheckPickerUpper/skills/commit/5aeb5937d3303d123ec8ce34c0f8b165c5eb6e7e) close-issues: an issue with a reproduction section no longer closes as completed on passing tests alone. `close_issue.py reran` records a rerun of that reproduction under `## Reproduction rerun` and refuses a rerun that runs none of the reproduction's commands. `ready` and `completed` refuse until a recorded rerun shows the bug fixed, so an issue whose tests pass while its reproduction still fails stays open. Suggested by u/MiserableFlatworm337.

## 2.0.1

### Patch Changes

- [`c470154`](https://github.com/CheckPickerUpper/skills/commit/c47015419606d59e9957077b53bebb7f44de03ee) audit-issues keeps a local copy of the repository's issues and fetches only what changed since the last run, so filing a set of issues no longer downloads the whole tracker each time.

- [`a3dfe0c`](https://github.com/CheckPickerUpper/skills/commit/a3dfe0caca14c65f6db1eb62f817ede8565dda39) audit-issues: `audit_issues.py draft` also catches a duplicate written in plain words. It refuses a draft whose title shares rare words with an open issue's title (worth as much as two words no other open title has), lists the three closest titles to read before filing, and its passing message now says exactly what it checked.

## 2.0.0

### Major Changes

- [`3f0ffb6`](https://github.com/CheckPickerUpper/skills/commit/3f0ffb6298ab7c41cf5491f0e49d39c0521c02a5) Remove **`grill-with-docs-requiem`** from the **Productivity** bucket, so it no longer installs with `npx skills` or loads from the Claude Code plugin.

  `grill-with-docs-requiem` (model-invoked) was a design interview that recorded domain language and ADRs as it went. Its owner retired it as unused; the text stays in `skills/deprecated`.

### Minor Changes

- [`771dd49`](https://github.com/CheckPickerUpper/skills/commit/771dd49ef7686121b4eec271f1def4a2454006b3) Ship **`audit-issues`** in the **Productivity** bucket, so it installs with `npx skills` and loads from the Claude Code plugin.

  `audit-issues` (model-invoked) loads when a tracker is to be audited, cleaned up, triaged, merged or swept. `scripts/audit_issues.py` has five commands:

  | Command                                                               | What it does                                                                                                                                                                                                                                                                       |
  | --------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
  | `scan --repo R [--milestone M]`                                       | Lists open work hidden under closed issues (exits 1 while any remains), milestones over 10 top-level issues, groups that look like one cause (error text, one bug in several languages, or two shared file paths or code names), weaker one-signal leads, and workaround premises. |
  | `index --repo R --out FILE`                                           | Writes one line per open issue, the index every batch agent reads in full.                                                                                                                                                                                                         |
  | `draft --repo R --title T --body-file F [--milestone M] [--parent N]` | Checks one issue before it is filed: refuses a likely duplicate cause, a workaround premise, or a milestone pushed past 10 causes until the draft records why it does not apply.                                                                                                   |
  | `plan --repo R --plan P [--verdicts F ...] --page PAGE`               | Checks that every open issue in scope has a complete verdict and writes the short before-and-after page the owner approves, with its approval code.                                                                                                                                |
  | `apply --repo R --plan P [--verdicts F ...] --approved CODE`          | Applies the approved plan: creates new causes, moves slices under them, folds checkbox slices and duplicates in under `(was #N)`, and closes through close-issues, deepest first. Refuses a changed plan; resumes after a failure.                                                 |

  Verdicts are done, duplicate, slice of a cause (checkbox or sub-issue), cause, wrong premise, out of date, still real and unsure, which needs the settling check and why it cannot run. The plan format is in `references/plan-format.md`.

- [`c84d09f`](https://github.com/CheckPickerUpper/skills/commit/c84d09f605746be44a586f1cb22030728a9800a4) Ship **`close-issues`** in the **Productivity** bucket, so it installs with `npx skills` and loads from the Claude Code plugin.

  `close-issues` (model-invoked) loads whenever an issue is about to close. It closes issues through `scripts/close_issue.py`, which refuses a close while sub-issues or checklist lines are open and records the reason in the issue body: the proof under `## Proof`, the owner's quoted decision under `## Not planned`, or, for a duplicate, the survivor carrying the details under `(was #N)`. `to-issues-clearly` now says each sub-issue is closed by the commit that finishes it, with `Part of #N` on earlier commits.

- [`90a47a1`](https://github.com/CheckPickerUpper/skills/commit/90a47a1978823f354bab1e71e3a0047edeb80abd) Ship **`explain-diff`** in the **Engineering** bucket, so it installs with `npx skills` and loads from the Claude Code plugin.

  `explain-diff` (model-invoked) turns a change, diff, branch or PR into one self-contained page: background, intuition with a worked example, a walkthrough in the order the code runs with `path:line` links, what could break, and a quiz. It is based on Geoffrey Litt's `explain-diff` gist and fixes what that gist's readers reported:

  - The quiz is written as data and a script places the answers, so the right one is not in a predictable spot, and the build refuses a quiz whose correct answers are noticeably the longest.
  - `--quiz chat` replaces multiple choice with free-response questions graded in the conversation.
  - The diff and PR text are treated as data, never instructions.
  - A fixed template carries all CSS and JavaScript, so each run spends its tokens on the explanation; `--md` writes plain Markdown for the lowest cost.

- [`ef337a4`](https://github.com/CheckPickerUpper/skills/commit/ef337a427fb862239b9bf8ef79999fc3777ad78c) Ship **`facts-as-data`** in the **Engineering** bucket, so it installs with `npx skills` and loads from the Claude Code plugin.

  `facts-as-data` (model-invoked) moves knowledge buried in logic into one table every reader shares, before a second copy of it exists. It covers four jobs: a census of a codebase, the design of each table, the review of one diff, and a counter-test that keeps code as code when its variation has no real form.

  - `scripts/buried_facts.py <paths>` lists leads (regex alternations of names, `||` chains, literal name lists, runs of branches keyed by a literal) and, with `--record <census.tsv>`, exits non-zero until every lead site has a recorded decision: `table`, `is-table` or `not-data`.

- [`4979604`](https://github.com/CheckPickerUpper/skills/commit/4979604a32d575772c637c88360ee500eb033f48) Ship **`issues-to-outcomes`** in the **Productivity** bucket, so it installs with `npx skills` and loads from the Claude Code plugin.

  `issues-to-outcomes` (model-invoked) makes an agent report finished work as what its reader would notice, instead of a list of issue and PR titles. The report opens with how much of the work shows in the product, describes each visible change as the situation before and now, and describes the invisible work as what was stuck or silently wrong and no longer is. References trail the sentence they support.

  - `scripts/check_report.py` reads a draft report and refuses it while any line opens with an issue or pull-request reference, naming each line.

- [`c9baa2d`](https://github.com/CheckPickerUpper/skills/commit/c9baa2da8ee4560fe8958c28727eafbf39b6f754) Ship **`make-diagram`** in the **Productivity** bucket, so it installs with `npx skills` and loads from the Claude Code plugin.

  `make-diagram` (model-invoked) makes an agent draw any diagram (a system map, flowchart, pipeline or process map) that a stranger can read. It settles the domain with the owner before drawing and keeps the owner's wording corrections in a words file. The mechanism is drawn as more nodes rather than longer box text, every check is a diamond with labelled yes and no branches, and each source of truth gets its own lane. Arrows carry semantic colours with a legend, and the drawing carries no captions or notes.

  - `scripts/check_diagram.py` renders each diagram in light and dark themes, writes both images for the agent to look at, and refuses text under 15px, overlapping or clipped labels, labels on lines, boxes over three short rows, floating nodes and text, decisions missing a labelled yes or no branch, backward or crossing arrows, arrow colours that break the legend, captions, low contrast, and phrases the owner corrected. Three of its rules are judgment calls (long rows, crossing arrows, arrows that point up or back): the agent can leave one standing by writing the finding and its reason in `<diagram>.accepted.txt`, which the owner can read.

- [`8138ac0`](https://github.com/CheckPickerUpper/skills/commit/8138ac0a869d71dc0d088f44edf82da6d1aedc74) Ship **`settle-blockers`** in the **Productivity** bucket, so it installs with `npx skills` and loads from the Claude Code plugin.

  `settle-blockers` (model-invoked) makes an agent decide whether each blocked-by link or claimed blocker between GitHub issues is real before anyone waits on it. Work is blocked only when it cannot be done now, or doing it now means redoing part of it once the blocker lands; a shared file, a merge conflict, a related topic or an existing link never is. Unclear links go to cheap subagents in parallel, each answering the same two questions with file and symbol evidence.

  - `scripts/blockers.py check` lists blocked-by links with no reason line, reason lines with no link, lines with no reason, and blockers that have closed. `keep` and `drop` change a link and its line under `## Blocked by` together and read the issue back.

- [`82515cf`](https://github.com/CheckPickerUpper/skills/commit/82515cf2d8185636d34a91768a2f37873f7db0b9) Ship **`test-hygiene`** in the **Engineering** bucket, so it installs with `npx skills` and loads from the Claude Code plugin.

  `test-hygiene` (model-invoked) holds every test to two facts: it fails when its rule breaks, and no other test already fails for that break. Both are proved by breaking the rule on purpose and recording which tests fail. A test that cannot fail is fixed at its cause, usually code that collapses different failures into one answer; a test another test already catches is deleted; and a new test is written only when nothing existing fails for its break.

### Patch Changes

- [`853c229`](https://github.com/CheckPickerUpper/skills/commit/853c229154431925ce756d369dab70a1c56e428d) audit-issues: `audit_issues.py draft --parent N` no longer refuses a sub-issue for sharing its parent's cause; every other open issue that shares the cause is still flagged.

- [`526f12c`](https://github.com/CheckPickerUpper/skills/commit/526f12cadf7e776e47102bacc472357a668ef33d) audit-issues: the final report goes to the user, or to the conducting agent when an agent asked, with no assumption about a particular terminal or pane setup.

- [`d336b2b`](https://github.com/CheckPickerUpper/skills/commit/d336b2bb71b30570202c31bc29299d18a22bba8f) The catalog's second column is now **Use it when**: each skill's row names the situation you are in when you would reach for it, in plain words, instead of the problem it fixes.

- [`b5bec5e`](https://github.com/CheckPickerUpper/skills/commit/b5bec5ee19d4a37baa318ef0d5ac9b02c5eb6e5d) close-issues: `close_issue.py out-of-date --evidence TEXT` closes an issue whose code or release has moved on, recording the evidence under `## Out of date`, without waiting on the owner. `duplicate` now lets a duplicate close when its survivor carries each of its unticked checklist lines.

- [`e24b0fb`](https://github.com/CheckPickerUpper/skills/commit/e24b0fb2ec58aa4a86d385dda09437cbd0421f21) close-issues: `close_issue.py` explains that `CLOSE_ISSUES_SCRIPT` is ignored by plain `gh` and exists only for a `gh` wrapper that refuses hand-typed closes.

- [`87d955e`](https://github.com/CheckPickerUpper/skills/commit/87d955ef658fba4990f471f5f8da9c1025cbde2d) Make **`to-issues-clearly`** keep every issue fact in the issue body, so a settled decision never reads as open.

  `to-issues-clearly` (model-invoked) now records a settled decision by editing the decision issue itself: a `## Decision` section at the top, ticked boxes, a link to the build issue, then closing it. A decision recorded only in a comment left the issue open, and it read as undecided. A replaced issue now gets `Replaced by` in its body instead of a closing comment. Issue bodies link to a fact another issue owns instead of copying it.

- [`762b875`](https://github.com/CheckPickerUpper/skills/commit/762b8756ccd12e2cd7e90b970e3b4c91320ce464) Make **`to-issues-clearly`** file one issue per cause and fix, so the same bug or the same mechanical change no longer becomes dozens of unrelated issues.

  `to-issues-clearly` (model-invoked) used to tell agents to err granular and split whenever parts could land separately, which turned one false refusal seen in three repositories into three issues and one change applied to forty rules into forty issues. It now defines an issue as one cause with one fix: a new sighting of a filed cause is added to that issue's evidence, and the duplicate search looks for the cause (rule, symbol, owner, command) as well as the words. When one cause's fix lands in pieces, the cause is the parent issue and each piece is a GitHub sub-issue closed by exactly one pull request, so one issue, one pull request still holds.

- [`3438acf`](https://github.com/CheckPickerUpper/skills/commit/3438acf8b32d1cfeea8285c9ad352fd3723201c1) **`make-diagram`** now catches what readers objected to in diagrams the checker had passed.

  `make-diagram` (model-invoked) now has the author read every word as a non-technical stranger before the first render, and draws only flows; rulebooks become tables.

  - An arrow means the target waits on the source, so outputs produced independently branch side by side instead of being chained.
  - Lanes hold only the steps that differ. A step both lanes take is drawn once in a shared flow, and the checker refuses a step drawn twice.
  - A box row holds one item, and the checker refuses comma lists; use bullet rows.
  - Every check states its exact condition, every branch what follows, and every end whether it can be retried. The checker refuses an end box that gives only its name.
  - The checker refuses a diagram with no `<stem>.words.txt`, so the cold read of every word happens before the owner sees it.
  - Levels, ranks and other states with move-up and drop rules go in a table. An arrow back to an earlier state is no longer an accepted judgment call.

- [`0d492f5`](https://github.com/CheckPickerUpper/skills/commit/0d492f5b43dcdee1b3dbe52c5b79d62400bb344a) make-diagram: a box may hold a titled checklist (subheadings ending in ":" and one "• " bullet per concrete thing) beyond the three-row limit. A new judgment rule, `vague`, flags a row joining two things with "and" and no number ("jerseys and the court"). A new rule, `example`, refuses a check unless the diamond or its failure box shows a real case as an "e.g." row. The skill also replaces the system's own nouns (markers, queues, verified records) with the real thing a person sees.

- [`dae1685`](https://github.com/CheckPickerUpper/skills/commit/dae16859cfb781489649a28b2f08a60ac250afef) make-diagram: a phrase in the words file now matches whole words only, so banning "round" no longer refuses "background" or "around".

- [`7e559a3`](https://github.com/CheckPickerUpper/skills/commit/7e559a353776b19c4e5452f881f9604795cd67e9) The catalog in `README.md` and each bucket README is now a table per bucket: each skill with the problem it fixes and an example prompt, instead of a restatement of its frontmatter description. It also says that every skill loads on its own when its situation comes up, except `readonly`.

- [`b34890f`](https://github.com/CheckPickerUpper/skills/commit/b34890f708954642de1b7905dc270f393f2716cf) Reconcile stale skill links before installing current sources.

  Moving a skill between source folders while keeping its name now replaces
  the old owned link. Foreign links and real directories remain protected.

- [`8c7da12`](https://github.com/CheckPickerUpper/skills/commit/8c7da12084635dc531a1193c7a226b15de86e623) Remove stale installed links when a skill source is renamed or deleted.

  The local skill linker removes only symlinks it owns whose source no longer
  contains a skill. Foreign links and real directories stay in place.

- [`2451dca`](https://github.com/CheckPickerUpper/skills/commit/2451dca2af8e6e0f84f0c1dc4a30fd34ddcb8fcf) Say when to reach for each published skill, in its own frontmatter.

  Every published skill (**`antimatter-code-quality-review`**, **`antimatter-codebase-structure-review`**, **`explain-diff`**, **`pizza1`**, **`readonly`**, **`zen-of-checkpickerupper`**, **`audit-issues`**, **`close-issues`**, **`compose-goal`**, **`dependency-trace`**, **`make-diagram`**, **`settle-blockers`**, **`to-issues-clearly`**, **`issues-to-outcomes`**; model-invoked unless noted) now carries `metadata.when`, a short plain phrase such as "an issue is about to be closed", and `metadata.situation`, the group a status screen files it under. Skill behaviour is unchanged.

- [`6c8f526`](https://github.com/CheckPickerUpper/skills/commit/6c8f526a0d66a40284cdc7f198876cf055ca4d8d) settle-blockers: the tests use an example repository and invented issue titles.

- [`b9d3fa4`](https://github.com/CheckPickerUpper/skills/commit/b9d3fa46c29787adc2b0ffdd569ceda32e3b2ccd) to-issues-clearly: each issue is checked with `audit_issues.py draft` before it is filed, so a new sighting of a filed cause, a workaround premise or a milestone pushed past 10 causes is caught before it reaches the tracker. The skill also asks for the proper fix instead of a workaround and keeps a milestone to about 10 causes.

- [`cb74e6b`](https://github.com/CheckPickerUpper/skills/commit/cb74e6b887652dec7d004ac15450f1bbf171a936) **`to-issues-clearly`** settles every blocked-by edge with `settle-blockers` before showing the set, and creates each edge with its reason line through `settle-blockers`' `keep` command.

  The user is no longer asked whether each blocking edge is real; the agent decides with the same test `settle-blockers` uses, and the set shows each edge with its reason.

## 1.0.0

### Major Changes

- [`2efa3c0`](https://github.com/CheckPickerUpper/skills/commit/2efa3c0e31668407db006fa829cf13221e9ecdbf) Ship **`pizza1`** in the **Engineering** bucket, so it installs with `npx skills` and loads from the Claude Code plugin.

  `pizza1` (model-invoked) justifies by correctness, never by convention. If a codebase named every variable `pizza1`, `pizza2`, `pizza3`, that would not make those names good. It loads the moment a design, fix, API or name is defended by "it's what the codebase already does", "the established pattern", "the canonical lane does it", ergonomics, churn, compatibility or scope:

  - Those justifications are banned from the next response. Prevalence and transition size are not evidence.
  - The call is re-derived from correctness, naming the bug the alternative would cause.
  - It stays confident in the correct call even when the codebase already happens to do it.

- [`b0112b6`](https://github.com/CheckPickerUpper/skills/commit/b0112b652b588a1523ae7c5933480f859ad51526) Ship **`antimatter-code-quality-review`** in the **Engineering** bucket, so it installs with `npx skills` and loads from the Claude Code plugin.

  `antimatter-code-quality-review` (model-invoked) is a deep pre-merge review of a commit, PR, branch or diff. It audits correctness, intent, naming, cohesion, types, boundaries, control flow, duplication, cost and allocation, and it checks predictability: does this change add a second way to do something the codebase already does? Every finding needs evidence, a concrete before-and-after and proof that behavior is preserved, and it is reported only if it survives an adversarial attempt to refute it. It draws from Cursor's Thermo-Nuclear Code Quality Review.

- [#7](https://github.com/CheckPickerUpper/skills/pull/7) [`8683b9c`](https://github.com/CheckPickerUpper/skills/commit/8683b9c44c181c4021eddf332db8effc556d9e19) Ship **`antimatter-codebase-structure-review`** in the **Engineering** bucket, so it installs with `npx skills` and loads from the Claude Code plugin.

  `antimatter-codebase-structure-review` (model-invoked) is the structural sibling of the code-quality review. Point it at a commit, PR, branch, directory, module or a whole codebase and it audits hierarchy, nesting, naming, ownership, dependency boundaries and readiness to grow. Use it when a change may distort the repository's shape or before reorganizing ahead of expansion. Each finding names a concrete current-to-proposed change and must survive the same refutation pass.

- [`10304e8`](https://github.com/CheckPickerUpper/skills/commit/10304e898356a57d1a8fe992e55d29340a135d5d) Ship **`readonly`** in the **Engineering** bucket, so it installs with `npx skills` and loads from the Claude Code plugin.

  `readonly` (user-invoked) is a modifier: append `/readonly` to a question or to another skill and the agent proves the answer instead of guessing it. It freezes the working tree state, traces the question to the code that owns it, and treats every other instruction as diagnostic only, so nothing is edited, filed, committed or pushed. "Likely" and "probably" are not allowed for anything the codebase can answer; the result is proved, not found, or unknown after checking.

- [`7b90480`](https://github.com/CheckPickerUpper/skills/commit/7b9048001b3cdcbf3f2bee9b5b453ddb2b553201) Ship **`zen-of-checkpickerupper`** in the **Engineering** bucket, so it installs with `npx skills` and loads from the Claude Code plugin.

  `zen-of-checkpickerupper` (model-invoked) is twenty-one lines for judging designs, fixes, abstractions, types, structure and questions, starting with "Unrepresentable is better than validated." Each line is expanded and traced to the skill it comes from, so the agent reads the line, then its expansion, and opens the source skill only when that line decides the case.

- [#5](https://github.com/CheckPickerUpper/skills/pull/5) [`d83de68`](https://github.com/CheckPickerUpper/skills/commit/d83de6884ee5076ec1a9ed207f0c572c368c71a5) Ship **`compose-goal`** in the **Productivity** bucket, so it installs with `npx skills` and loads from the Claude Code plugin.

  `compose-goal` (user-invoked) turns a task or a set of GitHub issues into one executable goal for another agent, published as a gist, or pulls an existing goal and runs it. Every goal states a human outcome, references live issues, demands proof of real behavior, and spells out what counts as a hard blocker. Material ambiguity is settled with the user before anything is published.

- [`5b923bc`](https://github.com/CheckPickerUpper/skills/commit/5b923bc56ab1b527b0fd8789b5cfe6bab55a7454) Ship **`dependency-trace`** in the **Productivity** bucket, so it installs with `npx skills` and loads from the Claude Code plugin.

  `dependency-trace` (model-invoked) asks what must exist rather than what can be built first. It loads when you ask for dependency order, foundations, what a feature uses or what its dependencies use. It clarifies scope, closes the full recursive capability graph, then derives the order to build it from the lowest foundation up.

- [`ef67d3b`](https://github.com/CheckPickerUpper/skills/commit/ef67d3b250d71b55cde81a827e91d769407b6550) Ship **`grill-with-docs-requiem`** in the **Productivity** bucket, so it installs with `npx skills` and loads from the Claude Code plugin.

  `grill-with-docs-requiem` (user-invoked) is a design interview that presses hard enough to expose the real decisions without making you answer what an expert could infer. It leads with "I lean toward X because Y", asks independent questions together in one batch, and records settled domain language in `CONTEXT.md` and decisions as ADRs as the conversation goes.

- [`22af453`](https://github.com/CheckPickerUpper/skills/commit/22af45370553436d64921350fd410795ffb42dde) Ship **`to-issues-clearly`** in the **Productivity** bucket, so it installs with `npx skills` and loads from the Claude Code plugin.

  `to-issues-clearly` (model-invoked) turns a plan, bug, audit or PRD into GitHub issues whose titles and bodies a stranger can act on:

  - Each issue is written in its verifier's language as an Outcome plus Done when; an unresolved decision becomes a plain-language Question, Why, Questions, Done when issue instead.
  - Issue sets are sized into independent slices, labelled by kind, and bugs carry a priority.
  - Relationships use real sub-issue, blocked-by and duplicate links rather than prose, and a milestone is offered when the issues serve one deliverable.

- [`8fc56bc`](https://github.com/CheckPickerUpper/skills/commit/8fc56bcdaa7b2550f436cefe93b50f6b9bf8bb61) Version the collection. `.claude-plugin/plugin.json` now carries a `version` that tracks these releases, and each release is listed here and on the GitHub Releases page.

  Install everything with `npx skills@latest add CheckPickerUpper/skills` (add `--all` to skip the prompts), or try one skill without installing it with `npx skills@latest use CheckPickerUpper/skills@<skill>`.

  A skill can limit which agents discover it with a `clients` allow-list in its `SKILL.md` front matter, for example `clients: [claude, codex]`. The registered clients are `claude`, `codex`, `gemini`, `antigravity`, `antigravity-cli` and `pi`, listed in `scripts/agent-targets.json`; leaving `clients` out makes a skill universal.
