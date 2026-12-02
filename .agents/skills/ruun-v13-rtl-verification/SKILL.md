---
name: ruun-v13-rtl-verification
description: "Apply RTL verification and clock domains with scoped inputs, evidence and acceptance tests."
---
# RTL verification and clock domains

## Workflow
1. Establish task-specific objective, constraints, target versions, authority, inputs, baseline and acceptance criteria. Inspect existing work and preserve user changes.
2. Use https://www.nist.gov/programs-projects/digital-thread-smart-manufacturing as a starting reference for the domain; retrieve applicable primary technical standards, local rules and tool documentation before use. A reference listing is not proof of a specific claim.
3. Define timing assumptions, reset strategy and assertions for RTL.
4. Simulate reset and CDC corner cases; flag unsynthesized results.
5. Produce a traceable result with assumptions, source/version, expected versus observed evidence, uncertainty and remaining issues. Use PASS only for actual successful checks; otherwise FAIL, BLOCKED or NOT RUN.

## Safety and handoff
Use authorized data and environments, minimize personal data, preserve licenses and professional boundaries. For high-impact work require appropriate qualified review and reversible changes; never imply that this workflow confers a professional license.
