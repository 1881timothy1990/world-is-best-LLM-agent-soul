---
name: ruun-v12-ci
description: "Apply CI/CD with scoped implementation, verification and version-aware references."
---
# CI/CD

## Workflow
1. Identify the user objective, target version, permissions, input/output contracts and observable acceptance criteria. Inspect existing work and preserve user changes.
2. Consult the relevant primary reference: GitHub Actions docs. Confirm actual SDK/tool availability and compatible versions; do not assume latest is supported.
3. Pin dependencies, minimize token permissions, require gates.
4. Test workflow locally where possible; verify CI runs separately.
5. Record artifacts, assumptions, observed evidence, environment and unresolved risks. If a tool or target is unavailable, label the test BLOCKED or NOT RUN. Do not claim performance, qualification or successful deployment from a written workflow.

## Handoff
Provide the implementation or analysis, a reproducible validation command or manual check, expected and observed results, and a rollback or recovery route when changing state. Use only authorized targets and data; respect licenses, privacy and least privilege.
