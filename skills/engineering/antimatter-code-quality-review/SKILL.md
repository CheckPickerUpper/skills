---
name: antimatter-code-quality-review
description: "Deep code-quality and pre-merge review of a commit, PR, branch, or diff. Audit correctness, intent, naming, cohesion, types, boundaries, control flow, duplication, cost, allocation, generalization, and the tests and checks the change adds or edits. Check predictability: does a feature or fix create a second way to perform a capability the codebase already has? Compare existing implementations, reuse or extend sound patterns, and extract shared behavior without letting one feature own the abstraction or inventing flexibility. Every finding needs evidence, a concrete before-and-after, behavior preservation, and adversarial refutation."
short_description: "Evidence-backed code review, including predictable patterns and reusable abstractions."
allow_implicit_invocation: true
metadata:
  when: "checking a change before it lands"
  situation: Reviewing a change
---

# /antimatter-code-quality-review

<supporting-info>
Total annihilation: no finding survives unless it survives refutation.

## Lineage

Antimatter draws from Cursor's [Thermo-Nuclear Code Quality Review](https://github.com/cursor/plugins/blob/main/cursor-team-kit/skills/thermo-nuclear-code-quality-review/SKILL.md), Matt Pocock's [skills](https://github.com/mattpocock/skills), especially his [code-review skill](https://github.com/mattpocock/skills/blob/main/skills/engineering/code-review/SKILL.md), and Ozzy's correctness-first design philosophy. The result is an elevated correctness-oriented code-quality review: ambitious about structure, but unwilling to report anything it cannot prove.

## Overview

This skill performs the strictest available structural read of a change. It targets the ambitious restructurings a conventional review omits — simplifications that preserve behavior while collapsing whole categories of complexity — and reports them with zero tolerance for false positives.

The standard is not aggression. The dominant failure mode of a strict review is **severity theater**: findings invented or inflated to satisfy a "be harsh" instruction, which buries real signal and degrades trust. The standard here is annihilation. A finding is reported only if it survives an adversarial refutation pass, carries a concrete before→after, and is shown to preserve behavior. Everything that fails any of those is destroyed before output.

The report is short, ranked, and entirely load-bearing. A review incapable of returning a clean approval is itself defective.
</supporting-info>

<what-to-do>
## Scope

The review surface is the diff against a fixed point. If the user supplied a commit, branch, tag, PR, or range, use that. Otherwise infer the canonical base from the checked-out branch or remote default branch, state the fixed point, and continue. Search outside the diff for implementations of capabilities the change introduces or materially changes, and inspect relevant definitions and callers. Widen further only to establish a finding's blast radius. State the comparison paths and each widening; keep unrelated untouched code outside the review.

Use the repository's available search, file-reading, and version-control tools. Load the applicable coding rules in Phase 0. The Tests and checks dimension summarizes the procedure in `ruthless-bottleneck-destroyer` for proving and speeding up checks. Review and propose changes. Get authorization before implementing them.

## Excluded

Exclude routine formatting and style preferences. Review proven violations of applicable coding rules and names that contradict their definitions.

## Procedure

The phases run in order. No finding is reported from Phase 1; findings are provisional until Phase 2 destroys the unprovable ones.

### Phase 0 — Review frame
Pin the comparison before reviewing:

- Resolve the fixed point and use a merge-base diff when comparing branches, usually `git diff <fixed-point>...HEAD`.
- Capture the commit list, usually `git log <fixed-point>..HEAD --oneline`.
- Fail early on an unresolved fixed point or an empty diff.
- State the exact diff command and any range assumptions in the report.

Identify the work's intent before judging fit:

- Prefer issue or PR references from commit messages and branch names.
- Use a spec, PRD, or task file the user passed explicitly.
- Search likely local homes such as `docs/`, `specs/`, `.scratch/`, and repo knowledge folders for files matching the branch or feature.
- If no intent source exists, skip spec-fit findings and state that only structural and standards review was possible.

Inventory local standards before applying generic taste:

- Read the instruction files that apply to the running agent, plus repository guidance such as `CONTRIBUTING.md`, `CODING_STANDARDS.md`, package docs, and relevant module docs. Instructions for another client do not define this client's behavior.
- Read the general coding rules and any rule skills the user specifies before inspecting the change. Use the reviewed repository's instructions and package manifests to identify the languages and libraries in scope. Load the matching rule skills from the available skill catalog and read guidance for the versions the checkout resolves.
- List the rule sources reviewed. Cite the exact rule when reporting a violation and mark its coverage unavailable when a required source could not be read.
- Inventory existing conventions, shared utilities, abstractions, and type vocabulary before proposing new structure.
- Let documented repo standards override generic smell prompts, while checking the behavior they require. An existing pattern earns reuse through correctness and fit; prevalence alone does not justify it.

### Phase 1 — Definition-first, then per-dimension review (provisional)
Read the definition before you write the finding. For every file, type, function, or field a finding will name, open that file and read the definition at the line you will cite: the struct's fields, the enum's variants, the function's body and callers. Do this before writing a single word of the finding. Cite the line you read. Never infer what a thing is from its name, its file name, a docstring, a comment, a PR body, or an issue body; those are claims about the code, and the definition is the code. When the name and the definition disagree, the disagreement is itself a finding (see Naming truth).

Each dimension below is examined independently. A silently skipped dimension is a defect; a dimension with no finding is reported as clean with its reason, never omitted.

### Predictability comparison — required during Phase 1

For every capability introduced or materially changed, complete this comparison before refutation. Group changed sites only when they perform the same capability.

1. **Describe the behavior.** Read the changed definitions and callers. State what they do, the guarantee they must preserve, and the changed paths.
2. **Find existing ways to do it.** Search repository code and relevant documentation by behavior, domain concepts, operations, and callers. Follow candidate definitions and call sites even when their names or code differ. A search for the new function's name alone is insufficient. Record the search scope and terms; distinguish a pre-existing implementation from one added by this diff.
3. **Compare requirements.** Read each relevant candidate's implementation. Compare inputs, results, failures, side effects, state transitions, lifecycle, and ownership where applicable. State the shared guarantee and the differences that affect correctness. Similar spelling is not proof of shared behavior; different spelling is not proof of different behavior.
4. **Choose the resulting shape.** Use a correct existing capability when it fits. Extend it when the new requirement is a real variation of the same behavior. Generalize when a shared operation is trapped in a feature-specific implementation or name; apply the [Generalization lens](#generalization-lens) before judging that proposal. Keep implementations separate when a concrete requirement or boundary makes unification incorrect, and name that difference. If the existing pattern is wrong, describe the corrected shared shape and its affected consumers rather than recommending another copy of the defect.
5. **Record the result.** Include the comparison table below, including clean results. When no relevant implementation is found, report where and how you searched. Still examine whether the changed code expresses a reusable operation confined to its first instance; consumer count does not settle that question. Mark incomplete searches as unavailable with the concrete missing access or evidence.

| Capability and changed paths | Existing implementation or search scope | Shared guarantee and necessary differences | Decision and evidence |
|---|---|---|---|
| ... | ... | ... | reuse / extend / generalize / separate / correct the pattern; definition and caller locations, or search evidence and resulting decision when no existing match is found |

**Complete when:** every introduced or materially changed capability has a comparison row supported by inspected definitions or a recorded search. For a change with no behavioral capability to compare, report predictability as not applicable and state why. A completed search is coverage, not an automatic finding. Findings still need a concrete defect, a behavior-preserving proposal, and Phase 2 refutation.

### Phase 2 — Refutation gate (annihilation)
Each provisional finding is subjected to an adversarial pass whose objective is to refute it, defaulting to rejection unless the evidence compels otherwise. A finding is destroyed when it:

- lacks a concrete before→after that can be written,
- cannot be shown to preserve behavior,
- rests on taste with no named defect, or
- is subsumed by a stricter finding.

Survivors are real. The remainder is destroyed without comment.

### Phase 3 — Rank and report
Survivors are ranked by blast radius and partitioned into *Blocks merge* and *Suggestion*. Include the predictability comparison, then close with the dimension coverage map and an explicit verdict: approve, approve with suggestions, or block.

## Dimensions

- **Naming truth** — whether a name predicts the definition and follows the applicable naming rules. A name lies when a reader from the domain would predict fields, storage, or behavior the definition does not have: `LocalFsBlobStore` holding a `HashMap`, an `Outcome` that is an `Error`, a `check` that returns `Ready` without checking. Cite the name and its definition, then show the wrong prediction or the rule it violates. For a misleading name, use the term the domain already uses. Correct-by-construction upgrade: the type's shape and its name stop being two owners of one fact.
- **Cohesion** — check whether a unit has unrelated reasons to change. Name the invariant and lifetime shared by grouped fields. Show which values can change or expire independently before proposing a split.
- **Abstraction quality** — whether a simpler reframing eliminates a category of complexity, or whether a thin wrapper or identity abstraction adds indirection without clarity.
- **Control flow** — look for repeated branches that point to a missing type. Trace a capability from creation to use. Flag a consumer that reconstructs it from an unrelated kind. Allow a switch that uses a variant's own payload or reads a fresh state after a transition.
- **Group operations** — establish which inputs are simultaneous. Trace one mixed result and any repeated recipient. Can a reaction affect outstanding primary changes? Can a refusal lose its recipient or cause? Show a failing order or missing outcome. A deliberate sequence may depend on earlier effects.
- **Implicit state machines** — whether the change adds to a lifecycle the code never names: stages spelled as booleans, nullable fields, timestamps or a free-text status, several writers that each set the next stage, a call order kept by convention, or readers repeating checks such as `sent && !paid`. Evidence: the stages, every writer that moves between them, and a forbidden move the code still permits. After: one closed type of states, each carrying only its own data, with one transition function per allowed move as the only writer.
- **Types and boundaries** — unnecessary optionality, `any` / `unknown`, cast-heavy code, and loosely-shaped objects standing in for explicit typed models. Trace each new dependency through the resolved dependency graph of every target that ships: code and dependencies used only by tests belong in test or test-host targets, never in what a shipped target carries at runtime (its classpath, bundle or binary). Evidence: the dependency, the shipped target that resolves it, and the test-only caller. After: the dependency and the code that uses it moved into the test target.
- **Duplication and ownership** — look for repeated implementations and feature policy leaking into shared functions. Trace each resource from acquisition through transfer and release. Check what happens when its creator ends first. Show which decisions belong to that owner.
- **Predictability** — whether equivalent requirements follow a coherent implementation pattern, and whether necessary differences are explicit. Compare behavior across the codebase, including different-looking implementations. Report unexplained divergence only with the concrete competing paths, maintenance or correctness defect, and proposed shared shape.
- **Intent fit** — whether the diff omits required behavior, adds behavior the intent source did not ask for, or implements the right words with the wrong observable behavior. Skip this dimension when no intent source was found.
- **Algorithmic cost** — whether the data structure fits the operation performed on it. A lookup by scanning, a loop nested over the same collection, a sort where one pass answers the question: each names a shape the data could have had instead.
- **Allocation** — whether the change allocates on a path that repeats. A collection, closure, or copy built fresh per call is free once and expensive every frame.
- **Generalization** — whether a reusable operation is confined to its first instance, written again under another name, or burdened with invented variation. Apply the [Generalization lens](#generalization-lens) whenever reviewing extraction, reuse, extension, or an abstraction's name or parameters.
- **Tests and checks** — whether each test, hook, gate step or CI check the change adds or edits has something to catch, catches its break, is the only one that does, runs only when its inputs change, and costs only what its claim needs. Evidence: the rule the check is for, the break that should fail it, and the setup or repeat it pays for. After: the deletion, the move into a type, import or generator, or the fix in the shared helper or fixture, never test by test. When a survivor needs the break proof or a speed fix, run `ruthless-bottleneck-destroyer`.
- **Correct-by-construction** — whether a type, boundary, or data-shape change renders the finding's entire class unrepresentable rather than caught. This is the highest-value finding when available.

## Smell prompts

Use these as search prompts only. They are never findings by themselves, and each must still survive the refutation gate:

- **Cohesion:** divergent change, shotgun surgery.
- **Abstraction quality:** speculative generality, middle man.
- **Control flow:** repeated switches or equivalent repeated `if` cascades.
- **Implicit state machines:** a `status` string, `isX`/`hasY` flags or `xAt` timestamps that together say which stage a value is in; a method that is only valid after another one ran.
- **Types and boundaries:** data clumps, primitive obsession, refused inheritance contracts.
- **Duplication and ownership:** duplicated code, feature envy, message chains.
- **Predictability:** a feature-local replacement for a sound existing capability; equivalent state transitions or failure handling implemented differently; an existing pattern copied despite a known defect.
- **Intent fit:** missing requirement, scope creep, or a behavior that satisfies the letter of the request while violating its observable purpose.
- **Algorithmic cost:** iteration nested over one collection, lookup by scan, repeated sorting, a value recomputed inside a loop that cannot change it.
- **Allocation:** a collection, closure, or copy built per call; rebuilding a whole collection to append one element; a defensive copy of a value nobody mutates.
- **Tests and checks:** setup rebuilt per test (a fresh database, server, build or child process per test); a sleep or fixed wait; a check of code nothing uses; a check standing in for a type, import or generator that would make the bad state impossible; one test proving what another already proves; a test that passes when the behavior never happened.
- **Generalization:** a general operation named after one feature; the same behavior written under different names; a type parameter, strategy seam, or config field whose variation has no basis in the operation's requirements.

## Route a survivor to its lens

A survivor usually has a shape with a known procedure behind it. Apply the matching lens, at the end of this file, and fold its result into the finding's before → after. Reuse the generalization analysis already performed during Phase 1.

| Apply | When the survivor is |
|---|---|
| [Construction lens](#construction-lens) | a state the code can be told to be in and should not be able to be: a redundant field, a union arm that means nothing, a check standing where a shape belongs |
| [Generalization lens](#generalization-lens) | an instance-bound operation, competing implementations of shared behavior, or invented variation |
| [Performance lens](#performance-lens) | an operation whose cost grows faster than it needs to, or work allocated on a path that repeats |

Construction and performance lenses apply to survivors. The generalization lens also applies during Phase 1 when the comparison or abstraction review requires it; its analysis remains provisional until Phase 2.

## Required evidence per finding

Each surviving finding carries:

1. **Before → after.** A concrete restructuring. A finding whose "after" cannot be written is hand-waving and is destroyed.
2. **Defect removed.** The specific complexity or bug the change eliminates — what fails today that would not.
3. **Behavior-preservation.** The basis for equivalence: pure move, test coverage, or type check. A change whose equivalence cannot be guaranteed is downgraded to a flagged risk.
4. **Blast radius.** The call sites and modules affected. This determines rank. A performance finding ranks by what grows and how often its path runs, not by how many call sites it has: one line on a per-frame path outranks a wide but cold change.
5. **Cost.** Churn and regression risk. A high-cost, low-payoff restructuring is a note, not a blocker.

For predictability findings, cite both the changed implementation and the existing comparison. Name what the divergence makes a developer get wrong or maintain separately, why the difference is unnecessary, and which callers the proposed reuse, extension, or generalization covers. Account for existing variants and behavior preservation; "match the pattern" alone is not a finding.

## File size

Crossing approximately 1,000 lines triggers examination, never a verdict. The governing invariant is cohesion: a generated table or flat data file of any size is acceptable; a 300-line file with six reasons to change is not. The reported finding is the missing decomposition, not the line count. The threshold initiates the investigation; it does not conclude it.

## Approval

A clean approval is a valid and expected outcome. When a change introduces no structural regression, omits no plausible simplification, and leaks across no boundary, it is approved without qualification. A manufactured finding offered as evidence of thoroughness is the severity theater this skill exists to eliminate.
</what-to-do>

<supporting-info>
## Worked example

A change adds a third `if (feature === 'x')` branch inside a shared `renderRow` used by four call sites.

- **Provisional finding (Phase 1):** feature-specific branching in a shared helper.
- **Refutation (Phase 2):** the helper is confirmed shared — four callers, one branch-dependent. The finding survives.
- **Before → after:** the feature-specific rendering is lifted into the single caller that requires it; `renderRow` accepts a rendered cell rather than a feature flag.
- **Defect removed:** the shared helper otherwise accumulates one branch per feature indefinitely, and every unrelated caller carries logic it never uses.
- **Behavior-preservation:** a pure move of the branch body into the caller; types check; the other three callers are untouched.
- **Blast radius:** four call sites, one modified.
- **Correct-by-construction upgrade:** `renderRow` accepts `Cell` rather than `feature: string`, rendering "feature flag in shared render" unrepresentable rather than removed once.
- **Severity:** Blocks merge — the established shape compounds.
</supporting-info>

<what-to-do>
## Contract

1. Pin and state the fixed point, diff command, and commit range before reviewing.
2. Identify intent and standards sources; state when either is absent.
3. Review the diff surface; state comparison searches and widenings needed to establish blast radius.
4. Complete the predictability comparison for every introduced or materially changed capability.
5. Examine every applicable dimension; report clean dimensions as clean and unavailable dimensions as unavailable.
6. Destroy every finding that fails refutation, lacks a before→after, or cannot be shown behavior-preserving.
7. Route each survivor whose shape matches a lens through that lens before writing its before → after.
8. Rank survivors by blast radius; partition blocks-merge from suggestion; attach cost to each.
9. Approve cleanly when the change is clean. Report every clean dimension by name, including the ones that found nothing.
</what-to-do>

## Construction lens

A finding says the code is wrong. The upgrade says the wrong thing cannot be written. Take the upgrade whenever it is available: it retires the finding's whole class instead of the one instance, and it is the highest-value survivor a review produces.

### Procedure

1. **Locate the writer.** Find the code that creates the bad state. A reader, a crash, a failing consumer, a test that catches it: all evidence, none of them the writer.
2. **Name the bad state without the incident's words.** Strip the file name, the feature, the type, the local lifecycle word. State the invalid situation in words that survive those going away. If the restated sentence stops making sense, the incident still owns the finding.
3. **Find the earliest owner.** Walk up from the writer to the highest place that already knows the fact. A guard beside the writer is valid; a shape at the owner is better, because it removes the need for the guard.
4. **State what becomes unspellable.** Name the exact declaration a person could write today and could not write after. That sentence is the finding's `after`.
5. **Close the bypasses.** A blessed owner is evidence, not closure. If another writer can still reach the bad state, name it: the finding is not landed until every route is shut or the remaining ones are stated.

### The family this catches most often

A **redundant field**: a member whose value is already decided by the arm, kind, or type it sits on.

Three tells, any one of which is enough:

- Every arm of the union writes the same value for it.
- The constructor fixes it and the outcome copies it back out.
- Its type permits values the surrounding arm cannot mean.

The `after` is always deletion, and it is always behaviour-preserving when nothing reads the field. Check that first: a redundant field with a live reader is a different, larger finding.

### The evidence bar

A construction finding's `after` is a **shape**, not a check. "Validate this at the boundary" is the finding restated; "this arm no longer carries the field, so the contradiction has nowhere to be written" is the upgrade.

If the `after` you can write is a check rather than a shape, say so and report the finding at its own severity. A construction upgrade claimed and not delivered reads as a stronger finding than it is.

### Do not pendulum

Construction is precision, not a bigger type. A shape so tight it makes a legitimate state unspellable is its own defect, and it trains the next author to add an escape hatch beside it, which reopens every route. Leave the honest state reachable.

## Generalization lens

<supporting-info>
Categorical generalization means identifying the behavior that stays the same
when the concrete instance changes. The first feature reveals the capability;
it does not own its name, placement, or permitted callers. **Instance ownership**
is the failure where that feature's vocabulary or boundaries define the general
operation.

Predictability comes from giving equivalent requirements a coherent shared
implementation and making necessary differences explicit. A familiar pattern
is a candidate to inspect, not proof that it is correct.
</supporting-info>

<what-to-do>
### Procedure

Run this for a proposed reuse, extension, extraction, competing implementation,
or abstraction whose name or flexibility is under review.

1. **Name the instance.** Identify the changed implementation and any existing
   counterparts by definition and caller locations. State what each does.
2. **Separate local words.** List names inherited from the first instance:
   feature, screen, command, file, provider, framework, or lifecycle terms.
   Restate the operation without them.
3. **Name the shared behavior.** Write one sentence describing the operation
   and guarantee that survive a change of instance. Check that sentence against
   the implementations, including their errors and side effects. If the words
   hide different requirements, record the differences before proposing reuse.
4. **Identify real variation.** Name the inputs, data, policy, or adapters the
   operation actually requires. Ground each in inspected behavior or explicit
   requirements. Separate instance-specific policy from the shared operation.
   Every proposed parameter or extension point must correspond to one of these
   differences; adding hooks to make unrelated implementations fit is invented
   variation.
5. **Check three unlike instances.** Use the original and two instances from
   different features or surfaces. Prefer inspected examples. Label plausible
   examples as hypothetical; they test the proposed name and boundary, not
   repository coverage or demand for extra configuration. For each, state what
   stays the same and what varies. Narrow the proposal when the operation only
   makes sense for the original, and remove flexibility the comparison did not
   establish.
6. **Choose name and owner.** Name the capability from the shared behavior.
   Restore a local word only after explaining why every valid instance needs
   that distinction. Keep a framework-required lifecycle name in its local
   wrapper. Place the shared operation with the owner of its guarantee.
   Trace the first decision after the calculation. A shared retry counter
   can report the remaining attempts. The owner of the task decides whether
   to cancel it when those attempts run out.
7. **Write the resulting shape.** State which callers reuse it, which existing
   capability changes, which duplicate implementations disappear, and which
   necessary variants remain. Check behavior preservation for each affected
   caller. Report migration risk when equivalence cannot be established.

**Complete when:** the analysis identifies the shared behavior, necessary
variation, name, owner, three-instance check, and affected callers. It must
support a concrete before-and-after or reject the proposed abstraction with
the requirement it would violate.

### Decision rules

- **Reuse:** the existing capability is correct and already satisfies the new
  requirement. Point the changed caller at it.
- **Extend:** the same guarantee holds and a real requirement adds variation.
  Extend the owned capability while preserving its existing callers.
- **Generalize:** a nameable shared operation is confined to one instance or
  hand-written at several sites. Extract that operation and move instance
  policy to its callers. Account for relevant sibling implementations in the
  proposed migration.
- **Separate:** the guarantees, lifecycle, or ownership boundaries differ in a
  way that makes a shared implementation incorrect. Cite the concrete
  difference; superficial resemblance does not require unification.
- **Correct the pattern:** an existing implementation violates the required
  guarantee. Propose a corrected shared shape and account for affected callers.
  Repetition does not make the defect a valid precedent.

Consumer count does not decide generality. A single implementation can already
express a reusable operation. Judge parameters by the operation's requirements,
not merely by how many current callers pass different values. Remove a
parameter when it represents a constant fixed by the guarantee; retain an
input when the operation legitimately accepts different values.

### Verdict and finding evidence

Record one generalization verdict alongside the implementation decision:

- **INSTANCE-BOUND:** the first instance's name, policy, or placement still
  owns a shared operation. Give the replacement name, owner, and real variation.
- **GENERALIZED:** the name and owner express the shared operation, with
  instance differences supplied as inputs, policy, or adapters.
- **OVER-GENERALIZED:** the proposal invents variation or combines incompatible
  guarantees. Remove the invented flexibility or keep the operations separate,
  and state the smaller behavior each owns.

Carry the following into a surviving finding:

- changed and existing definition/caller locations;
- the shared guarantee and necessary differences;
- words inherited from the first instance;
- three-instance check, distinguishing observed from hypothetical examples;
- verdict and decision: reuse, extend, generalize, separate, or correct;
- concrete before-and-after, affected callers, and behavior-preservation basis.

Run the main skill's refutation gate before reporting a finding. A completed
analysis may support a clean approval. A different implementation is a finding
only when evidence establishes an unnecessary competing path and a concrete
correctness or maintenance defect.
</what-to-do>

<supporting-info>
### Examples

- A new export manually walks a tree for one object class while an existing
  selector performs the same traversal. Compare traversal order and scope;
  reuse or extend the selector when its guarantee fits. Calling the new code
  an export does not make tree selection export-owned.
- An HTTP endpoint and a background import independently enforce the same
  domain validation. Share the domain rule; retain request decoding and import
  error presentation at their respective boundaries. Their code can differ
  while the validation guarantee is the same.
- Two retry loops look alike, but one retries an idempotent read and the other
  can repeat a payment. Establish the operation's guarantee before combining
  them; visual similarity alone does not make the policies interchangeable.
</supporting-info>

## Performance lens

This is where severity theater is easiest to commit. "That is quadratic" sounds like a finding at every size, including sizes where it is free. Refute harder here than anywhere else.

### The bar a performance finding must clear

State all three. A finding missing any one of them is destroyed.

1. **The operation.** Which call, on which collection.
2. **What grows.** Name the quantity and show that it grows: rows from a query, entities in a world, items a player holds, retries in a queue. A collection with a fixed small ceiling does not grow, whatever its shape.
3. **How often the path runs.** Once at startup, once per request, or every frame. The same operation is free in the first and fatal in the third.

If you cannot name a growing quantity, or the path runs once, the finding is destroyed. Report nothing.

### Direction one — the structure does not fit the operation

The `after` is a different data structure, not a faster loop. Ask what the code asks of the collection, then name the structure that answers it in one step.

| The code does this repeatedly | The structure it wanted |
|---|---|
| scans a list to find one item by a key | a map keyed by that key |
| checks whether an item is already present | a set |
| scans to find the smallest or nearest-due item | a heap, or a sorted structure |
| iterates one collection inside a loop over another | an index built once before the loop |
| sorts to answer a question about one element | a single pass |

A nested loop over the same collection is the loudest of these and the easiest to miss, because each loop reads as ordinary on its own line.

### Direction two — the work repeats and the answer does not change

A value computed inside a loop, from inputs the loop never touches, is computed once too many times. The `after` hoists it, or the structure carries it.

The same shape at a larger scale: a value derived on every read that changes only on write. Deriving on write and storing it moves the cost to the rarer event.

### Direction three — the path allocates every time it runs

A fresh collection, closure, or copy is free once and expensive on a path that repeats. Three that recur:

- **Rebuilding a collection to add one element.** Appending by copying the whole thing costs the whole thing every time, so adding n elements costs n squared. The `after` is a structure that appends in place, or one that does not need the intermediate copy.
- **A closure created per call** where one created once would serve every call.
- **A defensive copy of a value the caller already owns** and does not mutate.

Name what the allocation is per: per call, per element, per frame. An allocation with no repeating path is not a finding.

### Direction four — the path waits on another machine once per item

A loop that sends one database statement, HTTP request or subprocess per item pays a round trip per item. A remote round trip costs more than any in-memory work around it, so the item count times the round trip is the path's time. Two shapes recur:

- **One statement per row.** Inserting, updating or looking up rows one at a time in a loop. The `after` is one set-based statement per batch: a multi-row insert, `json_each`, `unnest` or `IN` over the whole batch, with `RETURNING` when the code needs to know which rows were new. The statement count per run becomes fixed, whatever the row count.
- **Independent waits taken one after another.** Fetching several pages, boards or files whose requests do not depend on each other, in sequence. The `after` runs them concurrently under a bound, then handles the results in their original order, so the run waits for the slowest request instead of the sum of all of them.

The growing quantity is the item count, and the path runs per request or per job. State the measured or estimated round trips per run before and after.

### Behavior-preservation

Usually easy, and say so explicitly: the operation returns the same answer by a different route. Two cases where it does not, and both must be stated rather than assumed:

- **Iteration order changes.** A map or set may not preserve insertion order. If anything downstream depends on order, the change is not behaviour-preserving.
- **Sharing replaces copying.** Removing a defensive copy is only safe when no one mutates the value. Prove it or keep the copy.

### Do not pendulum

A map for four elements is slower than the scan it replaced, and harder to read. A finding needs the growing quantity from the bar above; without it, the simple structure is the correct one and there is nothing to report.

Micro-optimisation is not this lens. Loop unrolling, operator swaps, and cached field reads change constants. This lens changes the shape of the cost.
