---
name: ruun-v10-marketing-measurement
description: "Marketing measurement QA: use for Tracking validation report and evidence-based quality checks."
---

# Marketing measurement QA

## Inputs
Task scope, acceptance criteria, version/environment, applicable evidence and permissions.

## Workflow
1. Inspect actual inputs and establish baseline; record unknowns.
2. Validate event schema, consent, deduplication, attribution window and conversion counts against source records.
3. Produce Tracking validation report.
4. Verify: Synthetic conversions counted once; opt-out respected.
5. Record result, evidence location, limitations and remediation.

## Stop and report
Do not claim PASS without executed evidence; report FAIL, BLOCKED or NOT RUN as appropriate. Preserve user files, confidentiality and authorization. Use isolated fixtures for risky changes.
