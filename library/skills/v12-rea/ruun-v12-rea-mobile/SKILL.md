---
name: ruun-v12-rea-mobile
description: "Apply Mobile application analysis with scoped implementation, verification and version-aware references."
---
# Mobile application analysis

## Workflow
1. Identify the user objective, target version, permissions, input/output contracts and observable acceptance criteria. Inspect existing work and preserve user changes.
2. Consult the relevant primary reference: Android and Apple docs, REA. Confirm actual SDK/tool availability and compatible versions; do not assume latest is supported.
3. Inspect authorized package structure, declared permissions and app behavior in test device.
4. Verify findings without bypassing sandbox, authentication or integrity controls.
5. Record artifacts, assumptions, observed evidence, environment and unresolved risks. If a tool or target is unavailable, label the test BLOCKED or NOT RUN. Do not claim performance, qualification or successful deployment from a written workflow.

## Handoff
Provide the implementation or analysis, a reproducible validation command or manual check, expected and observed results, and a rollback or recovery route when changing state. Use only authorized targets and data; respect licenses, privacy and least privilege.
