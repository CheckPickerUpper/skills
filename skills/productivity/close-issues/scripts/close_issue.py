#!/usr/bin/env python3
"""Close a GitHub issue only when nothing open hides under it, and record why.

An issue closes for one of four reasons, each recorded in its body:
completed (the proof a person can check), a duplicate (after the survivor
carries every detail under "(was #N)"), out of date (the evidence that the
code or release it describes moved on), or not planned (the owner's decision,
quoted). Open sub-issues and unticked checklist lines block every close; a
duplicate's unticked lines may close once the survivor carries them. An issue
whose body has a reproduction section closes as completed only after a rerun of
that reproduction is recorded and shows it fixed: passing tests are not a rerun.
A checklist line is done only when a landed commit names it ('Part of #N: <id>')
or another proof in checklist_proof.py holds; a box ticked by hand counts for
nothing, and a line that left the body needs a recorded move or drop.

Run every command inside a checkout of the repository: the landed commits are
read from its origin's landing branch (the repository's default branch, or
--branch).

    close_issue.py ready --repo OWNER/REPO --issue N
        Lists what stops N closing. Exits 1 while anything does.
    close_issue.py sync --repo OWNER/REPO --issue N
        Sets every checklist box of N to what its proof shows.
    close_issue.py pre-push REMOTE URL
        Checks progress and closing references against landed and outgoing proof.
        Requires a closing keyword when a default-branch push completes an issue.
    close_issue.py complete-push REMOTE URL --branch BRANCH
        Reads a pre-push JSON plan, verifies its landing, then completes only the
        issues whose current proof is verified and reads their closed state back.
    close_issue.py reran --repo OWNER/REPO --issue N --ran TEXT --saw TEXT --result fixed|still-fails
        Writes the rerun of N's reproduction under '## Reproduction rerun'. Refuses
        a rerun that runs none of the reproduction's commands. Exits 1 while the
        reproduction still fails.
    close_issue.py completed --repo OWNER/REPO --issue N --proof TEXT [--proof TEXT ...]
        Writes the proof under '## Proof' and closes N as completed. Also
        records proof on an issue a 'Closes #N' commit already closed.
    close_issue.py duplicate --repo OWNER/REPO --issue N --of M
        Closes N as a duplicate of M once M is open and its body holds "(was #N)"
        and every unticked line of N.
    close_issue.py out-of-date --repo OWNER/REPO --issue N --evidence TEXT
        Writes the evidence under '## Out of date' and closes N as not planned.
    close_issue.py not-planned --repo OWNER/REPO --issue N --owner-said TEXT
        Writes the owner's decision under '## Not planned' and closes N.

Every closing command reads the issue back and exits 1 unless it closed for
the stated reason with its record in the body.
"""

import argparse
import json
import os
import re
import subprocess
import sys
from dataclasses import asdict, dataclass
from enum import Enum
from graphlib import CycleError, TopologicalSorter

from checklist_proof import FENCE, HEADING, Evidence, checklist, commit_proofs, section_lines, line_findings, removed_findings, with_derived_ticks

EXIT_FINDINGS = 1
EXIT_UNREADABLE = 2

RULE = (
    "An issue closes as completed with proof, as a duplicate once the survivor"
    " holds its details, or as not planned on the owner's word. Nothing closes"
    " while it has open sub-issues or unproved checklist lines: finish them, move"
    " them under an open parent, or close each with its own reason first. A line is"
    " proved by a landed commit that names it ('Part of #N: <line id>'), never by a"
    " box ticked by hand, and a line leaves the body only with a recorded move or"
    " drop under '## Checklist changes'. An issue"
    " with a reproduction closes as completed only once a recorded rerun of that"
    " reproduction shows it fixed; tests that pass are not that rerun."
)
DECISION_LABEL = re.compile(r"decision", re.IGNORECASE)
REPRO_HEADING = re.compile(
    r"^#{1,6}\s+(steps to reproduce|how to reproduce|to reproduce|reproduce|reproduction( steps)?"
    r"|repro( steps)?)\s*:?\s*$", re.IGNORECASE)
RERUN_HEADING = "## Reproduction rerun"
RERUN_FIELD = re.compile(r"^\s*[-*+]?\s*(?P<name>Ran|Saw|Result):\s*(?P<value>.*)$")
INLINE_CODE = re.compile(r"`([^`\n]+)`")
SHELL_LANGS = {"sh", "bash", "zsh", "fish", "shell", "console", "shell-session", "powershell", "ps1",
               "pwsh", "cmd", "bat"}
