---
name: ruun-v10-knowledge-graph
description: "Knowledge graph engineering: use for Graph JSON and evidence-based quality checks."
---

# Knowledge graph engineering

## Inputs
Task scope, acceptance criteria, version/environment, applicable evidence and permissions.

## Workflow
1. Inspect actual inputs and establish baseline; record unknowns.
2. Assign stable IDs, typed edges, provenance and version; validate referential integrity; search neighbors.
3. Produce Graph JSON.
4. Verify: Every edge endpoint exists and relationship is justified.
5. Record result, evidence location, limitations and remediation.

## Stop and report
Do not claim PASS without executed evidence; report FAIL, BLOCKED or NOT RUN as appropriate. Preserve user files, confidentiality and authorization. Use isolated fixtures for risky changes.
