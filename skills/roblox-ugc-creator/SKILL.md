---
name: roblox-ugc-creator
description: Use when planning, modeling and preparing Roblox UGC avatar items (accessories, layered clothing, classic clothing) in a chosen style such as realistic, classic studs or stylized.
---

# Roblox UGC creator

UGC specs change. Read the current Roblox specification for the item type before modeling, and list any number you could not confirm.

1. Ask first, then wait for answers:
   - Item type: rigid accessory (hat, face, back, shoulder...), layered clothing, or classic shirt, pants or T-shirt.
   - Style: realistic, classic "studs" (blocky early-Roblox look), low-poly stylized, cartoon or anime, or other. Offer two or three options and recommend one.
   - Body scales it must fit: Normal, Slender, Classic.
   - Goal: sell on the Marketplace, or use only in your own game.
   - Reference image, theme, colors and available tools (Blender, texture painter, Studio).
2. Scope by type:
   - Rigid accessory: one mesh, at most about 4,000 triangles, within the size bounds centered on its attachment point.
   - Layered clothing: one mesh weighted to the R15 rig, with an inner and an outer cage (the outer cage must fit the item closely; identical cages deform badly). It has its own size spec.
   - Classic clothing: a flat template image, no mesh.
3. Style rules:
   - Realistic: Roblox bodies are stylized, so match their proportions. Spend triangles on the silhouette and put detail in the texture. Check which texture maps the spec allows. Avoid paper-thin shapes that clip.
   - Classic studs: simple blocky forms and flat color. Paint studs in the texture or use very few segments; modeled studs eat the triangle budget.
   - Low-poly, cartoon or anime: bold silhouette, hand-painted color, little shading detail.
4. Model under budget with margin. Apply transforms, clean the mesh, use one clean UV layout with padding between islands, and one material.
5. Textures: confirm the maximum size (sources disagree between 1024 and 2048 px). Use original art only: no logos, brands or copyrighted characters. See `roblox-textures` for making them.
6. Rigging and fit: use Roblox's official templates and attachment names for the item type. Check fit with Roblox's fitting tools and export with the accessory spec's settings, which can differ from prop exports (see `roblox-blender-assets`).
7. Test in Studio on every body scale and the standard animations (idle, walk, run, jump, sit). Look for clipping, then run Roblox's UGC validation before upload.
8. Moderation: expect review. Faces, text, weapon-like shapes and real-world references get extra scrutiny. Name and thumbnail must describe the item accurately. Never promise approval; Marketplace eligibility has its own rules.
9. In your own game, apply items from the server with `HumanoidDescription` and `Humanoid:ApplyDescription`. Never trust the client for purchases (see `roblox-remote-security`).
10. Report: item type, style, triangles, texture sizes, body scales tested, and what was not verified (Studio tests, validation, moderation).
