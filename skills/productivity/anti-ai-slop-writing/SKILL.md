---
name: anti-ai-slop-writing
description: "Use whenever writing or editing prose for people to read: website and landing-page copy, articles, blog posts, documents, READMEs, emails, cover letters, announcements, release notes, product descriptions, bios, and any rewrite or edit of existing text. Bans every sign of AI writing, including windup openers, the rule of three, puffed-up significance, promotional tone, corporate verbs such as owning or spearheading, 'not X but Y', AI vocabulary, em dashes, trailing -ing clauses, signpost transitions, choppy disconnected sentences, chatbot talk, placeholders and summary endings."
short_description: "Write prose with none of the signs of AI writing."
allow_implicit_invocation: true
metadata:
  when: "writing or editing prose for people to read"
  situation: Reports and pages
---

# Anti-AI-slop writing

Write the way a careful human expert writes for a reader they respect:
**specific facts in exact words.** Chat
models drift toward the statistically safe sentence, so a vague, positive claim
replaces the specific fact. Every sign below is a symptom of that drift. The
cure for nearly all of them is the same: find the fact behind the phrase and
write the fact.

## How to write

1. **Before drafting**, gather the specifics: names, numbers, dates, places,
   quotes, what the thing actually does. Prose with no specifics to carry turns
   into slop however it is phrased.
2. **Draft** in exact words: the field's standard terms and the real names, using the "Write instead" column below.
3. **Sweep the draft** against every table below, sign by sign. Rewrite each
   hit. A rewrite that swaps one banned phrase for its neighbour in the same
   row is still a hit.
4. **Done** when a full sweep finds nothing. When editing someone else's text,
   the same sweep applies to every sentence you touch, and the change note
   follows the "Edit notes" table.

Quotes and code keep their own wording.

## Content

| Sign | Banned forms | Write instead |
| --- | --- | --- |
| Puffed-up significance | stands as, serves as, is a testament/reminder, plays a crucial/pivotal/vital/key role, underscores its importance, reflects broader trends, enduring/lasting legacy, setting the stage for, marks a shift/turning point, evolving landscape, focal point, indelible mark, deeply rooted | The fact. Let the reader judge whether it matters. |
| Coverage padding | independent coverage, featured/profiled in, local/national media outlets, trade publications, active social media presence, a leading expert | The named source and what it said, or nothing. |
| Trailing -ing clause | a participial phrase tacked onto the end of a sentence: an interpretation (", highlighting / underscoring / emphasizing / ensuring / reflecting / symbolizing / contributing to / fostering / showcasing / enhancing ...") or a run of results (", doing X, preventing Y"); valuable insights; aligns/resonates with | End the sentence at the fact. Give each real result a sentence of its own, with its own subject and verb, that says how it follows from the action: "I rebuilt the deploy pipeline, cutting build time and preventing failed releases" becomes "I rebuilt the deploy pipeline. Builds dropped from 20 minutes to four, so releases stopped timing out." |
| Promotional tone | boasts, vibrant, rich history/heritage, profound, showcasing, exemplifies, commitment to, natural beauty, nestled, in the heart of, groundbreaking, renowned, diverse array, world-class, cutting-edge, seamless, state-of-the-art | What it is and does, with numbers or names. |
| Vague association | in connection with, in association with, is associated/connected with | The actual relationship: founded, owns, wrote, funded, sued, married. |
| Weasel attribution | experts argue, observers note, industry reports, some critics, several sources/studies (when one or two are cited), it is widely believed | Who said it, cited. Or state it as fact if it is one. |
| Challenges outro | Despite its X, it faces several challenges...; Despite these challenges; Challenges and legacy; Future outlook | A real problem, with specifics, where it belongs in the text. No closing outlook section. |
| Generic statement | any sentence that would be true of a hundred similar subjects | The specific fact behind it. |
| Fabricated citation | a link, DOI, ISBN or page number you did not open and check | Only sources you opened, which say what the sentence says. |

## Language

