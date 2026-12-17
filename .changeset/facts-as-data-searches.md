---
"checkpickerupper-skills": major
---

**`facts-as-data`** finds its leads with three ripgrep searches instead of its `buried_facts.py` script.

The census runs three searches the skill writes out: names joined in a regex alternation, comparisons against literals joined by `||` or `or`, and literal lists of names. Runs of branches keyed by a literal are now read by hand with the other shapes no search shows. Each group's decision is one line in the issue body or decision log instead of a census file.

- Upgrade: calls to `scripts/buried_facts.py`, including `--record` and `--since`, stop working. Use the searches in the skill.
