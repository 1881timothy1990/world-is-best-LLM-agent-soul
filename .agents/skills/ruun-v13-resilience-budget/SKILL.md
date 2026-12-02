---
name: ruun-v13-resilience-budget
description: "Apply Service resilience and error budgets with scoped inputs, evidence and acceptance tests."
---
# Service resilience and error budgets

## Workflow
1. Establish task-specific objective, constraints, target versions, authority, inputs, baseline and acceptance criteria. Inspect existing work and preserve user changes.
2. Use https://csrc.nist.gov/projects/incident-response as a starting reference for the domain; retrieve applicable primary technical standards, local rules and tool documentation before use. A reference listing is not proof of a specific claim.
3. Set SLOs, burn rates, dependencies and degraded modes.
4. Replay outages and compare alert precision with observed impact.
5. Produce a traceable result with assumptions, source/version, expected versus observed evidence, uncertainty and remaining issues. Use PASS only for actual successful checks; otherwise FAIL, BLOCKED or NOT RUN.

## Safety and handoff
Use authorized data and environments, minimize personal data, preserve licenses and professional boundaries. For high-impact work require appropriate qualified review and reversible changes; never imply that this workflow confers a professional license.
