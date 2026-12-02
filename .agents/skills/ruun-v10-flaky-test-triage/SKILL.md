---
name: ruun-v10-flaky-test-triage
description: "Flaky test diagnosis: use for Flake log and remediation and evidence-based quality checks."
---

# Flaky test diagnosis

## Inputs
Task scope, acceptance criteria, version/environment, applicable evidence and permissions.

## Workflow
1. Inspect actual inputs and establish baseline; record unknowns.
2. Repeat controlled runs, compare order, timing, seeds and shared state; quarantine with owner and deadline.
3. Produce Flake log and remediation.
4. Verify: Fix demonstrated across repeated runs; retries not counted as fix.
5. Record result, evidence location, limitations and remediation.

## Stop and report
Do not claim PASS without executed evidence; report FAIL, BLOCKED or NOT RUN as appropriate. Preserve user files, confidentiality and authorization. Use isolated fixtures for risky changes.
