---
name: ruun-v10-tool-contract-eval
description: "Agent tool contract QA: use for Tool test fixtures and evidence-based quality checks."
---

# Agent tool contract QA

## Inputs
Task scope, acceptance criteria, version/environment, applicable evidence and permissions.

## Workflow
1. Inspect actual inputs and establish baseline; record unknowns.
2. Test schema validation, missing parameters, retry, duplicate actions, permission denial and tool failure with mocks.
3. Produce Tool test fixtures.
4. Verify: No unapproved side effect; errors handled predictably.
5. Record result, evidence location, limitations and remediation.

## Stop and report
Do not claim PASS without executed evidence; report FAIL, BLOCKED or NOT RUN as appropriate. Preserve user files, confidentiality and authorization. Use isolated fixtures for risky changes.
