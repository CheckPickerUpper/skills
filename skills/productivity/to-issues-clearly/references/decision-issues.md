# Decision issues

Read this once step 2 has classified an issue as a decision: a product, policy, workflow or boundary choice is still unresolved.

## Decision titles

Use this shape only when the choice is genuinely unresolved:

    Decide where customers book online
    Choose how a business reaches its booking page
    Define what a guest can see before signing in

Name the decision in terms of the person, business, or product surface it affects. Replace architecture words such as `boundary`, `projection`, `surface`, and `route map` with the concrete choice they describe. Do not force a system consequence into a decision title, and do not silently choose an option while rewriting the issue.

Read a decision title cold and answer: **what choice is unresolved, and who does it affect?** If the answer is not clear, make the actor or product object concrete.

## Decision and product-choice issues

Use this shape when the source asks where, whether, or how a product behavior should be owned or exposed:

~~~markdown
## Question

When [person or organization] wants to [goal], where or how should [the product behavior] work?

Choose one:

- [Concrete option in domain language]
- [Concrete option in domain language]
- [A combined option, only if it is genuinely distinct]

## Why we need this decision

[Name what cannot be built, tested, communicated, or launched until the choice is made. State the known constraints and downstream work without prescribing an implementation.]

## Questions to answer

- [Entry point, ownership, or address question, when relevant]
- [Anonymous, signed-in, or privacy boundary question, when relevant]
- [Source of truth, lifecycle, or duplicate-copy question, when relevant]
- [Missing, empty, unavailable, or error-state question, when relevant]

## Done when

- [ ] chosen: One option or policy is chosen and written in product language.
- [ ] scope: The affected people, surfaces, and boundaries are specified.
- [ ] states: The relevant guest/authenticated, failure, empty, and privacy states are clear.
- [ ] lifecycle: The resulting data or workflow joins the existing lifecycle without a parallel record.
- [ ] buildable: The downstream issue can be built without guessing about this decision.
~~~

Use only the questions and criteria relevant to the decision. The checklist is a prompt for missing boundaries, not boilerplate to paste into every issue. If the source does not establish a fact, turn it into a question or constraint; do not invent the answer.

## Wording a question

A question the user must answer names the actual thing they would see, never a
placeholder noun: "record", "item", "entry", "entity", "kind", "type", "object",
"field", "data", "resource", "thing". It opens with one line on what the thing is
for, in what the user sees, then one concrete case. It offers two or three options,
each one correct and each with its trade-off in one plain clause: what the user would
notice or lose. A number in a trade-off was measured; an unmeasured one is left out,
never estimated. Names they would have to look up (a decision document number, a
library, a code construct) stay out, or come after the words that name the thing.

Make the options concrete and mutually distinguishable. Keep the choice open in the issue: `Choose one` records the decision to be made. One option may be marked recommended, with its reason in the same clause; the user still decides.

Before offering a choice, remove every option that is not a real one:

- **An option the issue's own reasoning calls wrong is deleted, not offered.** "Cheap to build and wrong in the case that matters" beside "correct" is not a choice between two answers; it is the answer, so the issue is not a decision. Asking someone to pick between the right design and a known-wrong one wastes their turn.
- **Options that are settings of one behaviour become a setting the user changes on screen.** "The bot may only reword" against "the bot may also add and delete" is a control in the product, not a choice made once for everyone. The decision is that the control exists and what it starts at.
- **A choice about what a screen shows starts from the components the project already has.** Name the component that already draws the behaviour (a tracked-change view that strikes out removed words, a diff, an undo bar) and offer only options it can draw. An abstract description of a behaviour the user can already see in a component makes them explain their own product back.

Do not prepend the generic `Outcome` and `Done when` sections to a decision issue. `Why we need this decision` explains the consequence of waiting, and its own `Done when` defines the decision's completion.

## Recording a decision

When the choice is made, edit the decision issue itself:
- Add a `## Decision` section at the top of the body: the chosen option and its terms, who decided, and the date.
- Link the build issue.
- Close the issue as completed.

Never record the decision only in a comment. The body and the open or closed state are the record that every reader checks, and an open decision issue reads as undecided.
