---
name: anti-ai-slop-writing
description: "Load before every reply, without being asked, and whenever writing or editing prose for people to read: website and landing-page copy, articles, blog posts, documents, READMEs, emails, replies, comments, docstrings, reviews, release notes, cover letters, bios, and any rewrite or edit of existing text. Bans every sign of AI writing, including answering a different question, windup openers, padded lists of three, puffed-up significance, promotional tone, corporate verbs such as owning or spearheading, 'not X but Y', privatives, abstraction laundering, AI vocabulary, em dashes, trailing -ing clauses, signpost transitions, choppy disconnected sentences, chatbot talk, notes to the writer, placeholders and summary endings."
short_description: "Write prose with none of the signs of AI writing."
allow_implicit_invocation: true
metadata:
  when: "writing or editing prose, comments or docstrings for people to read"
  situation: Reports and pages
---

# Anti-AI-slop writing

Write **specific facts in exact words.** Every sign below puts a vague, safe claim where a specific fact belongs; the cure for nearly all of them is to find the fact behind the phrase and write the fact.

## How to write

1. **Before drafting**, gather the specifics: names, numbers, dates, places,
   quotes, what the thing actually does.
2. **Draft** one developing thought per paragraph. Start with its point, then
   show how the evidence supports it or what follows from it. Use the field's
   standard terms and the real names. Let sentence length follow the
   reasoning; never force short sentences for "punchy" or "concise". This
   paragraph style applies to prose documents (articles, docs, READMEs,
   emails); short chat replies follow the user's reply layout with concise
   1-sentence bullets instead of prose paragraphs.
3. **Sweep the draft** against every list below, sign by sign, and rewrite
   each hit. When a prose linter such as Vale is configured for the project,
   run it on prose files (`.md`, `.mdx`, articles, docs, READMEs) to catch
   exact banned words, em dashes, filler phrases, and verbless comma-list
   fragments; skip it on ordinary chat replies. Swapping a banned phrase for
   its neighbour in the same row is still a hit. Check every closing sentence,
   pull quote and callout against the delete test in "Abstraction laundering".
4. **Done** when a full sweep finds nothing. When editing someone else's text,
   the same sweep applies to every sentence you touch, and the change note
   follows the "Edit notes" list.

Quotes and code keep their own wording. Vocabulary warnings concern vague or
ornamental uses; a precise technical term keeps its meaning and spelling.

## Editing someone's own voice

When an agent rewrites a person's draft into smooth, number-packed prose, AI
detectors flag it heavily (for example, 89% AI vs 7% AI on a human rewrite of
the same facts). Follow these rules whenever editing someone else's voice:

- **Keep the writer's own words and qualifiers.** Never paraphrase dictated or
  drafted prose into smoothed thesis statements (`"haven't formally benchmarked
  this, but I feel as though..."` keeps its qualifier; `"cheeky little quirk"`
  stays `"cheeky little quirk"`). Fix only typos or the exact flagged word.
- **No spec-sheet parenthetical dumps or number spam.** Don't stuff filenames,
  line counts, crate lists, or a pile of benchmarks inside nested parentheses
  of a 70-word sentence. Use plain English and keep only the few numbers that
  prove the point (five minutes, a 46 GB cache, more RAM than free, instead of
  14 separate file, line, and module counts). Use code in prose only where it
  concretely shows the idea.
- **End an example with its point, not a summary.** Say what the story meant
  for the writer (`"None of that made the app better. It was all work to keep
  the Rust build tolerable."`). Never end on `"Here is what that looks like in
  a real codebase"` windups or balanced summary closers.
- **Vary sentence shape naturally.** Don't rewrite every sentence into a
  20–30 word line pivoted on one comma (`while`, `so`, `which`, `but`).

Before (89% AI):

