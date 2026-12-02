---
name: ruun-v12-c-ownership
description: "Apply C memory and resource ownership with scoped implementation, verification and version-aware references."
---
# C memory and resource ownership

## Workflow
1. Identify the user objective, target version, permissions, input/output contracts and observable acceptance criteria. Inspect existing work and preserve user changes.
2. Consult the relevant primary reference: clang, GCC, C standard. Confirm actual SDK/tool availability and compatible versions; do not assume latest is supported.
3. Document allocation/free ownership and integer conversions; build with strict warnings and ASan/UBSan.
4. Test overflow, null, allocation failure and cleanup paths.
5. Record artifacts, assumptions, observed evidence, environment and unresolved risks. If a tool or target is unavailable, label the test BLOCKED or NOT RUN. Do not claim performance, qualification or successful deployment from a written workflow.

## Handoff
Provide the implementation or analysis, a reproducible validation command or manual check, expected and observed results, and a rollback or recovery route when changing state. Use only authorized targets and data; respect licenses, privacy and least privilege.
