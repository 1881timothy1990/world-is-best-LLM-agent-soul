---
name: ruun-v10-powershell-pester
description: "PowerShell Pester QA: use for Pester suite and logs and evidence-based quality checks."
---

# PowerShell Pester QA

## Inputs
Task scope, acceptance criteria, version/environment, applicable evidence and permissions.

## Workflow
1. Inspect actual inputs and establish baseline; record unknowns.
2. Mock registry, services and network; test dry-run, idempotency, errors and rollback; test actual Windows separately.
3. Produce Pester suite and logs.
4. Verify: No host mutation in mock tests; rollback restores fixture.
5. Record result, evidence location, limitations and remediation.

## Stop and report
Do not claim PASS without executed evidence; report FAIL, BLOCKED or NOT RUN as appropriate. Preserve user files, confidentiality and authorization. Use isolated fixtures for risky changes.
