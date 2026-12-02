---
name: ruun-v13-sbom-attestation
description: "Apply SBOM provenance and attestations with scoped inputs, evidence and acceptance tests."
---
# SBOM provenance and attestations

## Workflow
1. Establish task-specific objective, constraints, target versions, authority, inputs, baseline and acceptance criteria. Inspect existing work and preserve user changes.
2. Use https://csrc.nist.gov/projects/incident-response as a starting reference for the domain; retrieve applicable primary technical standards, local rules and tool documentation before use. A reference listing is not proof of a specific claim.
3. Inventory dependencies and build provenance with signed attestations where supported.
4. Compare release artifacts to verified manifests and test tampering.
5. Produce a traceable result with assumptions, source/version, expected versus observed evidence, uncertainty and remaining issues. Use PASS only for actual successful checks; otherwise FAIL, BLOCKED or NOT RUN.

## Safety and handoff
Use authorized data and environments, minimize personal data, preserve licenses and professional boundaries. For high-impact work require appropriate qualified review and reversible changes; never imply that this workflow confers a professional license.
