---
name: ruun-v10-consumer-contract
description: "Consumer contract tests: use for Contract fixtures and evidence-based quality checks."
---

# Consumer contract tests

## Inputs
Task scope, acceptance criteria, version/environment, applicable evidence and permissions.

## Workflow
1. Inspect actual inputs and establish baseline; record unknowns.
2. Capture consumer expectations; verify provider against versioned schema and compatibility.
3. Produce Contract fixtures.
4. Verify: Breaking schema changes fail verification.
5. Record result, evidence location, limitations and remediation.

## Stop and report
Do not claim PASS without executed evidence; report FAIL, BLOCKED or NOT RUN as appropriate. Preserve user files, confidentiality and authorization. Use isolated fixtures for risky changes.
