---
"checkpickerupper-skills": minor
---

**`correct-by-construction`** and **`antimatter-code-quality-review`** search for implicit state machines.

Both skills now look for a lifecycle the code runs without naming it: stages spelled as booleans, nullable fields, timestamps or a free-text status, several writers that each set the next stage, a call order kept by convention, and readers that repeat checks such as `sent && !paid`. Each finding lists the stages, the writers that move between them and a forbidden move the code still permits. The fix it gives is one closed type of states with one transition function per allowed move as the only writer.
