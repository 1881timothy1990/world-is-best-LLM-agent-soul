---
name: ruun-v10-test-data-privacy
description: "Test data governance: use for Fixture schema and privacy review and evidence-based quality checks."
---

# Test data governance

## Inputs
Task scope, acceptance criteria, version/environment, applicable evidence and permissions.

## Workflow
1. Inspect actual inputs and establish baseline; record unknowns.
2. Generate synthetic fixtures or authorized masked data; isolate secrets; define retention and cleanup.
3. Produce Fixture schema and privacy review.
4. Verify: No real secret or unapproved personal data in fixtures.
5. Record result, evidence location, limitations and remediation.

## Stop and report
Do not claim PASS without executed evidence; report FAIL, BLOCKED or NOT RUN as appropriate. Preserve user files, confidentiality and authorization. Use isolated fixtures for risky changes.
