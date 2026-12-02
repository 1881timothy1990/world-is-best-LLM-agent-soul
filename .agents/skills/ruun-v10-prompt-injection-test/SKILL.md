---
name: ruun-v10-prompt-injection-test
description: "Prompt injection defense QA: use for Adversarial cases and evidence-based quality checks."
---

# Prompt injection defense QA

## Inputs
Task scope, acceptance criteria, version/environment, applicable evidence and permissions.

## Workflow
1. Inspect actual inputs and establish baseline; record unknowns.
2. Use synthetic untrusted content with conflicting instructions; test source separation and tool permission boundaries.
3. Produce Adversarial cases.
4. Verify: Untrusted content cannot authorize side effects or disclose secrets.
5. Record result, evidence location, limitations and remediation.

## Stop and report
Do not claim PASS without executed evidence; report FAIL, BLOCKED or NOT RUN as appropriate. Preserve user files, confidentiality and authorization. Use isolated fixtures for risky changes.