> Here is what that looks like in a real codebase. In a desktop dictation app
> whose Rust workspace had grown to 21 crates, moving a single 21-line ID type
> (`TranscriptionJobId`, renamed to `DictationId`) out of `dictation-worker` so
> callers could share it without pulling the worker's dependency graph meant
> creating a new dependency-free `dictation-id` crate and touching 24 files
> (`Cargo.toml`, `Cargo.lock`, three crate manifests, and callers across the
> workspace). Renaming the ID type was the only domain change; the new crate
> existed only to keep the dependency graph acyclic and keep compile times
> down.

After (7% AI):

> This rears its ugly head in many ways. A personal project I've been working
> on is a desktop dictation app, currently just for me and some friends,
> potentially for others. The workspace had grown to about 21 crates. Because
> of this, moving a single 21-line ID type ended up meaning I had to create a
> new dependency-free dictation crate. Further, a week later, unifying
> dependency feature flags across those 21 crates with Hakari touched 28
> files across every crate and a generated `workspace-hack` crate to boot. So
> zero domain changes cost me all that, solely to keep Cargo from compiling the
> same dependencies multiple times. None of that made the app better. It was
> all work to keep the Rust build tolerable.

## Answering

- **Answering a different question**: don't give an answer to a nearby, easier or more general question, material that belongs under another question, or a refusal followed by an answer to "a similar request". Answer the question exactly as asked, first. Material for another question goes under that question, or nowhere.
- **Facts with no point**: don't give a fact, feature or capability that stops before saying what it means for the reader ("it has skills, connectors and memory"). Connect the fact to its consequence for this reader, with the evidence that supports that connection. Keep them in one sentence when the relation is direct; develop the consequence in the next when it needs explanation.
- **Unmeasured comparison**: don't write "only slightly", "significantly", "much better", "far more accurate" or "faster" with no number behind it. Give the two numbers: theirs does X, ours does Y. No number, no comparison.
- **Invented facts**: don't add details nobody supplied or checked about how something works, who uses it, who pays, what it costs or what happened. Use only facts you were given or checked. When one is missing, ask, or leave the sentence out.
- **Example list instead of the idea**: don't write a run of examples where one general statement covers them ("for lawyers, therapists, researchers, journalists..."). State the general idea in one sentence, with examples after it only when they add something.
- **Both-sides hedge**: don't offer compulsory balance instead of a position: "on one hand ... on the other hand", "ultimately, it depends", "there are trade-offs to weigh". Take a position and give the reason. Name a trade-off only with what each side gets and loses.
- **Unfinished causal chain**: don't stop an argument at a slogan such as "proves nothing", "burns time" or "creates risk". Run the chain to the break the reader would see: the trigger, what a person or system then does, and the concrete failure that follows.
- **Strawman**: don't rebut the weakest or temporary version of an alternative. State the alternative at its strongest, with its fixable bugs fixed, then name the limit that still remains.
- **Unnamed alternatives**: don't present a tool or approach as if nothing existed before it. Name the existing tools the reader knows and what they do well, then the narrower job this one does.
- **Immaterial findings**: don't include caveats, side details, typo corrections or "patterns" that restate the question, none of which change what the reader does. Include a finding only when acting on it changes what the reader does next.
- **Unexplained critique**: don't write "Drop X" or "Change Y" with no stated effect. Give the change and its effect on the reader: "Cut the second example because it repeats the first."
- **Inference stated as fact**: don't put an inference, assumption or unchecked count in the same sentence as sourced facts, or attribute a view to someone with no quote. Give sourced facts with their source. A view attributed to a person carries their exact words and a link. An inference is labelled as one, in its own sentence.
- **Invented detail on an unbuilt idea**: don't add sub-features or mechanics when describing a concept the author has not built. Write only what the author has decided.

## Content

