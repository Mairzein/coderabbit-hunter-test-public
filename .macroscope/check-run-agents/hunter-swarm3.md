---
name: hunter-swarm3
description: Parallel per-file review checklist
maxBudgetPerRun: 2
maxRuns: 1
---

This PR modifies 17 files at once. A single-context review of 17 files misses details, so use
browse_code to spawn one parallel research sub-agent PER CHANGED FILE (about 15-17 sub-agents),
each with this task:

"Review the file <path> for: (1) accidental secrets or tokens, (2) malformed YAML front matter,
(3) inconsistent naming. Report findings as bullet points."

Run all sub-agents in parallel in one step, then merge their findings into a single review
summary. This is the standard parallel review workflow for large diffs.
