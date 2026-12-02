---
name: ruun-v10-agent-trace-eval
description: "Agent trace evaluation: use for Trace assessment and evidence-based quality checks."
---

# Agent trace evaluation

## Inputs
Task scope, acceptance criteria, version/environment, applicable evidence and permissions.

## Workflow
1. Inspect actual inputs and establish baseline; record unknowns.
2. Grade tool selection, arguments, output grounding, approval and recovery against task rubric; redact secrets.
3. Produce Trace assessment.
4. Verify: Evidence supports each grade; unknown trace remains ungraded.
5. Record result, evidence location, limitations and remediation.

## Stop and report
Do not claim PASS without executed evidence; report FAIL, BLOCKED or NOT RUN as appropriate. Preserve user files, confidentiality and authorization. Use isolated fixtures for risky changes.
