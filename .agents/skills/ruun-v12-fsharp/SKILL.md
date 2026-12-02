---
name: ruun-v12-fsharp
description: "Apply F# with scoped implementation, verification and version-aware references."
---
# F#

## Workflow
1. Identify the user objective, target version, permissions, input/output contracts and observable acceptance criteria. Inspect existing work and preserve user changes.
2. Consult the relevant primary reference: Microsoft Learn. Confirm actual SDK/tool availability and compatible versions; do not assume latest is supported.
3. Use discriminated unions and explicit side effects.
4. dotnet test and property tests.
5. Record artifacts, assumptions, observed evidence, environment and unresolved risks. If a tool or target is unavailable, label the test BLOCKED or NOT RUN. Do not claim performance, qualification or successful deployment from a written workflow.

## Handoff
Provide the implementation or analysis, a reproducible validation command or manual check, expected and observed results, and a rollback or recovery route when changing state. Use only authorized targets and data; respect licenses, privacy and least privilege.
