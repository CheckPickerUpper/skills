---
name: compose-goal
description: "Compose an executable agent goal from a task, tracker issues, or requirement files. Produces a copyable /goal code block with one human outcome, live requirement references, real-behavior proof, subagent and upfront-approval settings, and an explicit hard-blocker contract, then either starts immediately or stops for handoff."
user-invocable: true
argument-hint: "<task description, requirement paths/IDs, or issue numbers>"
short_description: "Compose a verified agent goal."
allow_implicit_invocation: true
metadata:
  when: "handing a job to an autonomous run"
  situation: Working with agents
---

# Compose Goal

Compose one executable goal with a copy-and-pastable `/goal` code block.

<what-to-do>

### 0. Resolve ambiguity and ask the standard execution questions

Before drafting, ask two sets of questions together (omitting anything already
settled by the user's prompt; never ask ceremonial questions or invent answers):

1. **Ambiguity-killing questions** (only when material ambiguity remains about
   the human outcome, scope, target repository, or proof).
2. **Standard execution questions** (use this exact plain wording):

   - **Start now or send only?**
     > **Should I start this goal now in this session, or just send the copyable `/goal` block without starting?**
     > 1. **Start here now.** Print the `/goal` code block and begin executing it in this session right away.
     > 2. **Send the goal and don't start.** Print the copyable `/goal` code block so you can run it in another session.

   - **Subagents**
     > **How many subagents may run at once?**
     > 1. **Parallel (default cap, e.g., 3)** so independent pieces run at the same time.
     > 2. **Solo (0 subagents)** to keep all work in one thread.
     > 3. **Custom number** (state the limit).

   - **Upfront approval for steps that normally pause** *(include ONLY when the
     goal clearly requires one; fill in the exact actions from this goal, never
     ask generically)*
     > **To finish unattended, this goal will need to `<exact actions, e.g., add new tests for checkout / tag and publish v2.1 / run the production migration>`. Should I go ahead with those automatically, or pause for your sign-off?**
     > 1. **Approve them upfront.** Run `<exact actions>` automatically when reached so the run finishes without stopping.
     > 2. **Pause and ask.** Stop when `<exact actions>` is ready and wait for your go-ahead.

Wait for the user's answers before drafting or starting.

Completion criterion: every material ambiguity and applicable standard question
is answered.

### 1. Load the drafting contract and live sources

Read [Drafting rules](#drafting-rules) below before drafting.

Read the target repository's instruction files and inspect the commands that
define its test, build, and verification surfaces. Follow those instructions
when composing the goal.

Read every live requirement source the request names:
- For local requirement, spec, or commitment files: read each file directly.
- For GitHub issues (when the repository uses them): read each issue's full
  body with `gh issue view <number> --repo <owner/repo> --json number,title,state,body`.

Use those sources as composer input. The drafted goal records live references
(file paths, IDs, or issue numbers), never copied requirement bodies or copied
acceptance criteria.

Completion criterion: the user request, target repository, relevant
instructions, live requirement sources, and available proof surfaces are
identified.

### 2. Establish the outcome

Write the human outcome before listing implementation work. State what a person
can do when the goal is complete, what must be true in the product, and why it
matters.

Treat crate counts, file migrations, deleted languages, closed issues, and
proof files as means or evidence. They may constrain or verify the work, but
they cannot replace the outcome.

Keep one goal to one coherent human outcome. If the request contains separate
outcomes, resolve that split before drafting instead of flattening unrelated
work into one goal.

Completion criterion: the outcome can be read without opening the repository,
and every requested behavior has a place in that outcome.

### 3. Run the traceability gate

For every behavior named in the outcome, privately map four things:

- the source of the requirement (user request, live file/ID, or live issue);
- the implementation surface that is in scope to make it true;
- the real product, API, client, or test state that proves it; and
- the output the executing agent must show in the transcript.

A verification step is traceable only when all four are present. A screen,
route, or workflow may be absent today when the goal explicitly includes
building it. A proof-only screen is never an implementation surface.

When a required verification step names behavior outside the goal's boundaries,
ask one focused question or report the exact orphan requirement before
proceeding. Do not fill the gap with a fake page, state-changing buttons that
touch no product state, a screenshot, a recording, or a file whose existence
only proves that the artifact was made.

Completion criterion: every outcome behavior and verification step has one
requirement source, one in-scope implementation path, and one real proof
surface, or the goal is held for the user's decision.

### 4. Draft the goal

Follow the exact structure in [Goal shape](#goal-shape).

Include:
- the human outcome and short current-state paragraph;
- the subagent concurrency limit chosen in Step 0;
- any upfront-approved actions (or explicit pause points) chosen in Step 0;
- live references to any requirement files, IDs, or issues (never copied bodies);
- concrete `Verified by:` clauses and transcript-visible verification steps;
- the behavioral contract and hard-blocker list from [Drafting rules](#drafting-rules).

### 5. Output the copyable `/goal` code block

Always output the goal in a fenced code block so the user can copy and paste it
directly:

- When the goal is compact, put the full `/goal ...` prompt directly inside the
  code block.
- When the goal is long and being handed off to another session, save the full
  goal to a durable local file outside the repository (for example,
  `~/.local/state/agent-goals/<slug>.md`, never a session scratch directory
  that disappears when this session exits) and print a short copyable `/goal`
  code block pointing at that file:

~~~text
/goal Read and complete the agent goal at <local-goal-path> exactly as written. Done when <verification sentence>; paste each verification command's output into the transcript as proof. Keep working until every verification line is true. Stop only on a hard blocker or if I say stop.
~~~

### 6. Start or stop

- If the user chose **Start here now**: begin executing the goal immediately
  after printing the code block.
- If the user chose **Send the goal and don't start**: stop after printing the
  copyable code block (and the local file path if saved). Do not edit repository
  files or start implementation.
</what-to-do>

## Drafting rules

Composer-facing: this section is drafting guidance. Copy only the behavioral
contract and hard-blocker list into a goal. Never publish this rulebook as part
of the goal.

The goal is an execution contract, not a backlog export. It tells an agent what
a person must be able to do, how that behavior is owned, and what evidence will
prove it.

### Outcome before implementation

The first sentence names the human outcome. The paragraph beneath it explains
the current state, the failure it causes, and the state the goal creates.

Implementation details belong in the task, constraints, or boundaries. Issue
closure, deleted files, migrated languages, crate counts, screenshots, and
recordings are not outcomes.

A useful cold-read test is: can a person who has never opened the repository say
what they will be able to do when the goal is complete?

Example:

~~~text
BAD
# Agent Goal: Finish the API migration
Verified by: a browser recording shows signup, booking, deposits, and history;
rust-backend-walk.gif exists.

GOOD
# Agent Goal: Let an operator complete and review the full booking workflow in the product
When this is complete, an operator can sign up, invite staff, connect payments,
take a registration and booking deposit, schedule the balance, hold and release
a damage deposit, message a customer, store a file, and see who changed each
record and when.

The recording, if requested, is evidence of those real actions. It is not the
thing being built.
~~~

The good form makes a fake page visibly insufficient because the outcome is a
product capability, not a file or recording.

### One outcome and full scope

One goal carries one coherent human outcome. Keep every requested behavior that
belongs to that outcome. Do not rename a large task as a smaller migration or
split it into unrequested phases.

When multiple requirements or issues are involved, check that every reference
contributes to the same outcome. An unrelated item, a second user outcome, or a
separate product decision needs a separate goal or one focused user decision
first.

The goal's completion test is whether the person can perform the outcome. A
goal that can be completed by closing issues or deleting files has lost the
product target.

### Requirements are live references

Requirement files, commitment notes, and tracker issues are composer input and
execution-time source material. Read each live source while composing so the
outcome and traceability are grounded in the actual request. Record only the
live references (paths, IDs, or `<owner/repo>#<number>`) in the goal:

~~~markdown
## Requirements in scope

Read each live source before changing files or verifying the result:

- <path, ID, or owner/repo#number>
~~~

Do not paste full requirement bodies, copied acceptance criteria, or
paraphrased sections into the goal. That creates a second requirement store
that bloats the goal, drifts from the source, and hides ownership.

At execution time, read each live source again. If a source changed and now
conflicts with the goal outcome, boundaries, or verification contract, report
the reference and the conflict before writing.

Tracker or task status is bookkeeping, never proof that the product behavior
works. The goal must name the command, request, or observable state that proves
each behavior.

### Traceability gate

Build a requirement-to-proof map before drafting:

| Human behavior | Source | In-scope implementation | Real proof |
| --- | --- | --- | --- |
| the person can complete ... | user request, file/ID, or repo#N | product/API/client/test path | command and output or observed state |

The map may stay in scratch notes. The goal must still make the outcome,
boundaries, live references, and proof surface explicit.

Every verification step must point to a behavior in the outcome. Every behavior
must point to a requirement source and an in-scope path that can make it true.

A screen, route, or browser flow missing today is valid only when the goal
includes the work that creates or repairs it. If the goal excludes that work,
the verification step is orphaned. Hold the goal and ask one focused question
or report the exact missing scope.

A screenshot, video, GIF, fixture, or report is evidence only when it records
real product behavior. It becomes a deliverable only when the user explicitly
asks for that artifact as the outcome. A proof artifact cannot create a missing
screen, database row, payment, message, file, or history record.

For browser proof, each step must use the real product or API-backed
application, perform a real user action, and leave or reveal real state. A
static page with buttons that only update local display state proves only that
the static page works.

The executing agent must surface the relevant command output, API response,
database state, or browser result in the transcript. Silent success and file
existence alone are not enough when the claim is behavior.

### Evidence rules

Start with one line:

Verified by: <concrete evidence joined with AND>.

Each clause names:

- the behavior it proves;
- the command, request, or interaction that exercises it; and
- the output or state that counts.

Use live references for detailed acceptance criteria, plus the concrete proof
surface. Do not use these as sole gates:

- works as expected;
- looks good;
- tests pass without a runner and output;
- all issues or tasks are closed;
- a screenshot, recording, or GIF exists;
- a page contains the requested labels.

Join independent gates with AND. An AND gate is valid only when every clause
proves part of the same human outcome. Remove a clause that has no owner,
implementation path, or real proof.

When the work is testable, end the goal with the exact repository test
invocation discovered from the repository's scripts or instructions; never
guess a runner. For docs, chores, and config, use a concrete file-content,
grep, or other runner-free check.

### Goal shape

Draft in this order:

1. `# Agent Goal: <plain-language outcome title>`
2. One short current-state paragraph.
3. `## Before the first edit`: the skills and repository rules the executing
   agent (and every subagent brief) loads before its first edit, by name.
4. `## Execution settings`: the user's chosen subagent concurrency limit
   (solo, default cap, or custom number) and any upfront-approved gated actions
   (or explicit pause points).
5. `## Work in parallel` (when subagents > 0 and work splits across files): run
   up to the chosen limit of workers, each in a worktree of its own, and
   review every diff before landing.
6. The full task in imperative voice.
7. `Verified by: <concrete, AND-joined evidence>.`
8. `## Requirements in scope` (only when live files, IDs, or issues apply).
9. `## Verification`, with one bullet per command or interaction and the output
   that counts.
10. `## Constraints` and `## Boundaries` (including the natural surface and an
    escape hatch for a shared dependency that needs to change).
11. `## Between iterations`.
12. The behavioral contract below.
13. The hard-blocker list below.

The title and paragraph stay in plain product language. The task carries the
implementation detail. The requirements section points at live ownership. The
verification section proves the outcome. Do not add drafting commentary,
backlog summaries, or copied requirement bodies.

### Behavioral contract while pursuing this goal

1. Keep the human outcome as the target. Treat task closure, migrations,
   screenshots, recordings, fixtures, and file lists as means or supporting
   proof.
2. Prove real behavior. Drive the actual product, API, client, or test path and
   show output that establishes the resulting state. A visual artifact cannot
   substitute for missing product behavior.
3. Read every referenced requirement live before implementation and
   verification. Use current text only when it still fits the outcome and
   boundaries.
4. Keep the full requested scope. When normal implementation work is difficult,
   inspect more code, find the owning path, and continue.
5. Surface transcript-visible proof for every verification clause. Show the
   command, request, interaction, and confirming output or state.
6. When a UI step lacks an in-scope real product path, report the exact orphan
   requirement instead of making a proof-only screen.
7. Continue until every outcome and proof gate is true. Do not add a turn or
   time limit.
8. Follow the target repository's instruction files. This goal does not
   override system, platform, or repository rules.
9. Respect the subagent cap and upfront-approval settings recorded in
   `## Execution settings`.
10. Stop only for a hard blocker from the list below or when the user says stop.

### Hard blockers

Hard blockers are the only reasons to stop short of the verification gate:

- Authentication failure that no command can recover, such as an expired token
  with no refresh path.
- Network unreachable for a required remote operation.
- Irrecoverable merge conflict in business logic that the agent cannot resolve.
- Build environment corrupted beyond recovery in the current session.
- A gated action that the user chose to pause for rather than approve upfront.
- A required behavior or verification clause has no implementation path inside
  the goal's boundaries, and adding that path would change the requested
  outcome or scope. Report the exact clause, the missing path, and the decision
  required.
- A live requirement materially conflicts with the goal's outcome, boundaries,
  or verification contract and cannot be reconciled without user direction.
- The user explicitly says stop in a follow-up turn.

These are normal work, not blockers:

- Hook, lint, type, or test failures. Fix the implementation or the test's
  wrong invariant and continue.
- A large requirement set or a long implementation.
- A missing screen when the goal explicitly includes building the screen.
- A long live requirement file or issue body. Read it; do not copy it into the
  goal.
- An artifact that has not yet been produced when it is only supporting proof.
- Uncertainty about an implementation path. Read more code and find the owner.
