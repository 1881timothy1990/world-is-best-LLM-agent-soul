---
name: ruun-v10-state-transition
description: "State transition testing: use for State graph and transition tests and evidence-based quality checks."
---

# State transition testing

## Inputs
Task scope, acceptance criteria, version/environment, applicable evidence and permissions.

## Workflow
1. Inspect actual inputs and establish baseline; record unknowns.
2. Model states, transitions, guards and actions; include prohibited transitions and recovery.
3. Produce State graph and transition tests.
4. Verify: Cover legal edges and representative illegal edges.
5. Record result, evidence location, limitations and remediation.

## Stop and report
Do not claim PASS without executed evidence; report FAIL, BLOCKED or NOT RUN as appropriate. Preserve user files, confidentiality and authorization. Use isolated fixtures for risky changes.
