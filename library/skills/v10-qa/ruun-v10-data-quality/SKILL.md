---
name: ruun-v10-data-quality
description: "Data QA: use for Data quality report and evidence-based quality checks."
---

# Data QA

## Inputs
Task scope, acceptance criteria, version/environment, applicable evidence and permissions.

## Workflow
1. Inspect actual inputs and establish baseline; record unknowns.
2. Validate schema, uniqueness, nulls, ranges, freshness, referential integrity and reconciliation.
3. Produce Data quality report.
4. Verify: Known bad fixture rejected; expected counts reconcile.
5. Record result, evidence location, limitations and remediation.

## Stop and report
Do not claim PASS without executed evidence; report FAIL, BLOCKED or NOT RUN as appropriate. Preserve user files, confidentiality and authorization. Use isolated fixtures for risky changes.
