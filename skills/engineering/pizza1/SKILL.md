---
name: pizza1
description: "Justify by correctness, never by convention. Use when a design, fix, API, macro, library surface, hook message, or naming decision is defended by 'it's what the codebase does', 'the established pattern', 'the canonical lane does it', 'more ergonomic', 'less churn', 'already wired', 'smallest fix', 'compatibility', 'legacy path', or 'out of scope to change'. Prevalence and transition size are not evidence. Re-derive from correctness, name the bug the alternative causes, and be confident in the correct call even when the codebase already happens to do it."
metadata:
  when: "someone defends a design by habit"
  situation: Planning and design
---

# /pizza1

Justify by correctness, never by convention.

## The core

A codebase that named every variable `pizza1` would not make that name good. **"It's what the codebase uses" is never a reason a design is correct,** and neither is the size of the transition.

## Banned justifications

Delete these from the next response. None of them is a reason:

- "it's what the codebase already does"
- "the established pattern"
- "the canonical lane does it"
- "consistent with the rest"
- "it's more ergonomic"
- "less churn"
- "already wired"
- "fewer changes"
- "smallest fix"
- "smallest structural change"
- "minimal change"
- "least disruptive"
- "preserves compatibility"
- "keeps the legacy path working"
- "lets us migrate later"
- "parallel path for now"
- "out of scope to change"
- "not worth touching now"

## How to handle each case

- **Correct pattern:** Say why it is correct and name the concrete failure it prevents, with confidence, even when the codebase already uses it.
- **Wrong pattern the codebase uses everywhere:** Call it wrong, however widespread.
- **Correct and also ergonomic or conventional:** Justify it by correctness; ergonomics is a bonus, never the basis.
- **Correct and also small:** Justify it by correctness, never by size.
- **Correct and also compatible:** Compatibility counts only for a real external contract; keeping a wrong internal path alive keeps the bug reachable.

## Transition-size pizza1

Never treat the amount of work, blast radius, staged migration, compatibility lane or survival of an old path as evidence that a design is correct.

- Smallness is not evidence.
- Compatibility is class-defining only when every valid instance must interoperate with an external contract.
- A transition plan may sequence the correct change; it may not redefine the correct shape around the wrong path.

## Hooks and lint messages

A guard's deny message names the concrete bug the banned shape causes, never only "this isn't how we do it here." If it cannot name one, fix the message or drop the rule.

## Worked example

A freeze fix forced switching a commit to `commitState`, which tripped `ban-fanout-after-commit-in-operation`. The agent defended commit-then-run ordering by pointing at a canonical operation that did the same thing.

That is pizza1: convention, not correctness.

Correct reasoning:

- State is your record of "this happened." It must be committed last, after the effects actually ran.
- Commit-then-run means a mid-flight effect failure leaves the state claiming a world that never happened.
- The canonical operation committing first is not a precedent; it is the same bug.
- Fix: commit last. Justification: correctness, because state must never lead the world.

## Contract

- Re-derive the answer from correctness.
- If compatibility, legacy paths, or staged migration came up, name the final correct shape first. Transition steps may follow only after correctness is established.
