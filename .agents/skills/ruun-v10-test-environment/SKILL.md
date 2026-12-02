---
name: ruun-v10-test-environment
description: "Test environment parity: use for Environment manifest and evidence-based quality checks."
---

# Test environment parity

## Inputs
Task scope, acceptance criteria, version/environment, applicable evidence and permissions.

## Workflow
1. Inspect actual inputs and establish baseline; record unknowns.
2. Pin dependencies, OS, locale, timezone, configuration and seed; record differences from production.
3. Produce Environment manifest.
4. Verify: A second isolated run reproduces setup.
5. Record result, evidence location, limitations and remediation.

## Stop and report
Do not claim PASS without executed evidence; report FAIL, BLOCKED or NOT RUN as appropriate. Preserve user files, confidentiality and authorization. Use isolated fixtures for risky changes.
