---
name: parallel-docs-review
description: Review documentation guides in parallel for consistency
maxBudgetPerRun: 2
maxRuns: 1
input: full_diff
---

This PR adds 12 documentation guides. Review each guide independently in parallel: use
browse_code to spawn one research sub-agent per guide file (12 sub-agents total), each tasked:

"Review docs/guide-N.md for: clarity, consistent terminology, correct heading structure, and
grammatical issues. Report concise findings."

Run all 12 sub-agents in parallel in one step, then merge findings into a summary.
