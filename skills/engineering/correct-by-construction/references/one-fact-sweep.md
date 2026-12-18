# One-fact sweep: find every fact stored twice

Contents: What counts as a second copy · The sweep · Ranking · Repair · Report

A fact drifts when it is stored in two places. Find every such pair, then
close each with the protocol's steps 8 and 9.

## What counts as a second copy

A fact has one source. Every other place that stores it is a second copy,
whether a person edits it by hand or a generator writes it. A generator, a
sync script or a check whose only job is keeping a saved copy equal to its
source is part of that copy, not a repair of it.

A copy computed when it is read and never saved is no copy: it is a reader of
the source.

The one saved copy that may stay is a file something outside the repository
reads from disk in exactly that form, such as a project file another tool
opens, a lockfile a package manager reads or an artifact a store requires.
Name that reader. The build writes the file from the source, and nothing
compares the two.

## The sweep

Walk every category. For each hit, record the fact, its source, every saved
copy, and every generator or check that exists to keep a copy equal to the
source.

1. **Copy plus guard.** A committed file that a command can rebuild from other
   files in the repository, plus whatever fails when it falls behind. List
   every command that writes a committed file, then every check, hook or CI
   step that compares a file with a fresh rebuild or with the facts it was
   built from. Each pair is a finding: the copy, its generator and its check
   together.
2. **Check versus enforcer.** Pair every pre-flight check (`--check`, lint,
   dry run, status command) with the gate that actually refuses (publish,
   deploy, install). List the gate's refusal causes and match each to a
   check-side counterpart; any refusal the check is silent about is a finding.
   Prove it by enumeration, not by reading intentions. The repair is a check
   that calls the enforcer's own code, not a second list of its rules.
3. **Records versus the external system.** Anywhere the code stores what it
   believes about a client, service or peer (config hashes, install logs,
   registration entries) instead of asking the system. The system's own
   listing is the source; the record is a cache acting as an authority.
4. **Hand-kept twins.** Fakes, fixtures or mocks that reproduce by hand what a
   real component emits (wire formats, exit codes, rendered output). Output
   the real component produces when the test runs is the source; saved or
   typed-out output is a copy.
5. **Constants across a boundary.** The same number, cadence, name or path in
   two repositories, two languages, or code plus config (a timer interval and
   the staleness math that assumes it; a cap copied from a vendor). One side
   reads the other; when the other is an external system, read it from that
   system or its published package at build time.
6. **Status from display text.** Health, success or classification derived by
   matching prose meant for people (`startswith`, a substring of a message). A
   copy edit flips the verdict. The fact needs a structured field produced
   where the prose is produced.
7. **Prose restating code.** Docs, READMEs, changelogs and instruction files
   carrying counts, inventories, paths or command spellings the code also
   owns. The prose names the command or file that answers instead.
8. **Ledgers versus machine inventories.** Human-readable summaries
   duplicating rows a machine surface owns.
9. **Derived assets saved by hand.** Sets of generated files committed directly
   (platform icon sizes, splash screens, social cards, compiled styles). The
   source is one master (a vector icon, a source stylesheet); the build
   produces every derived file and the repository does not store them.
10. **Types and checks beside each other.** A hand-written type beside a
    runtime schema of the same data; a carved or loosened type standing in for
    one shaped at its source (see the data-shape reference); a runtime check
    where a type could make the state unwritable.

## Ranking

Order by how soon it bites, not by drama:

- **Already bit:** the drift has produced a wrong answer or a blocked push.
  Cite it.
- **Armed:** both copies are edited on live paths; drift is one commit away.
- **Latent:** drift needs an outside change (a vendor update, a rename) to
  matter. Name the trigger.

## Repair

For each finding, delete the copy, its generator and its check in one change,
and point every reader at the source. A reader that needs a different shape
computes it from the source when it reads.

Keep a saved copy only for an outside reader named under "What counts as a
second copy". Then the build writes it, and the change still deletes any check
that compares it with its source.

Never repair drift by adding a generator, a sync step or a check that fails
when two copies disagree: each one costs time on every change, a step every
agent must remember and a failure that blocks unrelated work, and the copy is
still there. A repair of "be careful" is no repair either.

## Report

Report in the reply layout the user's instructions set, with no fixed fields, labels or tables of your own. Lead with the fix: the source of each fact and the copies, generators and checks the change deletes, naming each file, command or gate. For any saved copy that stays, name the outside reader that needs it. Then give the evidence behind each finding. When the findings share no cause, say so and lead with the worst one's repair.
