---
"checkpickerupper-skills": minor
---

**`anti-ai-slop-writing`** now checks answers, paragraphs and closing sentences, and bans windup openers, corporate verbs, privatives and abstraction laundering.

The skill is now the one place an agent looks for every sign of AI writing, in prose, comments and docstrings. Drafting starts from one developing thought per paragraph, and the sweep checks every closing sentence and callout with a delete test: if removing the sentence loses no fact, it was decoration.

- A new Answering table refuses answers to a nearby easier question, facts that stop before saying what they mean for the reader, comparisons with no numbers, invented facts, example lists where one statement covers them, and both-sides hedging.
- A first sentence that clears its throat ("I've spent the last few years...") or tells readers their own situation back to them is refused; sentence one carries the point.
- Inflated business verbs (owning, leveraging, spearheading, "in my wheelhouse") become the plain action that happened.
- Privatives ("stops being your emergency"), abstraction laundering, essentialising predication ("X is a property of Y"), two-beat antitheses, adjective pairs, pivot phrases and uplift outros are hits, and so is literary framing: objects given human acts ("pixels only whisper"), ideas cast as characters ("a quiet moat") and contrasts the reader has to decode.
- Any trailing participial phrase (", doing X, preventing Y") is a hit; each real result gets its own sentence.
- Topic labels that open a sentence ("On the X side,") are replaced by the relation that links the idea to the one before, and a paragraph of shuffleable short statements is rewritten around how its ideas relate.
- The rule of three now bans padded triads only; a list keeps as many facts as the explanation needs.
- Notes to the writer, self-assessments for reviewers, pre-filled status markers, text cut off mid-sentence, made-up rule citations and assistant protocol tokens are refused.
