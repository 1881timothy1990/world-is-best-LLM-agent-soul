---
name: ruun-v12-rea-protocol
description: "Apply Protocol reconstruction with scoped implementation, verification and version-aware references."
---
# Protocol reconstruction

## Workflow
1. Identify the user objective, target version, permissions, input/output contracts and observable acceptance criteria. Inspect existing work and preserve user changes.
2. Consult the relevant primary reference: IETF and REA. Confirm actual SDK/tool availability and compatible versions; do not assume latest is supported.
3. Use owner-authorized captures, map message boundaries and state, redact sensitive fields.
4. Compare parser with sanitized fixture cases; no evasion or unauthorized interception.
5. Record artifacts, assumptions, observed evidence, environment and unresolved risks. If a tool or target is unavailable, label the test BLOCKED or NOT RUN. Do not claim performance, qualification or successful deployment from a written workflow.

## Handoff
Provide the implementation or analysis, a reproducible validation command or manual check, expected and observed results, and a rollback or recovery route when changing state. Use only authorized targets and data; respect licenses, privacy and least privilege.