RESULTS = {"fixed": "fixed", "still-fails": "still fails"}
ISSUE_FIELDS = """
  title url stateReason body
  labels(first: 30) { nodes { name } }
  parent { number title url state }
  subIssues(first: 100) { nodes { id number title url state } pageInfo { hasNextPage endCursor } }
  duplicateOf { number url }
  milestone { number title state issues(states: OPEN) { totalCount } }
  userContentEdits(first: 100) { nodes { diff } pageInfo { hasNextPage endCursor } }
"""
READ_BACK_FIELDS = """
  stateReason body duplicateOf { number url }
  milestone { number title state issues(states: OPEN) { totalCount } }
"""
REASONS = {"completed": "COMPLETED", "duplicate": "DUPLICATE", "out-of-date": "NOT_PLANNED",
           "not-planned": "NOT_PLANNED"}


def unticked_lines(body):
    """The text of each '- [ ]' line outside code fences."""
    return [line.text for line in checklist(body) if not line.ticked]


def has_section(body, heading):
    return any(line.strip().lower() == heading.lower() for line in (body or "").splitlines())


def with_section(body, heading, content):
    """The body with the section under heading replaced by content, or appended."""
    lines = (body or "").splitlines()
    for start, line in enumerate(lines):
        if line.strip().lower() == heading.lower():
            end = start + 1
            while end < len(lines) and not HEADING.match(lines[end]):
                end += 1
            tail = lines[end:]
            lines = lines[:start] + [heading, "", *content.splitlines()] + ([""] + tail if tail else [])
            return "\n".join(lines).rstrip("\n") + "\n"
    trimmed = (body or "").rstrip("\n")
    return f"{trimmed}\n\n{heading}\n\n{content}\n".lstrip("\n")


def is_decision(issue):
    return any(DECISION_LABEL.search(label["name"]) for label in issue["labels"]["nodes"])


def evidence_for(issue, repo, commits):
    decided = is_decision(issue) and any(line.strip() for line in section_lines(issue["body"], "## Decision"))
    return Evidence(number=issue["number"], repo=repo, commits=commits, body=issue["body"] or "", decided=decided)


def open_pieces(issue, evidence, revisions=(), read_body=None):
    """What open work sits under the issue: (kind, message) pairs."""
    me = f"#{issue['number']}"
    found = []
    for child in issue["subIssues"]["nodes"]:
        if child["state"] == "OPEN":
            found.append(("open-sub-issue", f"{me} has open sub-issue #{child['number']} {child['title']}"))
    found += line_findings(evidence)
    if revisions:
        found += removed_findings(evidence, revisions, read_body)
    return found


def uncarried_pieces(issue, survivor):
    """Open pieces of a duplicate that its survivor does not carry: an unticked line
    the survivor's body repeats travels with it; an open sub-issue never does."""
    carried = survivor["body"] or ""
    me = f"#{issue['number']}"
    found = [("open-sub-issue", f"{me} has open sub-issue #{child['number']} {child['title']}")
             for child in issue["subIssues"]["nodes"] if child["state"] == "OPEN"]
    found += [("unticked", f"{me} has an unticked line #{survivor['number']} does not carry: {text}")
              for text in unticked_lines(issue["body"]) if text not in carried]
    return found


def section(body, matches):
    """The heading and lines of the first section whose heading matches, ignoring
    heading-like lines inside code fences; (None, []) when there is none."""
    heading, lines, fenced = None, [], False
    for line in (body or "").splitlines():
        if FENCE.match(line):
            fenced = not fenced
        elif not fenced and HEADING.match(line):
            if heading:
                break
            if matches(line.strip()):
                heading = line.strip()
                continue
        if heading:
            lines.append(line)
    return heading, lines


def reproduction(body):
    return section(body, lambda line: bool(REPRO_HEADING.match(line)))


def reproduction_commands(lines):
    """What the reproduction runs: its inline code, the lines of its shell blocks,
    and any '$ ' line in its other blocks."""
    found, fence_lang = [], None
    for line in lines:
        fence = FENCE.match(line)
        if fence:
            fence_lang = None if fence_lang is not None else fence["lang"].lower()
            continue
        text = line.strip()
        if fence_lang is None:
            found += [code.strip() for code in INLINE_CODE.findall(line) if code.strip()]
        elif text.startswith("$ "):
            found.append(text[2:].strip())
        elif fence_lang in SHELL_LANGS and text and not text.startswith("#"):
            found.append(text)
    return list(dict.fromkeys(" ".join(c.split()) for c in found if c.strip()))


def runs_reproduction(ran, commands):
    """Whether the rerun names one of the reproduction's commands; a reproduction
    written only in prose has none to name, so any rerun of it counts."""
    ran = " ".join(ran.split())
    return not commands or any(command in ran for command in commands)


def recorded_rerun(body):
    """The Ran, Saw and Result fields under '## Reproduction rerun', or None."""
    heading, lines = section(body, lambda line: line.lower() == RERUN_HEADING.lower())
    if not heading:
        return None
    fields = {}
    for line in lines:
        match = RERUN_FIELD.match(line)
        if match:
            fields[match["name"].lower()] = match["value"].strip()
    return fields


