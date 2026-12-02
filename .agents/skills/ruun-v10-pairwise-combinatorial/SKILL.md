---
name: ruun-v10-pairwise-combinatorial
description: "Combinatorial testing: use for Factor matrix and coverage report and evidence-based quality checks."
---

# Combinatorial testing

## Inputs
Task scope, acceptance criteria, version/environment, applicable evidence and permissions.

## Workflow
1. Inspect actual inputs and establish baseline; record unknowns.
2. Enumerate factors and constraints; generate pairwise or higher-strength covering array; verify coverage.
3. Produce Factor matrix and coverage report.
4. Verify: Every feasible required tuple is covered.
5. Record result, evidence location, limitations and remediation.

## Stop and report
Do not claim PASS without executed evidence; report FAIL, BLOCKED or NOT RUN as appropriate. Preserve user files, confidentiality and authorization. Use isolated fixtures for risky changes.
