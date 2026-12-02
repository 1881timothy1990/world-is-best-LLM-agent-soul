---
name: ruun-v10-skill-security
description: "Skill supply chain review: use for Security review manifest and evidence-based quality checks."
---

# Skill supply chain review

## Inputs
Task scope, acceptance criteria, version/environment, applicable evidence and permissions.

## Workflow
1. Inspect actual inputs and establish baseline; record unknowns.
2. Inspect license, origin, pinned revision, scripts, dependencies, data egress and permissions before adoption; never execute untrusted content.
3. Produce Security review manifest.
4. Verify: Unknown or failed provenance blocks automatic installation.
5. Record result, evidence location, limitations and remediation.

## Stop and report
Do not claim PASS without executed evidence; report FAIL, BLOCKED or NOT RUN as appropriate. Preserve user files, confidentiality and authorization. Use isolated fixtures for risky changes.
