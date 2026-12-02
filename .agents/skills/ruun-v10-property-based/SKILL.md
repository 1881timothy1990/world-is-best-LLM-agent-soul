---
name: ruun-v10-property-based
description: "Property based test engineering: use for Properties and counterexamples and evidence-based quality checks."
---

# Property based test engineering

## Inputs
Task scope, acceptance criteria, version/environment, applicable evidence and permissions.

## Workflow
1. Inspect actual inputs and establish baseline; record unknowns.
2. Define invariants and generators; include extremes; save seed and minimized counterexample.
3. Produce Properties and counterexamples.
4. Verify: Reproduction using saved seed succeeds.
5. Record result, evidence location, limitations and remediation.

## Stop and report
Do not claim PASS without executed evidence; report FAIL, BLOCKED or NOT RUN as appropriate. Preserve user files, confidentiality and authorization. Use isolated fixtures for risky changes.
