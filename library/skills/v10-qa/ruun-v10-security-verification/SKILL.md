---
name: ruun-v10-security-verification
description: "Defensive security QA: use for Security test report and evidence-based quality checks."
---

# Defensive security QA

## Inputs
Task scope, acceptance criteria, version/environment, applicable evidence and permissions.

## Workflow
1. Inspect actual inputs and establish baseline; record unknowns.
2. Map authorized threat model to negative access-control tests and dependency review; use sandbox.
3. Produce Security test report.
4. Verify: Unauthorized requests denied; secrets never included in logs.
5. Record result, evidence location, limitations and remediation.

## Stop and report
Do not claim PASS without executed evidence; report FAIL, BLOCKED or NOT RUN as appropriate. Preserve user files, confidentiality and authorization. Use isolated fixtures for risky changes.
