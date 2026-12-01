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
from collections.abc import Iterable, Iterator, Mapping, Sequence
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


def parse_box_line(matched: re.Match[str]) -> Line:
    """Build a Line from an already-matched BOX line."""
    text = matched["text"].strip()
    line_id_match = LINE_ID.match(text)
    sha_match = LINE_SHA.search(text)
    line_id: str | None = None
    if line_id_match:
        line_id = line_id_match["id"]
    sha: str | None = None
    if sha_match:
        sha = sha_match["sha"]
    return Line(matched["mark"] != " ", text, line_id, sha)


@cache
def checklist(body):
    """The '- [ ]' and '- [x]' lines outside code fences."""
    found, fenced = [], False
    for raw in (body or "").splitlines():
        if FENCE.match(raw):
            fenced = not fenced
            continue
        if not fenced:
            matched = BOX.match(raw)
            if matched:
                found.append(parse_box_line(matched))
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


def merge_commit_proofs(*, newer: CommitProofs, older: CommitProofs) -> CommitProofs:
    """Combine two commit proof indexes, keeping newer's commit when both claim the same line."""
    claims: dict[int, Mapping[str, str]] = {}
    for number in newer.claims.keys() | older.claims.keys():
        combined = dict(older.claims.get(number, ()))
        combined.update(newer.claims.get(number, ()))
        claims[number] = MappingProxyType(combined)
    mentioned: dict[int, tuple[str, ...]] = {}
    for number in newer.mentioned.keys() | older.mentioned.keys():
        shas = set(older.mentioned.get(number, ()))
        shas.update(newer.mentioned.get(number, ()))
        mentioned[number] = tuple(sorted(shas))
    return CommitProofs(
        claims=MappingProxyType(claims),
        mentioned=MappingProxyType(mentioned),
        referenced=newer.referenced | older.referenced,
        closing=newer.closing | older.closing,
    )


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
        elif not fenced:
            matched = BOX.match(raw)
            if matched and parse_box_line(matched).key in keys:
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


@dataclass(frozen=True, kw_only=True)
class WordingIndex:
    """Precomputed current-line wordings and word sets for fast rewording checks."""

    entries: tuple[tuple[str, frozenset[str]], ...]
    exact: frozenset[str]


def index_wordings(lines: Sequence[Line]) -> WordingIndex:
    """Index current checklist lines once for repeated exact and similarity checks."""
    wordings = tuple(line.wording for line in lines)
    entries = tuple((wording, frozenset(wording.split())) for wording in wordings)
    return WordingIndex(entries=entries, exact=frozenset(wordings))


def matches_wording(text: str, index: WordingIndex) -> bool:
    """Whether text matches any indexed wording directly or with at least REWORD_SIMILARITY."""
    if text in index.exact:
        return True
    text_len = len(text)
    text_tokens = frozenset(text.split())
    candidates: list[tuple[int, str]] = []
    for wording, tokens in index.entries:
        total = text_len + len(wording)
        if total == 0:
            return True
        if (2.0 * min(text_len, len(wording)) / total) < REWORD_SIMILARITY:
            continue
        candidates.append((len(text_tokens & tokens), wording))
    candidates.sort(key=lambda pair: pair[0], reverse=True)
    for _overlap, wording in candidates:
        matcher = difflib.SequenceMatcher(None, text, wording)
        if (
            matcher.real_quick_ratio() >= REWORD_SIMILARITY
            and matcher.quick_ratio() >= REWORD_SIMILARITY
            and matcher.ratio() >= REWORD_SIMILARITY
        ):
            return True
    return False


def reworded(line: Line, current: Sequence[Line]) -> bool:
    """Whether an id-less line that left the body lives on as a current line, reworded or
    given a line id."""
    return matches_wording(line.text, index_wordings(current))


def removed_unproved_lines(
    evidences: Sequence[Evidence],
    revisions: Sequence[str],
) -> Iterator[Line]:
    """Yield each unique earlier checklist line removed without proof across evidences or rewording."""
    if not evidences or not revisions:
        return
    current = evidences[0].lines
    keys = {line.key for line in current}
    wordings = index_wordings(current)
    seen: set[str] = set()
    for revision in revisions:
        for line in checklist(revision):
            if line.key in keys or line.key in seen:
                continue
            seen.add(line.key)
            if all(evidence.proof_of(line) for evidence in evidences):
                continue
            if line.line_id is None and matches_wording(line.text, wordings):
                continue
            yield line


def moved_body_targets(
    entries: Iterable[tuple[Sequence[Evidence], Sequence[str]]],
) -> tuple[int, ...]:
    """Collect unique target issue numbers referenced by moved-to records for removed unproved lines."""
    targets: list[int] = []
    for evidences, revisions in entries:
        if not evidences or not revisions:
            continue
        moved_keys: dict[str, int] = {}
        for key, (moved_to, _why) in changes(evidences[0].body).items():
            match moved_to:
                case int() as destination:
                    moved_keys[key] = destination
                case None:
                    continue
        if not moved_keys:
            continue
        for line in removed_unproved_lines(evidences, revisions):
            match moved_keys.get(line.key):
                case int() as destination:
                    targets.append(destination)
                case None:
                    continue
    return tuple(dict.fromkeys(targets))


def removed_findings(evidence, revisions, read_body):
    """(kind, message) for every line an earlier revision had that the body lost
    without proof or a record. read_body(number) returns another issue's body."""
    me = f"#{evidence.number}"
    recorded = changes(evidence.body)
    found = []
    for line in removed_unproved_lines((evidence,), revisions):
        moved_to, why = recorded.get(line.key, (None, None))
        match moved_to:
            case int() as destination:
                if not carries(read_body(destination), line, evidence.number):
                    found.append(("moved-missing", f"{me} records '{line.key}' as moved to #{destination},"
                                  f" but #{destination} has no line '{line.key}'"))
            case None:
                if not why:
                    found.append(("removed-unrecorded", f"{me} lost the line '{line.text}' with no proof and no"
                                  f" record; restore it, or add '- {line.key}: moved to #M' or"
                                  f" '- {line.key}: dropped, <reason>' under '## Checklist changes'"))
    return found


def with_derived_ticks(evidence):
    """The body with every box set to what the evidence proves."""
    out, fenced = [], False
    body = evidence.body or ""
    for raw in body.splitlines():
        if FENCE.match(raw):
            fenced = not fenced
        if not fenced:
            matched = BOX.match(raw)
            if matched:
                line = parse_box_line(matched)
                mark = " "
                if evidence.proof_of(line):
                    mark = "x"
                raw = raw[:matched.start("mark")] + mark + raw[matched.end("mark"):]
        out.append(raw)
    suffix = ""
    if body.endswith("\n"):
        suffix = "\n"
    return "\n".join(out) + suffix
