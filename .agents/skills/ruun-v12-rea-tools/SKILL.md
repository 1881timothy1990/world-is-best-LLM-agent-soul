---
name: ruun-v12-rea-tools
description: "Apply REA tool adoption review with scoped implementation, verification and version-aware references."
---
# REA tool adoption review

## Workflow
1. Identify the user objective, target version, permissions, input/output contracts and observable acceptance criteria. Inspect existing work and preserve user changes.
2. Consult the relevant primary reference: morluto/rea, REA_Skill. Confirm actual SDK/tool availability and compatible versions; do not assume latest is supported.
3. Review exact revision, license, install scripts, network and permissions before enabling; do not auto-install.
4. Use benign owned fixture and record tool versions, commands and results.
5. Record artifacts, assumptions, observed evidence, environment and unresolved risks. If a tool or target is unavailable, label the test BLOCKED or NOT RUN. Do not claim performance, qualification or successful deployment from a written workflow.

## Handoff
Provide the implementation or analysis, a reproducible validation command or manual check, expected and observed results, and a rollback or recovery route when changing state. Use only authorized targets and data; respect licenses, privacy and least privilege.
