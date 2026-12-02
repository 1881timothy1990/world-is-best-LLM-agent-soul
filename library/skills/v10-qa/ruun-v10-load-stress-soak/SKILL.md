---
name: ruun-v10-load-stress-soak
description: "Load stress and soak testing: use for Load profile and metrics and evidence-based quality checks."
---

# Load stress and soak testing

## Inputs
Task scope, acceptance criteria, version/environment, applicable evidence and permissions.

## Workflow
1. Inspect actual inputs and establish baseline; record unknowns.
2. Define workload, ramp, target, resource caps; measure tail latency, errors and saturation over time.
3. Produce Load profile and metrics.
4. Verify: Compare against SLO and stop limits; avoid unapproved live loads.
5. Record result, evidence location, limitations and remediation.

## Stop and report
Do not claim PASS without executed evidence; report FAIL, BLOCKED or NOT RUN as appropriate. Preserve user files, confidentiality and authorization. Use isolated fixtures for risky changes.
