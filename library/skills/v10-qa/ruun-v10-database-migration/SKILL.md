---
name: ruun-v10-database-migration
description: "Migration testing: use for Migration evidence and evidence-based quality checks."
---

# Migration testing

## Inputs
Task scope, acceptance criteria, version/environment, applicable evidence and permissions.

## Workflow
1. Inspect actual inputs and establish baseline; record unknowns.
2. Test upgrade on representative copy, constraints, concurrency, data parity and rollback or forward recovery.
3. Produce Migration evidence.
4. Verify: No unexplained loss or duplicate records.
5. Record result, evidence location, limitations and remediation.

## Stop and report
Do not claim PASS without executed evidence; report FAIL, BLOCKED or NOT RUN as appropriate. Preserve user files, confidentiality and authorization. Use isolated fixtures for risky changes.