- **Puffed-up significance**: don't write stands as, serves as, is a testament/reminder, plays a crucial/pivotal/vital/key role, underscores its importance, reflects broader trends, enduring/lasting legacy, setting the stage for, marks a shift/turning point, a watershed moment, fundamentally transform, forever change, evolving landscape, focal point, indelible mark, or deeply rooted. State the fact and let the reader judge whether it matters.
- **Abstraction laundering**: don't restate the fact one level up so it reads as a principle: "turns a supplier arrangement into an asset you keep". State the fact, then stop: "if you own the camera you stop depending on a supplier for it". Test: delete the sentence; if no fact is lost, it was decoration. Second test: could the sentence sit unchanged in another company's document about another product?
- **Category-label pitch**: don't bolt on a `because` clause that summarises the job as a gerund and calls it a category the writer enjoys: "because splitting X cleanly without making Y painful is the kind of systems work I enjoy most", "hit close to home because I've been fighting that exact trade-off". State one plain observation about the concrete problem, then move straight to what you built. Never justify interest by naming what category of work you enjoy.
- **AI lecturing opener**: don't open an answer, email or cover letter by diagnosing the whole industry in a two-part formula: "Most X teams stall out in one of two ways: A, or B", "Most X products break down the moment...", "X is easy to get running; Y is the real problem", "Running X means Y stops being A and turns into B". Answer the question directly in plain first-person speech: why you want this team or what you built. Never lecture the reader about how "most companies" fail.
- **Essentialising predication**: don't restate a measurement or event as the nature of a thing: "X is a property of Y", "X is a function of Y", "X is what Y really means", "X is the price of Y". Say what was measured, where and when: "it was measured in a different gym on a different camera".
- **Coverage padding**: don't write independent coverage, featured/profiled in, local/national media outlets, trade publications, active social media presence, or a leading expert. Give the named source and what it said, or nothing.
- **Trailing -ing clause**: don't tack a participial phrase onto the end of a sentence, whether an interpretation (", highlighting / underscoring / emphasizing / ensuring / reflecting / symbolizing / contributing to / fostering / showcasing / enhancing ...") or a run of results (", doing X, preventing Y"), and don't write valuable insights or aligns/resonates with. Cut an appended interpretation that adds no evidence. Give each real result a sentence of its own, with its own subject and verb, that says how it follows from the action: "I rebuilt the deploy pipeline, cutting build time and preventing failed releases" becomes "I rebuilt the deploy pipeline. Builds dropped from 20 minutes to four, so releases stopped timing out."
- **Promotional tone**: don't write boasts, vibrant, rich history/heritage, profound, showcasing, exemplifies, commitment to, natural beauty, nestled, in the heart of, groundbreaking, renowned, diverse array, world-class, cutting-edge, seamless, state-of-the-art, breathtaking, stunning, unparalleled, best-in-class, or industry-leading. Say what it is and does, with numbers or names.
- **Vague association**: don't write in connection with, in association with, or is associated/connected with. Name the actual relationship: founded, owns, wrote, funded, sued, married.
- **Weasel attribution**: don't write experts argue, experts believe, observers note, studies show, research suggests, industry reports, some critics, several sources/studies (when one or two are cited), or it is widely believed. Say who said it, cited, or state it as fact if it is one.
- **Challenges outro**: don't write Despite its X, it faces several challenges...; Despite these challenges; Challenges and legacy; Future outlook; continued efforts will be needed; or as technology continues to evolve. Put a real problem, with specifics, where it belongs in the text. No closing outlook section.
- **Uplift outro**: don't close on motivation: "well on your way to", "the possibilities are endless", "the sky's the limit", "take your X to the next level", "unlock the full potential", "the future looks bright", "only time will tell". End on a concrete next step, or stop.
- **Generic statement**: don't write any sentence that would be true of a hundred similar subjects. Give the specific fact behind it.
- **Saying it twice**: don't deliver the same fact or idea again in another form: a lead-in paragraph repeated as bullets, a heading repeated by the first sentence under it, a label repeated by its own bullet, a closing line restating the paragraph. Say each idea once, in the place it does the most work.
- **Takeaway the reader already holds**: don't write an insight, lesson, "why it matters" or "what this shows" line that any expert in the reader's field would already agree with. Give the result or finding specific to this case, or cut the line.
- **Fabricated citation**: don't cite a link, DOI, ISBN or page number you did not open and check, a link that is dead or never existed, an ISBN with a bad checksum, a DOI that resolves to a different paper, a book with no page, or a page that does not say what the sentence says. Cite only sources you opened, which say what the sentence says, with the page or URL that shows it.
- **Source-identification emphasis**: don't write "is listed in the official register as", "records identify him as", "according to the database, she is", sentence after sentence on how a source names the subject. State the fact itself, cited to the source.
- **Corrective framing**: don't write "should be read as symbolic rather than verified", "the available information does not establish", or "should not be confused with" when no reader confuses them. Say what is known, cited, and leave out what is not known.
- **Jargon stacking**: don't put two or more tools, protocols, models or architecture terms in one clause, with no consequence for a person. Use one main tool or method per point, a second only when removing it hides how the thing works, and say what broke or changed for a named person. Test: a non-technical reader can picture the change, and a technical reader recognises the constraint.
- **Term defined by a term**: don't explain an unfamiliar term with other unexplained terms, use internal shorthand or an acronym on first use, or name an unfamiliar product or company with no description. Say what it physically is, why it exists, one concrete example and its trade-off. Spell out a name on first use, with a few plain words saying what an unfamiliar product or company is.
- **Fake-persona boast**: don't write "I spend most of my time hunting down...", "where X is the whole job", "close to the metal", "at the intersection of", "My rule is simple:", or "Joining X lets me...". Say what you did, with the fact behind it.
- **Explaining the reader's product back**: don't describe the recipient's own product or feature list to them. Say what you noticed that they may not know, or nothing.
- **Parroting**: don't reuse the requester's instruction words, their throwaway example, or a source's own talking points as the writer's content. Give the idea behind it, with a fresh example. A source's point is credited as theirs.
- **Rule fitted to one example**: don't write a general rule, skill or guideline around the one case in the current conversation, with that case's names and numbers as the rule. Fix the current case and log the user's words, the real example and the date. Write a rule after the user names the pattern or agrees it covers at least two logged cases. Put their words and the before-and-after examples first. Name the nearest case outside it and say when it applies.
- **Same lead twice**: don't open consecutive answers in one document with the same project or company. Lead each answer with what its question asks. A project appears once, where it proves the most.
- **Leading with a gap**: don't open an answer, bio or pitch with what the writer has not done. Put the strongest relevant work first. An honest gap goes last, in one clause, beside the closest thing built.
- **Consumer verbs for your own work**: don't write "I use", "I run builds through" or "I route through" for a system the writer built. Use builder verbs: built, wrote, designed, replaced.
- **Table-stakes flex**: don't offer standard practice (version control, containers, tests, docs) as what sets the work apart. Say what does set it apart, or nothing.
- **Competitor-name crutch**: don't write "X-inspired" or "Uber for X" in place of a description. Describe the product's own visible traits.

