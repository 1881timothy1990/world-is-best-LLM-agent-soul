---
name: ruun-v12-endpoint
description: "Apply Endpoint management with scoped implementation, verification and version-aware references."
---
# Endpoint management

## Workflow
1. Identify the user objective, target version, permissions, input/output contracts and observable acceptance criteria. Inspect existing work and preserve user changes.
2. Consult the relevant primary reference: Microsoft Intune docs. Confirm actual SDK/tool availability and compatible versions; do not assume latest is supported.
3. Define enrollment, compliance, update rings and rollback.
4. Pilot policy with test devices; check access and recovery.
5. Record artifacts, assumptions, observed evidence, environment and unresolved risks. If a tool or target is unavailable, label the test BLOCKED or NOT RUN. Do not claim performance, qualification or successful deployment from a written workflow.

## Handoff
Provide the implementation or analysis, a reproducible validation command or manual check, expected and observed results, and a rollback or recovery route when changing state. Use only authorized targets and data; respect licenses, privacy and least privilege.
