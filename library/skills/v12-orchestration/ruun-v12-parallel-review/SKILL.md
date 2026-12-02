---
name: ruun-v12-parallel-review
description: "Apply Independent review and synthesis with scoped implementation, verification and version-aware references."
---
# Independent review and synthesis

## Workflow
1. Identify the user objective, target version, permissions, input/output contracts and observable acceptance criteria. Inspect existing work and preserve user changes.
2. Consult the relevant primary reference: local planner. Confirm actual SDK/tool availability and compatible versions; do not assume latest is supported.
3. Separate reviewer inputs, evidence and decision ownership; reconcile conflicts.
4. Require each review to identify observable issue and independent check.
5. Record artifacts, assumptions, observed evidence, environment and unresolved risks. If a tool or target is unavailable, label the test BLOCKED or NOT RUN. Do not claim performance, qualification or successful deployment from a written workflow.

## Handoff
Provide the implementation or analysis, a reproducible validation command or manual check, expected and observed results, and a rollback or recovery route when changing state. Use only authorized targets and data; respect licenses, privacy and least privilege.