| Sign | Banned forms | Write instead |
| --- | --- | --- |
| **Rule of three** | any three-item series in running prose: three adjectives ("fast, friendly and affordable"), three phrases, three short sentences in a row ("Built in 1902. Burned in 1910. Rebuilt in 1912."), three parallel clauses | As many items as the facts have; two strong items beat three padded ones. When there really are three or more concrete items, use a bulleted list. |
| AI vocabulary | additionally, align with, bolster, crucial, deep dive, delve, enduring, enhance, foster, garner, highlight (verb), interplay, intricate/intricacies, landscape (abstract), meticulous, pivotal, robust, showcase, tapestry, testament, underscore, valuable, vibrant, leverage, multifaceted, prioritize, quietly, steady, universally, dependable, echoed, clearer, practical, "this matters", key (as filler), challenge (as filler), causal, empirical, correlate | The plain word: has, is, shows, uses, also, important, careful, strong. |
| Copula avoidance | serves as / stands as / functions as / acts as a; features / offers / boasts / maintains a; represents a; refers to | is, are, has, have. |
| Negative parallelism | not just X but also Y; it's not X, it's Y; isn't about X, it's about Y; Y rather than X; no X, no Y, just Z | Say what it is. Mention what it is not only when a reader actually believes that. |
| Emphatic "ever", "anyone", "anything" | stacked for force: "no one ever has to check", "before anyone ever leaves", "before anything ever happens", "never has to at all" | The claim without them. Test: delete "ever", "anyone", "anything" or "at all"; if the meaning survives and only the force drops, leave them out. |
| Sententia (slogan cadence) | a short sentence with an all-covering subject, a present-tense verb and a clean landing, true or not: "Every answer cites the exact page or minute.", "Finding the talent every scout misses.", "People who don't get seen don't get recruited." | The plain fact with its detail: "Answers cite the page or minute they come from." Test: read it aloud; if it could end an ad or sit under a logo, rewrite it. |
| Anaphora | clause after clause, or bullet after bullet, opening with the same word ("Every answer... Every import... Every venture...") | Vary the openings by saying what each one is about; merge the ones that repeat a claim. |
| Benefit tail | a "before" or "so no one has to" clause that pictures a bad moment the thing beats: "catches errors before the code ships", "flags drift before it becomes a problem", "before anyone ever opens a ticket", "long before a customer notices", "the moment something breaks, you know", "before it costs you", "so no one has to check by hand", "so you can focus on what matters", "so nothing slips through the cracks", "so your team can ship with confidence", "without anyone lifting a finger", "without ever leaving your editor" | Delete the tail; if the sentence still says what the thing does, leave it off, or replace it with the fact it hid: "Runs the type checker on every commit; last month it refused 14 commits." Timing stays only when it is the news, against a real alternative: "the check runs at commit, not at release, so a failure points at one change." |
| Placeholder nouns | a category word standing in for the thing the reader knows by name: "record", "item", "entry", "entity", "kind", "type", "object", "field", "data", "resource", "instance", "thing", "stuff" | The name the reader uses for that thing, in their product or field. A question to the reader opens with one concrete case they would recognise and gives each option as what happens if they choose it. |
| Figures of speech | a figurative word for a literal fact: "wipes out" for overwrites, "survives" for stays active, "lands" for is committed, "reaches" for is passed to, "its own machine" for the client, "the rest" for a list left unsaid | The literal word the field uses, or the list itself. |
| Invented terms | a name made up in the project or the conversation, used as if the reader knows it | The field's standard term, or the coined name said in standard terms the first time. |
| Stiff synonyms | utilize, authored, relocated, attempted, passed away, commence, facilitate, endeavor | use, wrote, moved, tried, died, start, help, try. |
| Inflated business verbs | owning or owned (a product, a roadmap, billing), in my wheelhouse, leveraging, spearheading, passionate about, championed, drove (an initiative), orchestrated | The plain action that happened: built, ran, wrote, set up, fixed, tested. "Owned billing" becomes "wrote the billing service and fixed its failed-charge retries". |
| Signpost transitions | a sentence or paragraph opened with a label for the next topic: "On the X side,", "On the X front,", "Alongside Y,", "When it comes to X,", "In terms of X,", "As for X,", "Turning to X," | Open with how this idea follows from the last one: the cause, result, condition or contrast that links them. When nothing links them, start a new paragraph with its own subject. |
| Elegant variation | a new label for the same subject in each sentence | One name for one thing, every time. |
| Hedging disclaimers | it's important/worth noting; while specific details are limited; not widely documented; based on available information; in the provided sources; does not by itself establish; should not be confused with; as of my last knowledge update; as an AI language model | What is known, cited. Leave out what is not known; never announce its absence. |
| Summary endings | In summary, In conclusion, Overall, Ultimately, To sum up; a Conclusion or Key takeaways section; a closing line restating the paragraph | End on the last fact. |
| Choppy, disconnected sentences | a paragraph of short statements that could be shuffled without changing the argument ("I did X. I added Y. I built Z."); every sentence 8 to 20 words; prose left choppy by cutting filler sentence by sentence or chopping where a dash used to be | Join ideas that are cause and effect, condition or contrast into one sentence that says how they relate, and let sentence length follow the thought: some long, some short. Adding transition words or alternating lengths without a real relation is not a repair. |

