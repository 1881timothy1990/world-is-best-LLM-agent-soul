---
name: ruun-v10-windows-tweak-regression
description: "Windows tweak QA: use for Before/after matrix and evidence-based quality checks."
---

# Windows tweak QA

## Inputs
Task scope, acceptance criteria, version/environment, applicable evidence and permissions.

## Workflow
1. Inspect actual inputs and establish baseline; record unknowns.
2. Record build, hardware, baseline and restore route; apply one authorized reversible change in test environment; retest performance and security.
3. Produce Before/after matrix.
4. Verify: No degradation of security, updates, recovery or stability; measured benefit exceeds noise.
5. Record result, evidence location, limitations and remediation.

## Stop and report
Do not claim PASS without executed evidence; report FAIL, BLOCKED or NOT RUN as appropriate. Preserve user files, confidentiality and authorization. Use isolated fixtures for risky changes.