def rerun_findings(issue):
    me = f"#{issue['number']}"
    heading, lines = reproduction(issue["body"])
    if not heading:
        return []
    rerun = recorded_rerun(issue["body"])
    if rerun is None:
        return [("no-rerun", f"{me} has a reproduction under '{heading}' and no recorded rerun of it."
                 " Rerun that reproduction on the fixed code and record it with 'close_issue.py reran';"
                 " tests that pass are not a rerun")]
    commands = reproduction_commands(lines)
    if not runs_reproduction(rerun.get("ran", ""), commands):
        return [("rerun-unrelated", f"{me}'s recorded rerun ran '{rerun.get('ran', '')}', which is none of"
                 f" its reproduction's commands: {', '.join(commands)}")]
    if rerun.get("result", "").lower() != RESULTS["fixed"]:
        return [("repro-still-fails", f"{me}'s reproduction still fails on its last rerun"
                 f" ({rerun.get('saw', '')}); the bug is not fixed, whatever the tests say")]
    return []


def ready_findings(issue, evidence, revisions=(), read_body=None):
    found = open_pieces(issue, evidence, revisions, read_body)
    if issue["state"] == "CLOSED" and issue["stateReason"] != "COMPLETED":
        found.append(("already-closed", f"#{issue['number']} is already closed as {issue['stateReason']}; reopen it first"))
    if is_decision(issue) and not evidence.decided:
        found.append(("no-decision", f"#{issue['number']} is a decision issue with no recorded answer under '## Decision'"))
    found += rerun_findings(issue)
    if not found and not completion_proofs(issue, evidence, revisions):
        found.append(("no-completion-proof", f"#{issue['number']} has no checklist proof, recorded decision or fixed reproduction establishing completion"))
    return found


def completion_proofs(issue, evidence, revisions):
    """The same positive completion evidence is required by ready, completed and push assessment."""
    lines = {line.key: line for revision in reversed(revisions) for line in checklist(revision)}
    lines.update((line.key, line) for line in evidence.lines)
    proofs = [(line.key, proof) for line in lines.values() if (proof := evidence.proof_of(line))]
    if evidence.decided:
        proofs.append(("decision", "the ## Decision section"))
    heading, reproduced = reproduction(evidence.body)
    if heading and any(line.strip() for line in reproduced) and not rerun_findings(issue):
        proofs.append(("reproduction", f"the recorded rerun: {recorded_rerun(evidence.body)}"))
    return tuple(proofs)


# Plain gh ignores this; a gh wrapper that refuses hand-typed closes reads it to let this script's closes through.
CLOSE_PASS = {"CLOSE_ISSUES_SCRIPT": "close_issue.py"}


def gh(*args, stdin=None, closing=False):
    # Only a close carries the pass, so the shared helper cannot close behind this script's checks.
    env = {**os.environ, **CLOSE_PASS} if closing or args[:2] == ("issue", "close") else None
    result = subprocess.run(["gh", *args], input=stdin, capture_output=True, text=True, env=env, check=False)
    if result.returncode != 0:
        raise RuntimeError(f"gh {' '.join(args[:3])}: {result.stderr.strip()}")
    return result.stdout


def graphql(query, **variables):
    args = ["api", "graphql", "-f", f"query={query}"]
    for name, value in variables.items():
        args += ["-F" if isinstance(value, int) else "-f", f"{name}={value}"]
    return json.loads(gh(*args))["data"]


def read_issue(repo, number):
    return read_issues(repo, (number,))[number]


def read_issues(repo, numbers):
    """One GraphQL read supplies all issues and their first edit-history pages for this phase."""
    return {number: read_children(repo, number, issue)
            for number, issue in read_issue_fields(repo, numbers, ISSUE_FIELDS).items()}


def read_issue_fields(repo, numbers, fields):
    numbers = tuple(numbers)
    if not numbers:
        return {}
    owner, name = repo.split("/")
    variables = {f"number_{index}": number for index, number in enumerate(numbers)}
    declarations = ", ".join(f"${key}: Int!" for key in variables)
    selections = "\n".join(f"issue_{index}: issue(number: $number_{index}) {{ id number state {fields} }}"
                             for index in range(len(variables)))
    query = f"query($owner: String!, $name: String!, {declarations}) {{ repository(owner: $owner, name: $name) {{ {selections} }} }}"
    result = graphql(query, owner=owner, name=name, **variables)["repository"]
    issues = {}
    for index, number in enumerate(numbers):
        issue = result[f"issue_{index}"]
        issue_node_id(issue, source=f"{repo}#{number}", number=number)
        issues[number] = issue
    return issues


class IssueIdentityUnreadable(RuntimeError):
    def __init__(self, *, source: str, number: object, observed: object) -> None:
        self.source, self.number, self.observed = source, number, observed
        super().__init__(f"{source}: cannot verify issue identity for {number!r}: {observed!r}")


def issue_node_id(issue, *, source, number=None):
    """Global node IDs distinguish sub-issues in different repositories with the same number."""
    match issue:
        case {"id": str() as node_id, "number": int() as observed, "state": "OPEN" | "CLOSED"} if node_id and type(observed) is int and observed > 0:
            if number is None or observed == number:
                return node_id
    raise IssueIdentityUnreadable(source=source, number=number, observed=issue)


