# Audit plan format

`audit_issues.py plan` and `apply` read one plan file and any number of
verdict files, all JSON. Batch agents each write a verdict file; the plan file
holds what spans batches.

```json
{
  "milestone": "Launch",
  "new_causes": {
    "import-writer": {
      "title": "The import writes rows without the server's validation",
      "body": "## Outcome\n...\n\n## Done when\n\n- [ ] ...",
      "milestone": "Launch"
    }
  },
  "milestone_reasons": {
    "Launch": "each of the 12 venues has its own payment provider"
  },
  "verdicts": {
    "101": {"verdict": "cause", "reason": "the only issue about refunds"},
    "102": {"verdict": "slice", "cause": 101, "as": "checkbox", "line": "refunds: Refunds reach the original card"},
    "103": {"verdict": "slice", "cause": "import-writer", "as": "sub-issue",
            "because": "parallel", "detail": "a second agent builds the import screen"},
    "104": {"verdict": "duplicate", "of": 101},
    "105": {"verdict": "done", "proof": ["https://github.com/o/r/commit/abc123", "test_refund passes"]},
    "106": {"verdict": "wrong-premise", "title": "Import validates each row as the server does",
            "fix": "Validate in the shared writer instead of retrying rejected rows.", "under": "import-writer"},
    "107": {"verdict": "out-of-date", "evidence": "0.1.170 replaced the release this describes",
            "lines": {"csv-export": {"moved": 101, "id": "refund-csv"},
                      "Show the old totals screen": {"dropped": "0.1.170 removed that screen"}}},
    "108": {"verdict": "still-real", "evidence": "reproduced: the import drops row 40"},
    "109": {"verdict": "unsure", "check": "replay the June import against production",
            "impossible_because": "production data is not reachable from this machine"}
  }
}
```

A verdict file is just the `verdicts` object: `{"110": {...}, "111": {...}}`.
An issue with verdicts in two files is refused.

- **`milestone`**: an optional scope; only open issues in this milestone need verdicts.
- **`new_causes`**: causes no issue holds yet, keyed by a name the verdicts use. `apply` creates them first.
- **`milestone_reasons`**: why a milestone ends with more than 10 causes.
- **`cause` / `under` / `of`**: an issue number, or a `new_causes` key. It must stay open: a cause, still-real or unsure issue, or one outside the scope.

The `verdict` values:

- **`done`**: needs `proof` (a list), and `lines` while it has open lines. `apply` settles its `lines`, then runs `close_issue.py completed` with each proof.
- **`duplicate`**: needs `of`. `apply` copies its details into `of` under `(was #N)`, then runs `close_issue.py duplicate`.
- **`slice`, as `checkbox`**: needs `cause`, and `line` as `<id>: <text>` with the id new in the cause. `apply` adds `- [ ] <id>: <text> (was #N)` to the cause's `## Done when`, copies its details under `## Folded in`, then closes it as a duplicate of the cause.
- **`slice`, as `sub-issue`**: needs `cause`, `because` (`parallel`, `other-owner` or `outside-wait`) and `detail`. `apply` makes it a sub-issue of the cause.
- **`cause`**: needs `reason`. `apply` does nothing; it stays open at the top.
- **`wrong-premise`**: needs `title`, `fix` and `under`. `apply` retitles it, writes `## Proper fix`, and makes it a sub-issue of `under`.
- **`out-of-date`**: needs `evidence`, and `lines` while it has open lines. `apply` settles its `lines`, then runs `close_issue.py out-of-date` with the evidence.
- **`still-real`**: needs `evidence`. `apply` does nothing.
- **`unsure`**: needs `check` and `impossible_because`. `apply` does nothing; the page lists it.

A slice with open sub-issues stays a sub-issue, and an issue that closes may
not leave open sub-issues under it; `plan` refuses both.

A `done` or `out-of-date` issue closes only once every checklist line that
close-issues would call open (no landed commit, `## Proof` link or decision
proves it) has a fate in `lines`, keyed by the line's id, or by its text when
it has no id:

- **`{"moved": <cause>, "id": "<id>"}`**: the work carries on in `<cause>`, an issue number or `new_causes` key that stays open; `id` is new in that cause, and may be left out when the line already has an id. `apply` adds `- [ ] <id>: <text> (was #N)` to the cause's `## Done when` and records `- <key>: moved to #M`.
- **`{"dropped": "<reason>"}`**: the work is no longer wanted. `apply` records `- <key>: dropped, <reason>`.

`plan` refuses a missing fate, a fate for a line the issue does not have, a
move to a cause that does not stay open, and a moved id that is missing or
already in the cause. The page lists every fate. `apply` records each one
under the closing issue's `## Checklist changes`, removes the lines from its
body, then closes it; a rerun repeats none of these edits. A `duplicate` or
checkbox `slice` needs no `lines`: its whole body is copied into the issue it
joins.
