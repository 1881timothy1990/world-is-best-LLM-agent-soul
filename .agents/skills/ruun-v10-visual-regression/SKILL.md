---
name: ruun-v10-visual-regression
description: "Visual regression testing: use for Approved diff report and evidence-based quality checks."
---

# Visual regression testing

## Inputs
Task scope, acceptance criteria, version/environment, applicable evidence and permissions.

## Workflow
1. Inspect actual inputs and establish baseline; record unknowns.
2. Capture stable baselines under pinned viewport, fonts and state; mask dynamic regions with reason.
3. Produce Approved diff report.
4. Verify: Unexpected changes reviewed; baseline updates explicit.
5. Record result, evidence location, limitations and remediation.

## Stop and report
Do not claim PASS without executed evidence; report FAIL, BLOCKED or NOT RUN as appropriate. Preserve user files, confidentiality and authorization. Use isolated fixtures for risky changes.