## Formatting

| Sign | Banned forms | Write instead |
| --- | --- | --- |
| Em dashes | — and spaced – or -- | A comma, colon, parentheses or a new sentence. |
| Title case headings | "The Rich History Of Our Town" | Sentence case: "History of the town". |
| "X and Y" headings | Awards and recognition, Challenges and legacy, History and background | One subject per heading; fold recognition into the history it belongs to. |
| Bold scattered in prose | several bolded "key terms" in one paragraph | At most one bold phrase per paragraph, for a term being defined. |
| Inline-header lists | `- **Location:** central`, `1. Historical Context:` | Bullets that are plain sentences, or prose. |
| Emoji as formatting | emoji before headings or bullets, sign-offs like "Happy editing! 🚀" | None. |
| Tiny tables | a two- or three-row table holding what one sentence says | A sentence. Tables only for real rows and columns. |
| Heading errors | a heading repeating the page title, skipped levels, many top-level headings, a heading holding only subheadings | One title, and heading levels in order. |
| Wrong markup | Markdown asterisks, `#` headings or `---` rules in HTML, wikitext, email or plain text | The destination's own markup. |
| Curly quotes | “ ” ‘ ’, especially mixed with straight ones | Straight quotes throughout, unless the publication's style requires curly ones everywhere. |
| Title as a proper noun | "**Catchment area (health)** refers to..."; "X editions is the chronological list of..." | Open with the subject itself: "A catchment area is...". |

## Talking to the reader

| Sign | Banned forms | Write instead |
| --- | --- | --- |
| Chatbot talk | I hope this helps; Of course!; Certainly!; You're absolutely right; Would you like me to...; Is there anything else; let me know; here is a...; great question; feel free to; a more detailed breakdown; check this before publishing | Nothing. The text speaks to its reader, never to whoever asked for it. |
| Form-letter openers | I hope this message finds you well; I am writing to...; Dear [Team]; I understand your concerns | Open with the point. |
| Windup opener | a first sentence that clears its throat before the point: "I've spent the last few years...", "X caught my attention", "As someone who..."; a first paragraph that tells the reader their own situation, posting, question or request back to them | Sentence one carries the point, the proof or the claim. Leave out context the reader already has; background comes after the point, and only what the reader lacks. |
| Customer-service tone | I have carefully reviewed; I apologize for any inconvenience; please point them out to me and I will resolve them | Plain statements of what was done and what is wrong. |
| Placeholders | [Your Name], [Year], [Insert link], (Add your URL here), 2025-XX-XX, INSERT_SOURCE_URL, PASTE_VIDEO_URL_HERE, example.com links | The real value, or cut the line. |
| Citation debris | utm_source=chatgpt.com / openai / copilot.com, referrer=grok.com, contentReference[oaicite:1], ↩ | Clean links, each opened and checked. |

## Edit notes

When the edit comes with a summary (a change note, changelog, commit message
or reply saying what changed):

| Sign | Banned forms | Write instead |
| --- | --- | --- |
| Canned assurance | refined, enhanced, enriched, streamlined, improved for clarity/flow/readability, ensured that it adheres to, neutral/encyclopedic/professional tone | What changed in the content, specifically: "cut the founding-date claim, which no source supports". |
| What was kept or avoided | while preserving the original meaning, retained the technical details, avoided... | Nothing. Describe only what changed. |
| Source boasting | added sourced/verified information, improved attribution, with independent secondary sources | The facts added, and which source supports each. |
| Markup detail | lists of parameter names, "internal links", "inline citations" | The reader-visible change. |