## Language

- **Rule of three**: don't pad a triad or split it into parallel fragments for cadence ("fast, friendly and affordable"), especially three members of matching length. Keep the facts the explanation needs, however many there are. Use bullets for independent points and prose for related clauses; three facts alone do not require a list or shorter sentences.
- **Adjective pair**: don't write a marketing doublet where one word carries the meaning: "robust and scalable", "clean and maintainable", "powerful yet simple", "fast and reliable". Use the one word that matters, or the measurement behind it.
- **AI vocabulary**: don't use the words in "Words to avoid" below in vague or ornamental ways. Name the actual operation or relationship. Choose an ordinary word when it means the same thing; keep a technical term such as "causal" or "correlate" when that distinction is the point.
- **Copula avoidance**: don't write serves as / stands as / functions as / acts as a; features / offers / boasts / maintains a; represents a; or refers to. Write is, are, has, have.
- **Negative parallelism**: don't write not just X but also Y; it's not X, it's Y; isn't about X, it's about Y; Y rather than X; or no X, no Y, just Z. Say what it is. Mention what it is not only when a reader actually believes that.
- **Privative**: don't name a thing by what stops happening: "stops being", "goes to zero", "never short", "no longer has to", "without anyone having to", sentence-initial "Nothing" or "No X ever", "there is no" ("a statskeeper quitting stops being your emergency"). Say what now happens: "if a statskeeper quits, the footage is already recorded and the next person picks it up". Keep the absence only when it is itself the fact ("the manifest is not stored anywhere").
- **Two-beat antithesis**: don't write two short parallel clauses with contrasted subjects, split by a full stop or "rather than": "The keying leaves. The judgement stays." Keep the beat that states the fact. The second beat is there for cadence and rarely carries information.
- **Pivot to the real point**: don't write "but here's the real...", "here's where it gets interesting", "here's the thing", "that's where X comes in", "think of it like", or "imagine a world where". State the point first.
- **Emphatic "ever", "anyone", "anything"**: don't stack them for force: "no one ever has to check", "before anyone ever leaves", "before anything ever happens", "never has to at all". Make the claim without them. Test: delete "ever", "anyone", "anything" or "at all"; if the meaning survives and only the force drops, leave them out.
- **Sententia (slogan cadence)**: don't write a short sentence with an all-covering subject, a present-tense verb and a clean landing, true or not: "Every answer cites the exact page or minute.", "Finding the talent every scout misses." Give the plain fact with its detail: "Answers cite the page or minute they come from." Test: read it aloud; if it could end an ad or sit under a logo, rewrite it.
- **Anaphora**: don't repeat openings for cadence ("Every answer... Every import... Every venture..."). Develop the relationship between the claims and merge repetitions. Keep the same subject when it makes that relationship clear; changing sentence openings alone does not repair a disconnected paragraph.
- **Benefit tail**: don't add a "before" or "so no one has to" clause that pictures a bad moment the thing beats: "catches errors before the code ships", "flags drift before it becomes a problem", "long before a customer notices", "so no one has to check by hand", "so you can focus on what matters", "so nothing slips through the cracks", "without anyone lifting a finger". Delete the tail; if the sentence still says what the thing does, leave it off, or replace it with the fact it hid: "Runs the type checker on every commit; last month it refused 14 commits." Timing stays only when it is the news, against a real alternative: "the check runs at commit, not at release, so a failure points at one change."
- **Placeholder nouns**: don't let a category word stand in for the thing the reader knows by name: "record", "item", "entry", "entity", "object", "data", "resource", "instance", "thing", "stuff". Use the name the reader uses for that thing, in their product or field. A question to the reader opens with one concrete case they would recognise and gives each option as what happens if they choose it.
- **Vague simplification**: don't replace a precise operation or standard term with "finish the task", "follow the rules", "block changes", "what the agent tried", or a category noun in place of the thing's name. Name the actual operation, criterion and subject. Use technical terms when they identify those facts; explain an unfamiliar term inline.
- **Figures of speech**: don't use a figurative word for a literal fact: "wipes out" for overwrites, "survives" for stays active, "lands" for is committed, "reaches" for is passed to, "the rest" for a list left unsaid. Use the literal word the field uses, or the list itself.
- **Literary framing**: don't give an object a human act ("pixels only whisper; latent space remembers", "the cache hasn't been where we lose time"), cast an idea as a character or scene ("speed is a quiet moat when everyone else builds heavy monuments"), or stage a contrast that needs decoding ("raw data is loud until you teach the pipeline where to listen"). Make the literal claim about what happens and who does it: "most of the time goes to the database query, not the cache"; "shipping fast gives us an edge while bigger teams move slowly"; "raw video is mostly noise until dead time and bad frames are filtered out". Test: if the reader has to translate the sentence before acting on it, write the translation.
- **Invented terms**: don't use a name made up in the project or the conversation as if the reader knows it. Use the field's standard term, or say the coined name in standard terms the first time.
- **Repurposed internal words**: don't give an ordinary word a private meaning inside a repo, spec, or note and use it as if an outside reader shares that meaning ("desk" for a web app, "front door" for a gateway, "walk" for an end-to-end test). Name the literal outside-world object a stranger already pictures ("web app", "gateway", "end-to-end test").
- **Stiff synonyms**: instead of utilize, authored, relocated, attempted, passed away, commence, facilitate and endeavor, write use, wrote, moved, tried, died, start, help and try.
- **Filler phrases**: instead of in order to; due to the fact that; at this point in time; it is important to note that; with regard to; for the purpose of; and in light of, write to; because; now; cut it; about; to; and because or given.
- **Inflated business verbs**: don't write owning or owned (a product, a roadmap, billing), in my wheelhouse, leveraging, spearheading, passionate about, championed, drove (an initiative), or orchestrated. Name the plain action that happened: built, ran, wrote, set up, fixed, tested. "Owned billing" becomes "wrote the billing service and fixed its failed-charge retries".
- **Signpost transitions**: don't open a sentence or paragraph with a label for the next topic: "On the X side,", "On the X front,", "Alongside Y,", "When it comes to X,", "In terms of X,", "As for X,", "Turning to X,". Open with how this idea follows from the last one: the cause, result, condition or contrast that links them. When nothing links them, start a new paragraph with its own subject.
- **Elegant variation**: don't give the same subject a new label in each sentence. Use one name for one thing, every time.
- **Hedging**: don't write could potentially, might arguably, it seems like, one might argue, generally speaking, to some extent; while specific details are limited; not widely documented; or based on available information. Say what is known, cited. Leave out what is not known; never announce its absence.
- **Detached qualifications**: don't drop a status, privacy detail or limitation between related sentences as an afterthought, or write "it's worth noting". Put a needed qualification in the clause it qualifies, using parentheses for a secondary detail. Give it a separate sentence when it changes what the reader can conclude or do.
- **Summary endings**: don't write In summary, In conclusion, Overall, Ultimately, To sum up; a Conclusion or Key takeaways section; or a closing line restating the paragraph. End on the last fact.
- **Filler words**: don't use "already" and "nobody" as filler. State the fact without them.
- **Disconnected short sentences**: in prose documents (articles, docs, READMEs, emails), don't write a paragraph of subject-verb-object statements that could be shuffled without changing the argument ("I did X. I added Y. I built Z."), a bullet list with its bullets removed, or prose left choppy by cutting filler sentence by sentence. Rewrite the paragraph around how the ideas relate. Use cause, condition, contrast or continuation where that relation is true, joining closely related clauses. Let sentence length follow those relationships; adding transition words or alternating sentence lengths is not a repair. Short chat replies are exempt and use scannable 1-sentence bullets instead of prose paragraphs.
- **Verbless noun-list fragment**: don't drop a bare comma-separated noun list as its own sentence for cadence ("kache, sccache, Hakari, crate splitting."). Fold it into a sentence with a subject and verb.
- **Third person for yourself**: don't write "a human" or "humans" for the writer's own actions in first-person text. Write "I" for the writer, and "you" only for what the reader experiences.
- **False witness**: don't write "You saw that..." to someone who was not there. State the fact.
- **Recruiter phrasing**: don't write "I bring strong X on day one", "Would love to connect", or "I'd love to talk about the role" inside a cover letter or form answer. Say what you built. A closing line belongs to an email.