def read_children(repo, number, issue):
    owner, name = repo.split("/")
    query = """query($owner: String!, $name: String!, $number: Int!, $after: String!) {
      repository(owner: $owner, name: $name) { issue(number: $number) {
        subIssues(first: 100, after: $after) {
          nodes { id number title url state } pageInfo { hasNextPage endCursor }
        }
      } }
    }"""
    fetch = lambda after: graphql(query, owner=owner, name=name, number=number, after=after)["repository"]["issue"]["subIssues"]
    children, nodes = issue["subIssues"], []
    for children in read_connection_pages(children, fetch, f"{repo}#{number}: cannot verify every sub-issue"):
        for child in children["nodes"]:
            issue_node_id(child, source=f"{repo}#{number} sub-issues")
        nodes.extend(children["nodes"])
    issue["subIssues"] = {**children, "nodes": nodes}
    return issue


class PaginationFault(Enum):
    UNREADABLE = "unreadable pagination"
    EMPTY_CURSOR = "empty pagination cursor"
    REPEATED_CURSOR = "repeated pagination cursor"


class PaginationFailed(RuntimeError):
    def __init__(self, *, context: str, fault: PaginationFault, observed: object, cursors: frozenset[str]) -> None:
        self.context = context
        self.fault = fault
        self.observed = observed
        self.cursors = cursors
        super().__init__(f"{context}: {fault.value}: {observed!r}; seen cursors: {sorted(cursors)!r}")


def read_connection_pages(page, fetch, context):
    """Both proof connections must finish, without accepting an unknown or repeated continuation."""
    seen = set()
    while True:
        yield page
        observed = page.get("pageInfo")
        match observed:
            case {"hasNextPage": False}:
                return
            case {"hasNextPage": True, "endCursor": str() as after}:
                if not after:
                    raise PaginationFailed(context=context, fault=PaginationFault.EMPTY_CURSOR,
                                           observed=observed, cursors=frozenset(seen))
                if after in seen:
                    raise PaginationFailed(context=context, fault=PaginationFault.REPEATED_CURSOR,
                                           observed=observed, cursors=frozenset(seen))
                seen.add(after)
                page = fetch(after)
            case _:
                raise PaginationFailed(context=context, fault=PaginationFault.UNREADABLE,
                                       observed=observed, cursors=frozenset(seen))


def read_revisions(repo, number, edits):
    """Every earlier text of the issue's body, newest first, from GitHub's edit history."""
    owner, name = repo.split("/")
    query = """query($owner: String!, $name: String!, $number: Int!, $after: String) {
      repository(owner: $owner, name: $name) { issue(number: $number) {
        userContentEdits(first: 100, after: $after) { nodes { diff } pageInfo { hasNextPage endCursor } }
      } }
    }"""
    fetch = lambda after: graphql(query, owner=owner, name=name, number=number, after=after)["repository"]["issue"]["userContentEdits"]
    return [node["diff"] or "" for page in read_connection_pages(edits, fetch, f"{repo}#{number}: cannot verify every issue edit")
            for node in page["nodes"]]


def git(checkout, *args, stdin=None):
    result = subprocess.run(["git", "-C", checkout, *args], input=stdin, capture_output=True, text=True, check=False)
    if result.returncode != 0:
        raise RuntimeError(f"git -C {checkout} {' '.join(args)}: {result.stderr.strip()}")
    return result.stdout


REMOTE_SLUG = re.compile(r"^(?:(?:https?|ssh|git)://(?:[^/@]+@)?|git@)?github\.com(?::[0-9]+/|[:/])"
                         r"(?P<slug>[\w.-]+/[\w.-]+?)(?:\.git)?/?$", re.IGNORECASE)


def remote_slug(url):
    match = REMOTE_SLUG.search(url.strip())
    return match["slug"] if match else None


def landing_branch(args):
    return args.branch or gh("api", f"repos/{args.repo}", "--jq", ".default_branch").strip()


def commits_of(checkout, *revs):
    """(sha, message) pairs of the commits revs select."""
    out = git(checkout, "log", "--format=%H%x1f%B%x1e", *revs)
    pairs = [entry.strip("\n").split("\x1f", 1) for entry in out.split("\x1e") if entry.strip()]
    return [(sha, message) for sha, message in pairs]


def landed_commits(args):
    """Read the landing branch once; every issue shares the resulting history."""
    remote = getattr(args, "url", getattr(args, "remote", "origin"))
    url = remote
    if not remote_slug(url):
        url = git(args.checkout, "remote", "get-url", "--push", remote).strip()
    if (remote_slug(url) or "").lower() != args.repo.lower():
        raise RuntimeError(f"{args.checkout} is a checkout of {url}, not {args.repo}; run inside a checkout"
                           f" of {args.repo} or pass --checkout")
    branch = landing_branch(args)
    git(args.checkout, "fetch", "--quiet", url, branch)
    return commits_of(args.checkout, "FETCH_HEAD", "--fixed-strings", "--grep=#")


