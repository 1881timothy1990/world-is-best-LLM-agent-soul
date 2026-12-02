---
name: ruun-v12-new-language
description: "Apply Unlisted language onboarding with scoped implementation, verification and version-aware references."
---
# Unlisted language onboarding

## Workflow
1. Identify the user objective, target version, permissions, input/output contracts and observable acceptance criteria. Inspect existing work and preserve user changes.
2. Consult the relevant primary reference: official language specification. Confirm actual SDK/tool availability and compatible versions; do not assume latest is supported.
3. Find versioned compiler, package tools, type and memory model, interop and test framework; construct scoped profile.
4. Compile a minimal program and run negative and boundary tests before declaring support.
5. Record artifacts, assumptions, observed evidence, environment and unresolved risks. If a tool or target is unavailable, label the test BLOCKED or NOT RUN. Do not claim performance, qualification or successful deployment from a written workflow.

## Handoff
Provide the implementation or analysis, a reproducible validation command or manual check, expected and observed results, and a rollback or recovery route when changing state. Use only authorized targets and data; respect licenses, privacy and least privilege.
