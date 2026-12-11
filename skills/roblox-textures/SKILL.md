---
name: roblox-textures
description: Use when creating or checking textures for Roblox parts, meshes or UGC items: tileable materials, PBR maps, classic studs and clothing templates.
---

# Roblox textures

1. Ask first: target (part material, mesh prop, UGC accessory, layered or classic clothing), style (realistic, classic studs, low-poly, cartoon), tiling or unique UV, PBR or flat color, and the size limit for that target.
2. Be honest about what you can make. By script you can generate flat colors, tileable noise, a studs pattern, and a normal and roughness map derived from a color image, using `scripts/make_texture.py` (Pillow and numpy):
   - `python3 scripts/make_texture.py noise -o color.png --color "#8a6f4d" --size 512`
   - `python3 scripts/make_texture.py studs -o studs.png --color "#c4281c" --size 512 --count 4`
   - `python3 scripts/make_texture.py normal -i color.png -o normal.png`
   - `python3 scripts/make_texture.py rough -i color.png -o rough.png`
   You cannot paint photoreal or hand-painted art. For that, say an external tool is needed (a texture painter, Blender painting, or an AI image tool) and list what to ask it for.
3. Sizes are powers of two, as small as the detail allows. Confirm the maximum for the item type: sources disagree (1024 or 2048 px for UGC; see `roblox-ugc-creator`).
4. Materials and parts need tiling. Check seams by viewing the PNG tiled 2x2, not only one tile.
5. PBR for `SurfaceAppearance`: color, normal, metalness and roughness maps. A normal map derived from color is only a rough approximation; for realistic props bake it from a high-poly (see `roblox-blender-assets`). Confirm the normal map convention in the Roblox docs, and flip the green channel if lighting looks inverted in Studio.
6. Studs style: paint the studs in the texture, or use Roblox's own part surfaces. Do not model studs on UGC items; they use up the triangle budget.
7. UV layout: leave padding between islands and extend color past island edges so lower mip levels do not bleed.
8. Classic shirts and pants use a flat template image. Get the current official template and its exact size from Roblox (commonly cited as 585x559; confirm). Draw only inside the template's regions.
9. Originality and moderation: no logos, brands, copyrighted characters, real faces or needless text. Check the license and terms of any AI image tool you suggest. Do not promise moderation approval.
10. Verify by looking: open the generated PNGs, check seams and contrast, then check on the mesh in Studio. Report size, format, what you generated, what the user must supply, and what you could not check.
