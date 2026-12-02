---
name: ruun-v10-regression-selection
description: "Regression test selection: use for Regression scope and result and evidence-based quality checks."
---

# Regression test selection

## Inputs
Task scope, acceptance criteria, version/environment, applicable evidence and permissions.

## Workflow
1. Inspect actual inputs and establish baseline; record unknowns.
2. Use change impact and historical defects; run targeted and critical suites before release.
3. Produce Regression scope and result.
4. Verify: Known defects remain covered; exclusions justified.
5. Record result, evidence location, limitations and remediation.

## Stop and report
Do not claim PASS without executed evidence; report FAIL, BLOCKED or NOT RUN as appropriate. Preserve user files, confidentiality and authorization. Use isolated fixtures for risky changes.