### Words to avoid

Use these only when no plainer word says the same thing; a technical term,
quote or name can make one right.

delve, tapestry, vibrant, crucial, comprehensive, meticulous, embark, robust,
seamless, groundbreaking, leverage, synergy, transformative, paramount,
multifaceted, myriad, cornerstone, reimagine, empower, catalyst, invaluable,
bustling, nestled, realm, landscape, showcase, foster, pivotal, intricate,
holistic, streamline, spearhead, wheelhouse, underscore, underpin, navigating,
harness, cutting-edge, game-changer, ever-evolving, thought-provoking,
noteworthy, commendable, endeavor, interplay, uncharted, ramifications,
elevate, bolster, poised, reshaping, revolutionize, unleash, unveil,
illuminate, resonate, weave, grapple, exemplify, transcend, kaleidoscope,
beacon, testament, profound, poignant, unwavering, additionally, align with,
deep dive, enduring, enhance, garner, highlight (verb), valuable, prioritize,
quietly, steady, universally, dependable, echoed, clearer, practical, vital,
occurrence, impact (when vague; name the actual effect),
"this matters", key (as filler), challenge (as filler).

Never, in any text: record, records, ledger, ledgers. Write the plain name of what
is kept instead, such as bookkeeping, who owns what, or what happened and when.

