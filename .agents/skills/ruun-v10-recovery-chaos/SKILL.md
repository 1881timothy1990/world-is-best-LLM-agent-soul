---
name: ruun-v10-recovery-chaos
description: "Recovery and fault injection: use for Recovery results and evidence-based quality checks."
---

# Recovery and fault injection

## Inputs
Task scope, acceptance criteria, version/environment, applicable evidence and permissions.

## Workflow
1. Inspect actual inputs and establish baseline; record unknowns.
2. In isolated environment inject bounded dependency faults, network failures and restart scenarios.
3. Produce Recovery results.
4. Verify: Data integrity, RTO and RPO meet declared targets.
5. Record result, evidence location, limitations and remediation.

## Stop and report
Do not claim PASS without executed evidence; report FAIL, BLOCKED or NOT RUN as appropriate. Preserve user files, confidentiality and authorization. Use isolated fixtures for risky changes.
