---
name: ruun-v10-unit-oracles
description: "Unit test oracles: use for Unit tests and run log and evidence-based quality checks."
---

# Unit test oracles

## Inputs
Task scope, acceptance criteria, version/environment, applicable evidence and permissions.

## Workflow
1. Inspect actual inputs and establish baseline; record unknowns.
2. Isolate deterministic units; assert observable outputs and invariants; include malformed and empty inputs.
3. Produce Unit tests and run log.
4. Verify: Intentional defect triggers at least one assertion.
5. Record result, evidence location, limitations and remediation.

## Stop and report
Do not claim PASS without executed evidence; report FAIL, BLOCKED or NOT RUN as appropriate. Preserve user files, confidentiality and authorization. Use isolated fixtures for risky changes.
