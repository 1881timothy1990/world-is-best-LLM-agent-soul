---
name: ruun-v10-release-go-no-go
description: "Release readiness gate: use for Go/no-go checklist and evidence-based quality checks."
---

# Release readiness gate

## Inputs
Task scope, acceptance criteria, version/environment, applicable evidence and permissions.

## Workflow
1. Inspect actual inputs and establish baseline; record unknowns.
2. Review evidence, critical defects, migration, rollback, monitoring and ownership.
3. Produce Go/no-go checklist.
4. Verify: Unverified critical gates block or require documented authorized exception.
5. Record result, evidence location, limitations and remediation.

## Stop and report
Do not claim PASS without executed evidence; report FAIL, BLOCKED or NOT RUN as appropriate. Preserve user files, confidentiality and authorization. Use isolated fixtures for risky changes.