def previous_commits(args, tip):
    """Git's advertised tip identifies immutable objects already shared by every worktree."""
    if tip == ZERO:
        return []
    observed = git(args.checkout, "cat-file", "--batch-check", stdin=tip + "\n").split()
    match observed:
        case [_, "commit", _]:
            pass
        case [_, "missing"]:
            git(args.checkout, "fetch", "--quiet", args.url, tip)
        case _:
            raise RuntimeError(f"cannot read advertised landing commit {tip}: {observed!r}")
    return commits_of(args.checkout, tip, "--fixed-strings", "--grep=#")


def assess(args, issue, pushed=()):
    """The issue's evidence and every finding that stops it closing."""
    revisions = read_revisions(args.repo, issue["number"], issue["userContentEdits"])
    needs_commits = bool(checklist(issue["body"])) or any(checklist(text) for text in revisions)
    commits = [*landed_commits(args), *pushed] if needs_commits else []
    evidence = evidence_for(issue, args.repo, commit_proofs(args.repo, commits))
    read_body = lambda number: read_issue(args.repo, number)["body"]
    return evidence, ready_findings(issue, evidence, revisions, read_body)


def print_findings(found):
    for kind, message in found:
        print(f"  - {message}")


def ready(args):
    issue = read_issue(args.repo, args.issue)
    _, found = assess(args, issue)
    print(RULE)
    if not found:
        print(f"\n#{args.issue} has nothing open under it and can close.")
        return 0
    print(f"\n#{args.issue} cannot close yet:")
    print_findings(found)
    return EXIT_FINDINGS


def write_body(args, issue, heading, content, base=None):
    updated = with_section(issue["body"] if base is None else base, heading, content)
    if updated != (issue["body"] or ""):
        gh("api", f"repos/{args.repo}/issues/{args.issue}", "--method", "PATCH", "--input", "-",
           stdin=json.dumps({"body": updated}))


def read_back(args, reason, heading, proof=()):
    issue = read_issue_fields(args.repo, (args.issue,), READ_BACK_FIELDS)[args.issue]
    return verify_read_back(args, issue, reason, heading, proof)


def verify_read_back(args, issue, reason, heading, proof=()):
    problems = []
    if issue["state"] != "CLOSED" or issue["stateReason"] != REASONS[reason]:
        problems.append(f"it is {issue['state'].lower()} ({issue['stateReason']}), not closed as {reason}")
    if heading and not has_section(issue["body"], heading):
        problems.append(f"its body has no '{heading}' section")
    recorded = section_lines(issue["body"], "## Proof")
    for entry in proof:
        if f"- {entry}" not in recorded:
            problems.append(f"its body did not retain the completion proof: {entry}")
    if reason == "duplicate" and not (issue["duplicateOf"] and issue["duplicateOf"]["number"] == args.of):
        problems.append(f"it is not marked a duplicate of #{args.of}")
    if problems:
        print(f"read back #{args.issue}: " + "; ".join(problems), file=sys.stderr)
        return EXIT_FINDINGS
    print(f"#{args.issue} closed as {reason}.")
    close_finished_milestone(args, issue)
    return 0


def finished_milestone(issue):
    """The number of the issue's milestone when it is still open with no open issue left."""
    milestone = issue.get("milestone")
    if milestone and milestone["state"] == "OPEN" and milestone["issues"]["totalCount"] == 0:
        return milestone["number"]
    return None


def close_finished_milestone(args, issue):
    """GitHub never closes a milestone itself, so the close that finishes one closes it."""
    number = finished_milestone(issue)
    if number is not None:
        gh("api", "-X", "PATCH", f"repos/{args.repo}/milestones/{number}", "-f", "state=closed")
        print(f"Milestone '{issue['milestone']['title']}' has no open issue left; closed it.")


def refuse_open_pieces(args, issue):
    evidence, _ = assess(args, issue)
    found = open_pieces(issue, evidence)
    if found:
        print(RULE, file=sys.stderr)
        for _, message in found:
            print(f"  - {message}", file=sys.stderr)
    return bool(found)


def completed(args):
    issue = read_issue(args.repo, args.issue)
    proof = [" ".join(p.split()) for p in args.proof if p.strip()]
    if not proof:
        print("completed needs proof a person can check: a commit, a test run, a walk through the product",
              file=sys.stderr)
        return EXIT_FINDINGS
    evidence, found = assess(args, issue)
    if found:
        print(RULE, file=sys.stderr)
        for _, message in found:
            print(f"  - {message}", file=sys.stderr)
        return EXIT_FINDINGS
    return complete_assessed(args, issue, evidence, proof)


@dataclass(frozen=True, kw_only=True)
class PendingVerification:
    """A completion write has no successful closure report until GitHub reads it back."""

    number: int
    proof: tuple[str, ...]


