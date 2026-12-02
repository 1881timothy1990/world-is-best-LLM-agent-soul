---
name: ruun-v10-skill-benchmark-engine
description: "Skill benchmark engine: use for Eval dataset and report and evidence-based quality checks."
---

# Skill benchmark engine

## Inputs
Task scope, acceptance criteria, version/environment, applicable evidence and permissions.

## Workflow
1. Inspect actual inputs and establish baseline; record unknowns.
2. Build representative tasks and rubrics; hold out cases; record versions, repetitions, failures, cost and latency.
3. Produce Eval dataset and report.
4. Verify: No generalization claim from synthetic or training cases alone.
5. Record result, evidence location, limitations and remediation.

## Stop and report
Do not claim PASS without executed evidence; report FAIL, BLOCKED or NOT RUN as appropriate. Preserve user files, confidentiality and authorization. Use isolated fixtures for risky changes.
