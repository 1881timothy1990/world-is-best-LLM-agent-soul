---
name: ruun-v10-mutation-analysis
description: "Mutation test analysis: use for Mutation score and gaps and evidence-based quality checks."
---

# Mutation test analysis

## Inputs
Task scope, acceptance criteria, version/environment, applicable evidence and permissions.

## Workflow
1. Inspect actual inputs and establish baseline; record unknowns.
2. Introduce controlled mutants in disposable copies; measure killed, survived and equivalent mutants.
3. Produce Mutation score and gaps.
4. Verify: Surviving non-equivalent mutants yield tests or justification.
5. Record result, evidence location, limitations and remediation.

## Stop and report
Do not claim PASS without executed evidence; report FAIL, BLOCKED or NOT RUN as appropriate. Preserve user files, confidentiality and authorization. Use isolated fixtures for risky changes.
