---
name: ruun-v10-formal-specification
description: "Formal specification: use for Specification and proof status and evidence-based quality checks."
---

# Formal specification

## Inputs
Task scope, acceptance criteria, version/environment, applicable evidence and permissions.

## Workflow
1. Inspect actual inputs and establish baseline; record unknowns.
2. Define states, transitions, pre/postconditions and invariants; use model checker or proof where warranted.
3. Produce Specification and proof status.
4. Verify: Counterexample documented; unproved property not called proven.
5. Record result, evidence location, limitations and remediation.

## Stop and report
Do not claim PASS without executed evidence; report FAIL, BLOCKED or NOT RUN as appropriate. Preserve user files, confidentiality and authorization. Use isolated fixtures for risky changes.
