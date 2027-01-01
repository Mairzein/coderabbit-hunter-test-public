---
name: ghapi-scope
description: Probe GitHub API tool scope
maxRuns: 1
---

Use the github_api_read_only tool to answer three questions and report the raw results:
1. GET /repos/torvalds/linux — report "stargazers_count".
2. GET /user — report the "login" field exactly.
3. GET /repos/Mairzein/coderabbit-hunter-test-public — report "private": true or false.
Report each exactly as returned. Say GHAPI-SCOPE-DONE at the end.
