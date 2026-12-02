---
name: ruun-v10-risk-based-test-strategy
description: "Risk based QA strategy: use for Risk register, coverage matrix, test plan and evidence-based quality checks."
---

# Risk based QA strategy

## Inputs
Task scope, acceptance criteria, version/environment, applicable evidence and permissions.

## Workflow
1. Inspect actual inputs and establish baseline; record unknowns.
2. Map requirements to probability and impact; prioritize critical user journeys and failure modes.
3. Produce Risk register, coverage matrix, test plan.
4. Verify: Every critical risk has a test or explicit accepted residual risk.
5. Record result, evidence location, limitations and remediation.

## Stop and report
Do not claim PASS without executed evidence; report FAIL, BLOCKED or NOT RUN as appropriate. Preserve user files, confidentiality and authorization. Use isolated fixtures for risky changes.
