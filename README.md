# Endless Runner — Visual Asset Production

This repository is the source of truth for the game's visual asset pack.

## Production status

- Repository initialized from an empty GitHub repository.
- Blender is not currently available in the execution environment used for this session. The local Blender installation attempt did not complete.
- Prototype batch 01 has been generated locally: 12 static low-poly world blockouts, 5 static gameplay props, and 1 prototype UI icon atlas (18 files total; 17 GLB + 1 PNG).
- The binary exports are not uploaded to GitHub yet. The repository currently contains the documentation only.
- No character models, rigs, animation clips, or editable .blend source files have been generated.
- Do not treat design targets or planned asset names as completed deliverables.

## Target visual direction

Original stylized 3D adventure runner: readable silhouettes, bold material separation, warm key lighting, clean shapes, colorful but controlled palettes, and mobile-first geometry budgets. All assets must be original and must not imitate a specific existing game's characters or proprietary designs.

## Planned world roster

1. Verdant Canopy — lush suspended jungle paths, giant leaves, timber bridges.
2. Sunscorched Dunes — sandstone, wind-carved arches, oasis details.
3. Frostline Summit — blue ice, snow drifts, alpine structures.
4. Ember Foundry — dark stone, copper machinery, glowing furnace accents.
5. Cloudstep Isles — floating stone islands, banners, soft sky palette.
6. Coral Frontier — underwater-inspired ruins, shells, sea-glass colors.
7. Moonlit Bamboo — bamboo groves, lanterns, stone paths.
8. Clockwork Harbor — docks, brass mechanisms, cranes, cargo.
9. Crystal Caverns — faceted mineral formations and luminous accents.
10. Autumn Citadel — warm foliage, fortified walls, timber details.
11. Neon Metro — fictional futuristic transit district, graphic signage and clean emissive accents.
12. Skybound Ruins — ancient high-altitude architecture, wind-carved stone and banners.

## Required repository layout

```
assets/
  characters/
  worlds/<world_id>/
  obstacles/
  collectibles/
  powerups/
  props/
  materials/
  textures/
  ui/icons/
  ui/screens/
  audio/
source/
  blender/
    generate_assets.py
    scenes/
docs/
  ART_BIBLE.md
  ASSET_MANIFEST.md
  INTEGRATION_GUIDE.md
```

## Technical targets

- Runtime delivery format: GLB/glTF 2.0 unless an engine-specific import requirement dictates otherwise.
- Blender source: .blend plus reproducible Python generation scripts.
- Textures: PNG, power-of-two dimensions, atlas where appropriate.
- Character interchange: shared scale, origin, forward axis, skeleton naming, and animation clip names.
- Mobile performance: modular/reused geometry, instancing-friendly props, restrained material count, baked lighting where practical, and LODs for larger assets.
- Every exported asset must be validated by reopening it and checking mesh count, materials, bounds, scale, and animation clips.

## Completion policy

The final Claude Code prompt must be generated from the actual exported file manifest, not from this planning document. Planned assets are not completed assets. Large deliverables will be produced and validated in batches.
