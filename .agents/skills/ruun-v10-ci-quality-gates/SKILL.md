---
name: ruun-v10-ci-quality-gates
description: "CI quality gates: use for CI configuration and gate results and evidence-based quality checks."
---

# CI quality gates

## Inputs
Task scope, acceptance criteria, version/environment, applicable evidence and permissions.

## Workflow
1. Inspect actual inputs and establish baseline; record unknowns.
2. Pin dependencies; execute lint, tests, static checks and packaging in reproducible pipeline; archive logs.
3. Produce CI configuration and gate results.
4. Verify: Failure returns nonzero; no silent skipped gate.
5. Record result, evidence location, limitations and remediation.

## Stop and report
Do not claim PASS without executed evidence; report FAIL, BLOCKED or NOT RUN as appropriate. Preserve user files, confidentiality and authorization. Use isolated fixtures for risky changes.
