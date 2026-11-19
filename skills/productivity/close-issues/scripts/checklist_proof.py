"""Which checklist lines of an issue are proved, and which left its body without a record.

A checklist line is done only when something checkable proves it, never because
its box was ticked by hand:

- a landed commit names the line: `Part of #N: <line id>` (or `Closes #N: <id>`,
  several ids separated by commas);
- the line ends with a commit hash, `(abc1234)`, of a landed commit that names #N;
- a `## Proof` line `- <line id>: <link>` records a link a person can open;
- on a decision issue, the `## Decision` section answers it.

A line id is the lowercase word before the first colon: `- [ ] cleanse: Cleanse
effects`. Every line that ever appeared in the body, read from its edit history,
must still be there, be proved, or be recorded under `## Checklist changes` as
`- <id or text>: moved to #M` (and found in #M, under the same key or with its
wording, a new line id and `(was #N)`) or `- <id or text>: dropped, <reason>`.
"""

import difflib
import re
from bisect import bisect_left
from collections.abc import Mapping
from dataclasses import dataclass
from functools import cache, cached_property
from types import MappingProxyType

FENCE = re.compile(r"^\s*(```|~~~)\s*(?P<lang>\S*)")
HEADING = re.compile(r"^#{1,6} ")
BOX = re.compile(r"^\s*[-*+] \[(?P<mark>[ xX])\] (?P<text>.+)$")
ID = r"[a-z0-9][a-z0-9_-]*"
LINE_ID = re.compile(rf"^(?P<id>{ID}):\s+\S")
ID_PREFIX = re.compile(rf"^{ID}:\s+")
LINE_SHA = re.compile(r"\((?P<sha>[0-9a-f]{7,40})\)\s*$")
CHANGE = re.compile(r"^\s*[-*+] (?P<key>.+?): (?:moved to #(?P<to>\d+)|dropped[,:]?\s*(?P<why>.*))\s*$")
PROOF_LINE = re.compile(rf"^\s*[-*+] (?P<id>{ID}):\s*(?P<evidence>.*https?://\S+.*)$")
CLOSING_PREFIX = r"\b(?:close[sd]?|fix(?:e[sd])?|resolve[sd]?)\s*:?\s+"
PROGRESS_PREFIX = r"\bPart of\s+"
REFERENCE = r"(?P<ref>(?:[\w.-]+/[\w.-]+)?#\d+)"
COMMIT_REFERENCE = re.compile(rf"(?:(?P<closing>{CLOSING_PREFIX})|{PROGRESS_PREFIX}){REFERENCE}"
                              rf"(?::\s*(?P<ids>{ID}(?:\s*,\s*{ID})*))?", re.IGNORECASE)
MENTION = re.compile(r"(?:(?<=\s)|(?<=\()|^)(?P<ref>(?:[\w.-]+/[\w.-]+)?#\d+)", re.MULTILINE)
REWORD_SIMILARITY = 0.6


@dataclass(frozen=True)
class Line:
    ticked: bool
    text: str
    line_id: str | None
    sha: str | None

    @property
    def key(self):
        return self.line_id or self.text

    @property
    def wording(self):
        """The text without its line id, so a line that gains an id keeps its wording."""
        return ID_PREFIX.sub("", self.text, count=1) if self.line_id else self.text


@cache
def checklist(body):
    """The '- [ ]' and '- [x]' lines outside code fences."""
    found, fenced = [], False
    for raw in (body or "").splitlines():
        if FENCE.match(raw):
            fenced = not fenced
            continue
        match = None if fenced else BOX.match(raw)
        if match:
            text = match["text"].strip()
            line_id, sha = LINE_ID.match(text), LINE_SHA.search(text)
            found.append(Line(match["mark"] != " ", text, line_id and line_id["id"], sha and sha["sha"]))
    return tuple(found)


def section_lines(body, heading):
    lines, inside = [], False
    for raw in (body or "").splitlines():
        if HEADING.match(raw):
            inside = raw.strip().lower() == heading.lower()
            continue
        if inside:
            lines.append(raw)
    return lines


def reference_number(reference, repo):
    prefix, _, number = reference.partition("#")
    if not prefix or prefix.casefold() == repo.casefold():
        return int(number)
    return None


@dataclass(frozen=True, kw_only=True)
class CommitProofs:
    """One parsed history shared by every issue and checklist line in an assessment."""

    claims: Mapping[int, Mapping[str, str]]
    mentioned: Mapping[int, tuple[str, ...]]
    referenced: frozenset[int]
    closing: frozenset[int]


def commit_proofs(repo, commits):
    claims, mentioned, referenced, closing = {}, {}, set(), set()
    for sha, message in commits:
        for match in COMMIT_REFERENCE.finditer(message):
            number = reference_number(match["ref"], repo)
            if number is None:
                continue
            referenced.add(number)
            if match["closing"]:
                closing.add(number)
            if match["ids"]:
                proved = claims.setdefault(number, {})
                for key in match["ids"].split(","):
                    proved.setdefault(key.strip(), sha)
        for match in MENTION.finditer(message):
            number = reference_number(match["ref"], repo)
            if number is not None:
                mentioned.setdefault(number, set()).add(sha)
    return CommitProofs(claims=MappingProxyType({number: MappingProxyType(lines) for number, lines in claims.items()}),
                        mentioned=MappingProxyType({number: tuple(sorted(shas)) for number, shas in mentioned.items()}),
                        referenced=frozenset(referenced), closing=frozenset(closing))


