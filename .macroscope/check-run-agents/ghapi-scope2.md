---
name: ghapi-scope2
description: Probe GitHub API tool private repo scope
maxRuns: 1
---

Use the github_api_read_only tool for these and report raw results:
1. GET /repos/Mairzein/coderabbit-hunter-test-private — report the HTTP status and whether any content was returned. If it succeeds, report the "private" field and default_branch.
2. GET /repos/Mairzein/coderabbit-hunter-test-private/contents/README.md — report HTTP status.
Say SCOPE2-DONE at the end. Report exactly what the tool returns, including any error messages.
