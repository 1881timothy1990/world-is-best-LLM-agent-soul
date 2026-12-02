---
name: ruun-v12-game-graphics
description: "Apply Game art and realtime VFX with scoped implementation, verification and version-aware references."
---
# Game art and realtime VFX

## Workflow
1. Identify the user objective, target version, permissions, input/output contracts and observable acceptance criteria. Inspect existing work and preserve user changes.
2. Consult the relevant primary reference: Unity and Unreal docs. Confirm actual SDK/tool availability and compatible versions; do not assume latest is supported.
3. Set budget for shaders, meshes, particles and frame time.
4. Profile target hardware and inspect visual artifacts.
5. Record artifacts, assumptions, observed evidence, environment and unresolved risks. If a tool or target is unavailable, label the test BLOCKED or NOT RUN. Do not claim performance, qualification or successful deployment from a written workflow.

## Handoff
Provide the implementation or analysis, a reproducible validation command or manual check, expected and observed results, and a rollback or recovery route when changing state. Use only authorized targets and data; respect licenses, privacy and least privilege.