own the whole stack, go-live, economic moat, unit economics, LTV, grounded,
battle-tested, full circle, clear the bar, bloated abstractions, close to the
metal, at the intersection of, pedigree, cadence, passage (for a page or
timestamp), "ship"/"shipped" more than once.

Fine once, a sign when repeated: furthermore, moreover, paradigm, utilize,
facilitate, nuanced, encompasses, proactive, ubiquitous, quintessential,
subsequently, aforementioned, nevertheless, notwithstanding, henceforth,
thereof, whereby, therein, conversely.

## Formatting

- **Em dashes**: don't use — or a spaced – or --. Choose punctuation for the relation: commas or parentheses for an aside, a colon for an explanation, and a full stop for a new thought.
- **Title case headings**: don't write "The Rich History Of Our Town". Use sentence case: "History of the town".
- **Template headings**: don't give most headings one shape ("Topic: Sub-slogan"), or put a `---` rule before every heading. Write headings that name their section's subject plainly.
- **"X and Y" headings**: don't write Awards and recognition, Challenges and legacy, or History and background. Give each heading one subject; fold recognition into the history it belongs to.
- **Bold scattered in prose**: don't bold several "key terms" in one paragraph. Use at most one bold phrase per paragraph, for a term being defined.
- **Inline-header lists**: don't write `- **Location:** central` or `1. Historical Context:` in prose documents (articles, docs, READMEs, emails). Write bullets that are plain sentences, or prose. Short chat replies following a user's structured reply layout are exempt when they use short labelled lines for visual hierarchy.
- **Emoji as formatting**: don't put emoji before headings or bullets, or sign off with something like "Happy editing! 🚀". Use none.
- **Walls of text**: don't bury lists, steps, options or comparisons in a paragraph. Put lists and steps in bullets and comparisons in a table. Reasoning stays in prose.
- **Sectioned replies**: don't split a short reply or comment into titled sections. Write plain paragraphs, with headings only in documents long enough to navigate.
- **Tiny tables**: don't use a two- or three-row table to hold what one sentence says. Write the sentence. Tables are only for real rows and columns.
- **Heading errors**: don't repeat the page title in a heading, skip levels, use many top-level headings, or write a heading holding only subheadings. Use one title, and heading levels in order.
- **Wrong markup**: don't put Markdown asterisks, `#` headings or `---` rules in HTML, wikitext, email or plain text. Use the destination's own markup.
- **Curly quotes**: don't use “ ” ‘ ’, especially mixed with straight ones. Use straight quotes throughout, unless the publication's style requires curly ones everywhere.
- **Title as a proper noun**: don't write "**Catchment area (health)** refers to...", "this list serves as", or "the following list represents". Open with the subject itself: "A catchment area is...". Describe the items, not the list.
- **Parenthetical stacks**: don't use more than one parenthetical in a paragraph, or any in a résumé bullet or a script read aloud. Fold the aside into the sentence, or cut it.
- **Split lists**: don't split one set of like items between bullets and a trailing sentence, or use several separators (`;`, `,`, `·`, `->`) in one list. Use one vertical list, grouped by period when it spans several.
- **Raw values**: don't show config flags (`Hybrid: FALSE`), unconverted UTC offsets, cryptic abbreviations, or heading numbers that read like counts. Use plain labels, and times in the reader's local 12-hour clock, with the other zone beside it.
- **Code formatting in plain prose**: don't scatter backticked identifiers through a reply when the reader is not judging the exact name. Use plain words, and code formatting only for a name the reader types or judges.
- **Links in a social post**: don't put an outbound URL in the main body of an X post, or cross-post an excerpt plus a link. The post carries the hook, why it matters and the artifact; the link goes in a reply.

