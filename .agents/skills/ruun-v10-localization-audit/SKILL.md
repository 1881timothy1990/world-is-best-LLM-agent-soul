---
name: ruun-v10-localization-audit
description: "Localization QA: use for Locale matrix and evidence-based quality checks."
---

# Localization QA

## Inputs
Task scope, acceptance criteria, version/environment, applicable evidence and permissions.

## Workflow
1. Inspect actual inputs and establish baseline; record unknowns.
2. Check pseudo-localization, RTL, locale-aware formats, truncation, plurals and Unicode.
3. Produce Locale matrix.
4. Verify: No untranslated critical strings or clipped key actions.
5. Record result, evidence location, limitations and remediation.

## Stop and report
Do not claim PASS without executed evidence; report FAIL, BLOCKED or NOT RUN as appropriate. Preserve user files, confidentiality and authorization. Use isolated fixtures for risky changes.