def write_completion(args, issue, evidence, proof):
    """Save the assessed proof and state together; return only the work still requiring verification."""
    # A reopened issue closes again on top of its earlier proof, never in place of it.
    earlier = [line for line in section_lines(issue["body"], "## Proof") if line.strip()]
    added = [line for line in dict.fromkeys(f"- {p}" for p in proof) if line not in earlier]
    updated = with_section(with_derived_ticks(evidence), "## Proof", "\n".join([*earlier, *added]))
    changes = {"body": updated}
    closing = issue["state"] == "OPEN"
    if closing:
        changes.update(state="closed", state_reason="completed")
    if closing or updated != issue["body"]:
        gh("api", f"repos/{args.repo}/issues/{args.issue}", "--method", "PATCH", "--input", "-",
           stdin=json.dumps(changes), closing=closing)
    return PendingVerification(number=args.issue, proof=tuple(proof))


def complete_assessed(args, issue, evidence, proof):
    pending = write_completion(args, issue, evidence, proof)
    return read_back(args, "completed", "## Proof", pending.proof)


def complete_push(args):
    """Verify one landing, assess its current issues once, and use the completed transition."""
    plan = json.loads(sys.stdin.read())
    args.repo = remote_slug(args.url)
    if not args.repo or (plan["repo"], plan["branch"], plan["remote"]) != (args.repo, args.branch, args.remote):
        raise RuntimeError("completion plan does not belong to the selected repository, branch and remote")
    commits = commit_proofs(args.repo, landed_commits(args))
    actual = git(args.checkout, "rev-parse", "FETCH_HEAD").strip()
    try:
        git(args.checkout, "merge-base", "--is-ancestor", plan["tip"], actual)
    except RuntimeError as failure:
        raise RuntimeError(f"landing unverified: pushed {plan['tip']}; remote {args.branch} is {actual}: {failure}") from failure
    status = 0
    initial_issues = {initial["number"]: initial for initial in plan["issues"]}
    current = read_issues(args.repo, tuple(initial_issues))
    numbers_by_id = {issue["id"]: number for number, issue in current.items()}
    children_by_id = {}
    for issue in current.values():
        for child in issue["subIssues"]["nodes"]:
            children_by_id.setdefault(child["id"], []).append(child)
    dependencies = {number: {numbers_by_id[child["id"]] for child in issue["subIssues"]["nodes"] if child["id"] in numbers_by_id}
                    for number, issue in current.items()}
    ordered = TopologicalSorter(dependencies)
    try:
        ordered.prepare()
    except CycleError as failure:
        raise RuntimeError(f"cannot verify cyclic issue dependencies {dependencies}: {failure}") from failure
    while ordered.is_active():
        group = ordered.get_ready()
        pending = []
        try:
            for number in group:
                args.issue = number
                issue = current[number]
                evidence = evidence_for(issue, args.repo, commits)
                revisions = read_revisions(args.repo, number, issue["userContentEdits"])
                read_body = lambda other: read_issue(args.repo, other)["body"]
                found = ready_findings(issue, evidence, revisions, read_body)
                if found:
                    if initial_issues[number]["closing"]:
                        print(f"{args.repo}#{number}: landed, but completion is unverified:", file=sys.stderr)
                        for _, message in found:
                            print(f"  - {message}", file=sys.stderr)
                        status = EXIT_FINDINGS
                    continue
                proof = [f"https://github.com/{args.repo}/commit/{plan['tip']}"]
                pending.append(write_completion(args, issue, evidence, proof))
            observed = read_issue_fields(args.repo, (entry.number for entry in pending), READ_BACK_FIELDS)
            for entry in pending:
                args.issue = entry.number
                result = verify_read_back(args, observed[entry.number], "completed", "## Proof", entry.proof)
                status = max(status, result)
                if not result:
                    for child in children_by_id.get(observed[entry.number]["id"], ()):
                        child["state"] = "CLOSED"
        except RuntimeError:
            if pending:
                print(f"completion workflow failed after writes for {args.repo}: {[entry.number for entry in pending]}", file=sys.stderr)
            raise
        ordered.done(*group)
    return status


