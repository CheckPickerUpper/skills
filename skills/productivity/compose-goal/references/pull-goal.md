# Pull Goal

Use this branch when the user provides a `/goal` directive pointing to a local
goal file, or asks to read and run an existing goal file.

## 1. Read the goal file

Read the exact local file path named in the prompt. If the file is missing or
unreadable, surface the exact path and error and stop.

## 2. Refresh live references

If the goal lists live requirement files, IDs, or GitHub issues, read each live
source again before changing files. The goal file is not a frozen copy of
requirement bodies. If a source changed so it conflicts with the goal's
outcome, boundaries, or verification contract, report the reference and
conflict before writing.

## 3. Continue or stop

If the current message is a `/goal` directive or asks you to complete or run
the goal, follow it exactly. Preserve its human outcome, execution settings
(subagent limit and upfront approvals), live references, real-behavior proof,
and hard-blocker contract.

Otherwise reply with one line confirming the file path was read. Do not
summarize the goal body unless explicitly asked.
