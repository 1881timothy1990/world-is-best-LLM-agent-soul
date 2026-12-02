---
name: ruun-v10-fuzz-harness
description: "Authorized fuzz testing: use for Corpus and reproduction and evidence-based quality checks."
---

# Authorized fuzz testing

## Inputs
Task scope, acceptance criteria, version/environment, applicable evidence and permissions.

## Workflow
1. Inspect actual inputs and establish baseline; record unknowns.
2. Define bounded harness on authorized local target; seed valid input, cap resources and minimize crashes.
3. Produce Corpus and reproduction.
4. Verify: Crashes reproduced and triaged without testing third-party targets.
5. Record result, evidence location, limitations and remediation.

## Stop and report
Do not claim PASS without executed evidence; report FAIL, BLOCKED or NOT RUN as appropriate. Preserve user files, confidentiality and authorization. Use isolated fixtures for risky changes.