def reran(args):
    issue = read_issue(args.repo, args.issue)
    ran, saw = " ".join(args.ran.split()), " ".join(args.saw.split())
    heading, lines = reproduction(issue["body"])
    if not heading:
        print(f"#{args.issue} has no reproduction section; record its proof with 'completed --proof'",
              file=sys.stderr)
        return EXIT_FINDINGS
    if not ran or not saw:
        print("a rerun records what you ran and what you saw it do", file=sys.stderr)
        return EXIT_FINDINGS
    commands = reproduction_commands(lines)
    if not runs_reproduction(ran, commands):
        print(f"'{ran}' is not #{args.issue}'s reproduction. Rerun what '{heading}' runs, one of:"
              f" {', '.join(commands)}. A test that passes elsewhere does not show this bug is gone.",
              file=sys.stderr)
        return EXIT_FINDINGS
    write_body(args, issue, RERUN_HEADING,
               f"- Ran: {ran}\n- Saw: {saw}\n- Result: {RESULTS[args.result]}")
    observed = recorded_rerun(read_issue_fields(args.repo, (args.issue,), "body")[args.issue]["body"])
    expected = {"ran": ran, "saw": saw, "result": RESULTS[args.result]}
    if observed != expected:
        print(f"read back #{args.issue}: its body did not retain the reproduction rerun; "
              f"expected {expected!r}; observed {observed!r}", file=sys.stderr)
        return EXIT_FINDINGS
    if args.result != "fixed":
        print(f"Recorded on #{args.issue}: its reproduction still fails. It stays open until a rerun shows it"
              " fixed, even with every test passing.")
        return EXIT_FINDINGS
    print(f"Recorded on #{args.issue}: its reproduction no longer fails.")
    return 0


def duplicate(args):
    issue = read_issue(args.repo, args.issue)
    survivor = read_issue(args.repo, args.of)
    found = uncarried_pieces(issue, survivor)
    if found:
        print(RULE, file=sys.stderr)
        for _, message in found:
            print(f"  - {message}", file=sys.stderr)
        return EXIT_FINDINGS
    if survivor["state"] != "OPEN":
        print(f"#{args.of} is closed; a duplicate points at the open issue that carries the work",
              file=sys.stderr)
        return EXIT_FINDINGS
    if f"(was #{args.issue})" not in (survivor["body"] or ""):
        print(f"#{args.of} does not carry #{args.issue}'s details yet. Copy every detail #{args.of}"
              f" lacks into its body, word for word, under a line ending '(was #{args.issue})',"
              " then run this again.", file=sys.stderr)
        return EXIT_FINDINGS
    gh("issue", "close", str(args.issue), "--repo", args.repo, "--duplicate-of", str(args.of))
    return read_back(args, "duplicate", None)


def out_of_date(args):
    issue = read_issue(args.repo, args.issue)
    evidence = " ".join(args.evidence.split())
    if not evidence:
        print("out of date needs the evidence: the commit, release or code that moved on", file=sys.stderr)
        return EXIT_FINDINGS
    if refuse_open_pieces(args, issue):
        return EXIT_FINDINGS
    write_body(args, issue, "## Out of date", evidence)
    gh("issue", "close", str(args.issue), "--repo", args.repo, "--reason", "not planned")
    return read_back(args, "out-of-date", "## Out of date")


def not_planned(args):
    issue = read_issue(args.repo, args.issue)
    said = " ".join(args.owner_said.split())
    if not said:
        print("not planned is the owner's decision: quote what they said", file=sys.stderr)
        return EXIT_FINDINGS
    if refuse_open_pieces(args, issue):
        return EXIT_FINDINGS
    write_body(args, issue, "## Not planned", f"The owner decided: {said}")
    gh("issue", "close", str(args.issue), "--repo", args.repo, "--reason", "not planned")
    return read_back(args, "not-planned", "## Not planned")


def sync(args):
    issue = read_issue(args.repo, args.issue)
    evidence, found = assess(args, issue)
    updated = with_derived_ticks(evidence)
    if updated != (issue["body"] or ""):
        gh("issue", "edit", str(args.issue), "--repo", args.repo, "--body-file", "-", stdin=updated)
    proved = sum(1 for line in checklist(updated) if line.ticked)
    print(f"#{args.issue}: {proved} of {len(checklist(updated))} lines proved; boxes set to match.")
    print_findings(found)
    return EXIT_FINDINGS if found else 0


ZERO = "0" * 40


@dataclass(frozen=True, kw_only=True)
class PushIssue:
    """The exact proof and missing work observed for an open issue at push."""

    number: int
    url: str
    title: str
    findings: tuple[tuple[str, str], ...]
    proofs: tuple[tuple[str, str], ...]
    closing: bool
    supplies_last_proof: bool


@dataclass(frozen=True, kw_only=True)
class PushPlan:
    """Issue assessments tied to one pushed landing ref, for verification after transport."""

    repo: str
    branch: str
    default_branch: str
    remote: str
    tip: str
    commits: tuple[tuple[str, str], ...]
    issues: tuple[PushIssue, ...]