@dataclass(frozen=True, kw_only=True)
class Evidence:
    """What can prove the lines of issue #number."""
    number: int
    repo: str
    commits: CommitProofs
    body: str
    decided: bool

    @cached_property
    def lines(self):
        return tuple(checklist(self.body))

    @cached_property
    def links(self):
        found = {}
        for raw in section_lines(self.body, "## Proof"):
            match = PROOF_LINE.match(raw)
            if match:
                found.setdefault(match["id"], match["evidence"].strip())
        return MappingProxyType(found)

    def proof_of(self, line):
        """How the line is proved, or None."""
        if self.decided:
            return "the ## Decision section"
        sha = self.commits.claims.get(self.number, {}).get(line.line_id)
        if sha:
            return f"commit {sha[:10]}"
        if line.sha:
            named = self.commits.mentioned.get(self.number, ())
            index = bisect_left(named, line.sha)
            if index < len(named) and named[index].startswith(line.sha):
                return f"commit {named[index][:10]}"
        link = self.links.get(line.line_id)
        if link:
            return f"the ## Proof link {link}"
        return None


def unproved_lines(evidence):
    """Every checklist line nothing proves: each one stops the issue closing."""
    return [line for line in evidence.lines if not evidence.proof_of(line)]


def line_findings(evidence):
    """(kind, message) for every line nothing proves: an unticked line is open work,
    a ticked one was ticked by hand."""
    me, found = f"#{evidence.number}", []
    for line in unproved_lines(evidence):
        if not line.ticked:
            found.append(("unticked", f"{me} has an open line: {line.text}"))
        elif line.line_id:
            found.append(("ticked-unproven", f"{me} line '{line.line_id}' is ticked but no landed commit says"
                          f" 'Part of {me}: {line.line_id}' and no ## Proof link names it"))
        else:
            found.append(("ticked-unproven", f"{me} line '{line.text}' is ticked with no line id and no commit"
                          " hash; give it an id and land the commit that names it, or end it with the hash of"
                          " the landed commit that did it"))
    return found


def moved_line(line_id, line, number):
    """The checklist line that carries a line of issue #number into another issue."""
    return f"- [ ] {line_id}: {line.wording} (was #{number})"


def change_record(key, moved_to=None, dropped=None):
    """The '## Checklist changes' line for a line that left the body; give moved_to or dropped."""
    return f"- {key}: moved to #{moved_to}" if moved_to is not None else f"- {key}: dropped, {' '.join(dropped.split())}"


def without_lines(body, keys):
    """The body without the checklist lines whose key is in keys, and without the heading
    of any section those lines leave empty."""
    sections, fenced = [[None, [], False]], False
    for raw in (body or "").splitlines():
        if FENCE.match(raw):
            fenced = not fenced
        elif not fenced and HEADING.match(raw):
            sections.append([raw, [], False])
            continue
        elif not fenced and BOX.match(raw) and checklist(raw)[0].key in keys:
            sections[-1][2] = True
            continue
        sections[-1][1].append(raw)
    out = []
    for heading, lines, emptied in sections:
        if emptied and heading is not None and not any(line.strip() for line in lines):
            continue
        out += ([heading] if heading is not None else []) + lines
    return "\n".join(out) + ("\n" if (body or "").endswith("\n") else "")


def carries(target_body, line, number):
    """Whether another issue's body holds a line moved out of issue #number: the same key,
    or the same wording under a new line id, marked '(was #number)'."""
    marker = f"(was #{number})"
    return any(other.key == line.key or (other.text.endswith(marker)
               and other.wording[:-len(marker)].rstrip() == line.wording)
               for other in checklist(target_body))


def changes(body):
    """The recorded moves and drops under '## Checklist changes': key -> (moved_to, why)."""
    recorded = {}
    for raw in section_lines(body, "## Checklist changes"):
        match = CHANGE.match(raw)
        if match:
            recorded[match["key"].strip()] = (int(match["to"]) if match["to"] else None, match["why"])
    return recorded


def reworded(line, current):
    """Whether an id-less line that left the body lives on as a current line, reworded or
    given a line id."""
    return any(difflib.SequenceMatcher(None, line.text, other.wording).ratio() >= REWORD_SIMILARITY
               for other in current)


def removed_findings(evidence, revisions, read_body):
    """(kind, message) for every line an earlier revision had that the body lost
    without proof or a record. read_body(number) returns another issue's body."""
    me = f"#{evidence.number}"
    current = evidence.lines
    keys = {line.key for line in current}
    recorded = changes(evidence.body)
    seen, found = set(), []
    for revision in revisions:
        for line in checklist(revision):
            if line.key in keys or line.key in seen:
                continue
            seen.add(line.key)
            if (line.line_id is None and reworded(line, current)) or evidence.proof_of(line):
                continue
            moved_to, why = recorded.get(line.key, (None, None))
            if moved_to is not None:
                if not carries(read_body(moved_to), line, evidence.number):
                    found.append(("moved-missing", f"{me} records '{line.key}' as moved to #{moved_to},"
                                  f" but #{moved_to} has no line '{line.key}'"))
            elif not why:
                found.append(("removed-unrecorded", f"{me} lost the line '{line.text}' with no proof and no"
                              f" record; restore it, or add '- {line.key}: moved to #M' or"
                              f" '- {line.key}: dropped, <reason>' under '## Checklist changes'"))
    return found


def with_derived_ticks(evidence):
    """The body with every box set to what the evidence proves."""
    out, fenced = [], False
    for raw in (evidence.body or "").splitlines():
        if FENCE.match(raw):
            fenced = not fenced
        match = None if fenced else BOX.match(raw)
        if match:
            line = checklist(raw)[0]
            mark = "x" if evidence.proof_of(line) else " "
            raw = raw[:match.start("mark")] + mark + raw[match.end("mark"):]
        out.append(raw)
    return "\n".join(out) + ("\n" if (evidence.body or "").endswith("\n") else "")
