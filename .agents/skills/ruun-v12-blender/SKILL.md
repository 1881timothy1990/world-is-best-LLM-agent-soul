---
name: ruun-v12-blender
description: "Apply Blender 3D production with scoped implementation, verification and version-aware references."
---
# Blender 3D production

## Workflow
1. Identify the user objective, target version, permissions, input/output contracts and observable acceptance criteria. Inspect existing work and preserve user changes.
2. Consult the relevant primary reference: Blender manual. Confirm actual SDK/tool availability and compatible versions; do not assume latest is supported.
3. Define scale, topology, UV, materials, lighting and camera.
4. Render test frames and inspect normals, textures and geometry.
5. Record artifacts, assumptions, observed evidence, environment and unresolved risks. If a tool or target is unavailable, label the test BLOCKED or NOT RUN. Do not claim performance, qualification or successful deployment from a written workflow.

## Handoff
Provide the implementation or analysis, a reproducible validation command or manual check, expected and observed results, and a rollback or recovery route when changing state. Use only authorized targets and data; respect licenses, privacy and least privilege.
