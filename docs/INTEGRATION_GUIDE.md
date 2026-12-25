# Integration Guide — Prototype Batch 01

## Import
Import GLB files as glTF 2.0 scenes. Preserve object names where the engine supports it. Keep each world scene as a reusable environment prefab or scene segment.

## Scale and orientation
Current runway is centered at X=0, spans approximately 7 units across, and extends along Y. The lane markers are at X=-1.15 and X=+1.15. The current exports are Z-up; verify the target engine's up-axis conversion on import.

## Runtime recommendations
- Reuse world props and obstacle meshes; prefer instancing for repeated set dressing.
- Use simple collision primitives separate from rendered geometry.
- Avoid loading all 12 environments simultaneously.
- Use texture/material atlases and baked lighting in a later production pass.
- Do not treat any prototype GLB as a character rig or animated asset.

## Current content limitations
This batch contains 12 static world blockouts, one coin, two static obstacle props, two static power-up props, and one prototype icon atlas. No characters or animation clips are included. The assets are locally generated but binary upload to GitHub has not yet been completed.

## Next production gates
1. Establish a Blender-capable runtime and generate editable .blend source scenes.
2. Refine each world with distinct landmarks, modular props, proper UVs, collision proxies, and LODs.
3. Create one shared character rig and validate run/jump/slide clips before producing character variants.
4. Expand obstacles and power-ups, then create complete UI screen compositions.
5. Upload and verify each binary file before producing the final Claude Code integration prompt.