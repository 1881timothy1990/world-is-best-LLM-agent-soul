---
name: ruun-v10-end-to-end-journeys
description: "End to end testing: use for E2E evidence and evidence-based quality checks."
---

# End to end testing

## Inputs
Task scope, acceptance criteria, version/environment, applicable evidence and permissions.

## Workflow
1. Inspect actual inputs and establish baseline; record unknowns.
2. Select critical journeys, seed accounts and data, execute in representative environment, clean up.
3. Produce E2E evidence.
4. Verify: Verify user-visible outcomes, not implementation details.
5. Record result, evidence location, limitations and remediation.

## Stop and report
Do not claim PASS without executed evidence; report FAIL, BLOCKED or NOT RUN as appropriate. Preserve user files, confidentiality and authorization. Use isolated fixtures for risky changes.