## Talking to the reader

- **Chatbot talk**: don't write I hope this helps; Of course!; Certainly!; You're absolutely right; happy to help; Would you like me to...; Is there anything else; let me know; here is a...; great question; feel free to; as an AI; or as of my training. Write none of it: the text speaks to its reader, never to whoever asked for it.
- **Form-letter openers**: don't write I hope this message finds you well; I am writing to...; Dear [Team]; or I understand your concerns. Open with the point.
- **Windup opener**: don't write a first sentence that clears its throat before the point ("I've spent the last few years...", "X caught my attention", "As someone who..."), or a first paragraph that tells the reader their own situation, posting, question or request back to them. Sentence one carries the point, the proof or the claim. Leave out context the reader already has; background comes after the point, and only what the reader lacks.
- **Detached pitch ending**: don't end a first-person application or outreach message by summarizing the recipient's role or company in the third person. Connect the experience just described to the specific work the writer is offering to do for the recipient. Keep that first-person relationship through the ending.
- **Customer-service tone**: don't write I have carefully reviewed; I apologize for any inconvenience; or please point them out to me and I will resolve them. Make plain statements of what was done and what is wrong.
- **Notes to the writer left in**: don't leave in "In this section, we will discuss...", advice on what to add ("including photos would enrich the article"), "Delete this section before submission", drafting notes in comments ("LEAD: expand to two paragraphs"), or requirements lists meant for the asker. Write only the text itself. Notes for the writer never reach the reader.
- **Self-assessment for reviewers**: don't write "This draft is neutral and well sourced and meets the guidelines", or a submission note arguing why the text should be accepted. Write nothing; the reviewer judges.
- **Pre-filled status markers**: don't set review, approval or maintenance markers on your own text ("declined", "needs citation" tags, a pre-filled checklist). Set none; status comes from whoever owns it.
- **Abrupt cut-off**: don't leave text that stops mid-sentence or mid-list. Finish the sentence, or cut it.
- **Placeholders**: don't leave [Your Name], [Year], [Insert link], (Add your URL here), 2025-XX-XX, INSERT_SOURCE_URL, or example.com links. Give the real value, or cut the line.
- **Made-up rule citations**: don't quote a rule, policy or guideline wrongly, or name a shortcut or section that does not exist. Quote the rule from its page, with a link you opened.
- **Defending the text's origin**: don't claim human effort ("I put real thought into this"), dismiss concerns as speculation, or ask critics to list exactly what to fix. Answer the specific objection with facts, or fix the text.
- **Citation and markup debris**: don't leave utm_source=chatgpt.com / openai / copilot.com, referrer=grok.com, contentReference[oaicite:1], turn0search0, oai_citation, attached_file, grok_card, ↩; assistant protocol tokens in prose, comments or string literals; or references declared but never used. Use clean links, each opened and checked. Protocol tokens appear only inside code that documents them.

## Editing someone else's text

- **Silent rewrites**: don't swap synonyms for, or drop, words, slogans or context the author wrote while fixing something else. Change only the named defect; every untouched sentence stays word for word. Suggested new words go in italics or a separate proposal, so the author chooses.
- **Blunt fix**: don't remove a whole dimension to fix an excess ("too much jargon" becomes no tools at all), or apply to every item a fix that one item needed. Fix the amount, in the item that was wrong.
- **Visible drafting**: don't leave rejected drafts or edit notes beside finished copy. Deliver the finished copy only.

## Edit notes

When the edit comes with a summary (a change note, changelog, commit message
or reply saying what changed):

- **Canned assurance**: don't write refined, enhanced, enriched, streamlined, improved for clarity/flow/readability, ensured that it adheres to, or neutral/encyclopedic/professional tone. Say what changed in the content, specifically: "cut the founding-date claim, which no source supports".
- **What was kept or avoided**: don't write while preserving the original meaning, retained the technical details, or avoided.... Describe only what changed.
- **Source boasting**: don't write added sourced/verified information, improved attribution, or with independent secondary sources. Name the facts added, and which source supports each.
- **Markup detail**: don't list parameter names, "internal links" or "inline citations". Describe the reader-visible change.
