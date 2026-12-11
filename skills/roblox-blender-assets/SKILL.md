---
name: roblox-blender-assets
description: Use when modeling, texturing and exporting realistic 3D props or environment meshes from Blender into Roblox Studio, including PBR textures and import checks.
---

# Roblox 3D assets from Blender

Covers static props and environment meshes. Rigid accessories, layered clothing and avatar characters have separate Roblox specifications; check the current Roblox docs for them.

1. Brief first: asset type, style, camera distance and budget. Ask for a reference image or photo when realism matters.
2. Scale: build next to a reference of a Roblox character, pick one scale convention for the project, and verify the imported size in Studio. Never trust default scale.
3. Model non-destructively: blockout, then modifiers (mirror, bevel, weighted normals). Name collections and objects (`SM_Name`, `MAT_Name`). Keep the high-poly source separate from the game mesh.
4. Realism comes from textures, not polygons. Bake normal and ambient occlusion from the high-poly to the game mesh. Make PBR maps (color, normal, roughness, metalness) with consistent texel density and hidden seams.
5. Clean up: merge by distance, remove loose and interior faces, fix normals and non-manifold edges, apply scale and rotation, keep few materials.
6. Budgets: Roblox limits meshes by triangle count and textures by size (commonly cited: about 20,000 triangles and 1024 px). Confirm in the current docs. Report the real numbers. Prefer Roblox's own LOD handling before hand-making LODs.
7. Export FBX with these Roblox settings (from Roblox's Blender guide; confirm they have not changed):
   - scaling set to FBX Unit Scale, all other scale values at 1.0;
   - Y up;
   - textures embedded (path mode Copy);
   - no Add Leaf Bones, and no Bake Animation unless the asset has keyframes;
   - selected objects only; collision as a separate simple mesh.
8. Import in Studio. With PBR textures the importer should create a `SurfaceAppearance` inside the model; check the Explorer. If PBR maps do not show, clear the MeshPart's own texture and set the maps on the `SurfaceAppearance`. Anchor props and choose collision fidelity on purpose.
9. Verify with evidence: a Blender viewport screenshot, then a Studio screenshot, plus triangle count, texture sizes and dimensions. Do not claim it looks right in Studio unless you saw it.
10. Rights and moderation: only upload assets you made or have a license for. Check the license of AI-generated or downloaded models, and expect Roblox moderation on uploads.
11. Without Blender or Studio access, write a `bpy` script or a checklist for the user and say it was not run.

Pair with `roblox-project-setup` for placing the mesh in a Rojo project and `roblox-validation` for the final report.
