---
name: ruun-v10-integration-isolation
description: "Integration testing: use for Integration suite and evidence-based quality checks."
---

# Integration testing

## Inputs
Task scope, acceptance criteria, version/environment, applicable evidence and permissions.

## Workflow
1. Inspect actual inputs and establish baseline; record unknowns.
2. Exercise real interface boundaries with isolated dependencies; control fixtures and cleanup.
3. Produce Integration suite.
4. Verify: Success and dependency failure are reproducible.
5. Record result, evidence location, limitations and remediation.

## Stop and report
Do not claim PASS without executed evidence; report FAIL, BLOCKED or NOT RUN as appropriate. Preserve user files, confidentiality and authorization. Use isolated fixtures for risky changes.
