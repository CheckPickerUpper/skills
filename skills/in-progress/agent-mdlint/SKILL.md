---
name: agent-mdlint
description: Review AGENTS.md changes for Markdown defects, duplicated or conflicting instructions, and unintended semantic drift. Use when editing or reviewing agent instruction files, especially large rewrites or diffs that remove existing rules.
metadata:
  when: "changing the agent instruction files"
  situation: Reviewing a change
---

# Agent MD Lint

Find structural defects and check that the change keeps the requested intent and every rule that still applies.

## Review the change

1. Establish the target file, the requested change and its source of authority. If the file is generated, find its owner and review the generated result without editing it as the source.
2. Read the complete before and after versions when available, and account for every removed or changed instruction in the diff. A shorter file is not better, and a deletion is not intentional just because new text covers the same topic.
3. Check Markdown structure: headings, lists, fences, blockquotes, frontmatter when used, blank lines, stray whitespace, duplicated passages, and text accidentally joined or detached from its intended section.
4. Check semantic integrity: duplicate statements with different meanings, contradictions, vague or untestable rules, lost scope qualifiers, altered permissions, and rules moved under a heading that changes their apparent scope.
5. For each material deletion or change, check whether the request authorized it and whether the requirement survives elsewhere in the authoritative instructions. Report unexplained losses; never silently restore, invent or broaden policy.
6. If edits are authorized, fix the canonical source, then reread the whole result and its diff for omissions, duplication and unrelated changes.

## Report

Lead with whether the file is ready to use. For each issue, cite the exact heading or text and its concrete effect, such as a removed rule, two conflicting statements, or a paragraph detached by malformed Markdown. Separate confirmed defects from suggestions. Without the diff, say semantic preservation could not be established and review the current file for internal defects only.

Do not turn a specific edit failure into a universal policy. Preserve the source document's existing intent unless the user asked to change it.