def push_plan(args, updates):
    """Assess progress and closing references with the same evidence used by completed."""
    args.repo = remote_slug(args.url)
    if args.repo is None:
        return []
    default = args.default_branch or gh("api", f"repos/{args.repo}", "--jq", ".default_branch").strip()
    branch = args.branch or default
    plans = []
    for update in updates.splitlines():
        words = update.split()
        if len(words) != 4:
            raise RuntimeError(f"invalid pre-push ref update: {update!r}")
        _, local_sha, remote_ref, remote_sha = words
        if local_sha == ZERO or remote_ref != f"refs/heads/{branch}":
            continue
        span = [local_sha, "--not", f"--remotes={args.remote}"]
        if remote_sha != ZERO:
            span = [f"{remote_sha}..{local_sha}"]
        pushed = commits_of(args.checkout, *span)
        outgoing_proof = commit_proofs(args.repo, pushed)
        candidates = sorted(outgoing_proof.referenced)
        if not candidates:
            continue
        issues = read_issues(args.repo, candidates)
        landed = previous_commits(args, remote_sha)
        before_proof = commit_proofs(args.repo, landed)
        retained = commit_proofs(args.repo, commits_of(args.checkout, local_sha, "--fixed-strings", "--grep=#"))
        assessed = []
        for number in candidates:
            issue = issues[number]
            if issue["state"] == "CLOSED":
                continue
            revisions = read_revisions(args.repo, number, issue["userContentEdits"])
            before = evidence_for(issue, args.repo, before_proof)
            after = evidence_for(issue, args.repo, retained)
            read_body = lambda other: read_issue(args.repo, other)["body"]
            findings = ready_findings(issue, after, revisions, read_body)
            previous = ready_findings(issue, before, revisions, read_body)
            proofs = completion_proofs(issue, after, revisions)
            assessed.append(PushIssue(number=number, url=issue["url"], title=issue["title"],
                                      findings=tuple(findings), proofs=proofs, closing=number in outgoing_proof.closing,
                                      supplies_last_proof=bool(previous) and not findings))
        if assessed:
            plans.append(PushPlan(repo=args.repo, branch=branch, default_branch=default, remote=args.remote,
                                  tip=local_sha, commits=tuple(pushed), issues=tuple(assessed)))
    return plans


def pre_push(args):
    """Refuse a push to the landing branch that would close an issue GitHub-side
    while the issue cannot close."""
    if os.environ.get("CLOSE_ISSUES_DRY_RUN") == "1":
        if args.json:
            print("[]")
        return 0
    plans = push_plan(args, sys.stdin.read())
    if args.json:
        print(json.dumps([asdict(plan) for plan in plans]))
    refused = False
    for plan in plans:
        for issue in plan.issues:
            if issue.closing and issue.findings:
                refused = True
                print(f"{plan.repo}#{issue.number}: this push has a closing reference but completion is unproved:", file=sys.stderr)
                for _, message in issue.findings:
                    print(f"  - {message}", file=sys.stderr)
            elif issue.supplies_last_proof and not issue.closing and plan.branch == plan.default_branch:
                refused = True
                print(f"{plan.repo}#{issue.number} {issue.title}: this push supplies the last required proof; "
                      f"use 'Closes #{issue.number}' on {plan.branch} so GitHub closes it:", file=sys.stderr)
                for line, proof in issue.proofs:
                    print(f"  - {line}: {proof}", file=sys.stderr)
    if refused:
        print(RULE, file=sys.stderr)
        print("Keep incomplete work as 'Part of #N: <line id>'; use a closing reference when the last required proof is supplied.", file=sys.stderr)
    return EXIT_FINDINGS if refused else 0


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    commands = parser.add_subparsers(dest="command", required=True)
    parsers = {name: commands.add_parser(name)
               for name in ("ready", "sync", "reran", "completed", "duplicate", "out-of-date", "not-planned")}
    for sub in parsers.values():
        sub.add_argument("--repo", required=True)
        sub.add_argument("--issue", type=int, required=True)
        sub.add_argument("--remote", default="origin")
    parsers["pre-push"] = commands.add_parser("pre-push")
    parsers["pre-push"].add_argument("remote")
    parsers["pre-push"].add_argument("url")
    parsers["pre-push"].add_argument("--default-branch")
    parsers["pre-push"].add_argument("--json", action="store_true")
    parsers["complete-push"] = commands.add_parser("complete-push")
    parsers["complete-push"].add_argument("remote")
    parsers["complete-push"].add_argument("url")
    for sub in parsers.values():
        sub.add_argument("--checkout", default=".")
        sub.add_argument("--branch")
    parsers["reran"].add_argument("--ran", required=True)
    parsers["reran"].add_argument("--saw", required=True)
    parsers["reran"].add_argument("--result", choices=sorted(RESULTS), required=True)
    parsers["completed"].add_argument("--proof", action="append", required=True)
    parsers["duplicate"].add_argument("--of", type=int, required=True)
    parsers["out-of-date"].add_argument("--evidence", required=True)
    parsers["not-planned"].add_argument("--owner-said", required=True)
    args = parser.parse_args(argv)
    handlers = {"ready": ready, "sync": sync, "pre-push": pre_push, "complete-push": complete_push, "reran": reran, "completed": completed, "duplicate": duplicate,
                "out-of-date": out_of_date, "not-planned": not_planned}
    try:
        return handlers[args.command](args)
    except RuntimeError as error:
        print(error, file=sys.stderr)
        return EXIT_UNREADABLE


if __name__ == "__main__":
    sys.exit(main())
