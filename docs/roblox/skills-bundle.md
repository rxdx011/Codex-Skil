# Pacote de skills Roblox (para colar em outro chat)

Cada bloco abaixo é um SKILL.md. Cole tudo no outro chat com: "Use estas skills como instruções de trabalho."

---

## SKILL: roblox-project-setup

````markdown
---
name: roblox-project-setup
description: Use when creating or organizing a Roblox game project developed with Rojo, Wally and Luau outside Roblox Studio.
---

# Roblox project setup

1. Read the repository's agent instructions (AGENTS.md, CLAUDE.md) and any existing `default.project.json`, `wally.toml` and tool config before creating files.
2. Treat Rojo as the source of truth. Keep code in `src/` and map it in `default.project.json`:
   - `src/server` → `ServerScriptService`
   - `src/client` → `StarterPlayer/StarterPlayerScripts`
   - `src/shared` → `ReplicatedStorage`
   Never place server-only code or secrets in `ReplicatedStorage`; clients can read it.
3. File names set the Instance type: `*.server.luau` → Script, `*.client.luau` → LocalScript, `*.luau` → ModuleScript. A folder containing `init.server.luau` (or `init.luau`) becomes a script with children.
4. Pin tools (Rojo, Wally, StyLua, Selene, luau-lsp) in a toolchain file such as `rokit.toml` or `aftman.toml`. Do not rely on globally installed versions.
5. Add third-party packages with Wally and `wally.toml`. Do not copy library source into the project by hand.
6. Follow the repository's convention for committing `Packages/`. Ignore built places (`*.rbxl`, `*.rbxlx`) unless the project tracks them.
7. After changing the project structure, `default.project.json`, `wally.toml` or file names, run `rojo build default.project.json -o build.rbxlx` to confirm the tree maps correctly.
8. Studio cannot run in a cloud sandbox. Say when a change needs a Studio playtest.
````

---

## SKILL: roblox-luau-scripting

````markdown
---
name: roblox-luau-scripting
description: Use when writing or reviewing Luau code for Roblox server scripts, client scripts or ModuleScripts.
---

# Luau scripting for Roblox

1. Use the `task` library: `task.wait`, `task.spawn`, `task.defer`, `task.delay`. Do not use the deprecated global `wait`, `spawn` or `delay`. Use `RunService.Heartbeat` or `RenderStepped` for per-frame logic.
2. Get services with `game:GetService("ServiceName")`, not `game.ServiceName`.
3. Connect events with `:Connect`. Store connections that must be disconnected later, and clean them up on `PlayerRemoving`, `CharacterRemoving` or `Destroying` to avoid leaks.
4. Handle players already in the server at startup as well as `Players.PlayerAdded`: `for _, player in Players:GetPlayers() do`.
5. Wait for objects explicitly with `WaitForChild("Name")`. Use `CharacterAdded` for respawns and `Players.LocalPlayer` only in client code.
6. Put shared logic in ModuleScripts under `src/shared`. Keep server-only state out of client-reachable locations.
7. Annotate public functions and module tables with types, and use `export type` for shared shapes. Use `local` everywhere and `table.freeze` for constant config.
8. Wrap failure-prone calls (DataStore, HTTP, MarketplaceService) in `pcall` or `xpcall` and handle the error path. Never swallow errors silently.
9. Check results of `FindFirstChild` before indexing. Avoid long chains of unchecked lookups.
10. Keep hot loops free of avoidable allocations and `Clone()` calls. Reuse instances or pool them when the code runs every frame.
````

---

## SKILL: roblox-remote-security

````markdown
---
name: roblox-remote-security
description: Use when adding or reviewing RemoteEvents, RemoteFunctions or any client-to-server communication in a Roblox game.
---

# Roblox remote security

1. Treat every argument received in `OnServerEvent` or `OnServerInvoke` as hostile. Check types with `typeof`, check numeric ranges, and cap string and table sizes before use.
2. Let the server decide outcomes. Clients send intent (for example, "buy item X"), never results such as gold, damage, position or inventory contents.
3. Check the sender's rights against server state: ownership, cooldowns, currency, distance to the target. Never trust a player or user ID that the client supplies.
4. Rate-limit each remote per player with a timestamp or token bucket. Drop or reject excess calls.
5. Do not call `RemoteFunction:InvokeClient` from server code. A stalled or malicious client can block the server thread. Use RemoteEvents for server-to-client messages.
6. Reject unexpected keys in received tables instead of iterating over them blindly.
7. Keep all remotes in one folder, such as `ReplicatedStorage/Remotes`, created by Rojo or once by server code. Reference them with `WaitForChild`.
8. Keep security-sensitive logic (DataStore writes, currency, admin checks) in `ServerScriptService`, where clients cannot read or change it.
````

---

## SKILL: roblox-data-persistence

````markdown
---
name: roblox-data-persistence
description: Use when saving player or game data with DataStoreService, including player profiles, session locking and autosave.
---

# Roblox data persistence

1. Use one DataStore per data type and a versioned name, such as `PlayerData_v1`, with keys like `"Player_" .. userId`. The version lets you migrate later.
2. Load profiles in `PlayerAdded` before the player spawns. If loading fails, hold or kick the player. Never give a default profile that could overwrite real saved data.
3. Use `UpdateAsync` for read-modify-write. Use `SetAsync` only for first writes or data with no contention.
4. Wrap every DataStore call in `pcall` and retry with exponential backoff (for example 3 attempts, waiting 1, 2 and 4 seconds). Do not spam requests.
5. Use session locking, or a library such as ProfileStore, so two servers cannot write the same profile at the same time.
6. Autosave periodically and on `PlayerRemoving`. In `game:BindToClose`, save every loaded profile and wait until the saves finish.
7. Store only plain tables of strings, numbers and booleans. Never store Instances or functions. When loading, fill missing keys from defaults and validate types.
8. Keep serialization and migration logic in pure Luau so it can be checked without Studio. Say which persistence behavior still needs a live Studio test.
````

---

## SKILL: roblox-validation

````markdown
---
name: roblox-validation
description: Use to choose and run proportional checks (format, lint, type check, build) for a Roblox project before reporting a change as done.
---

# Roblox validation

1. Read the project's own check definitions (README, CI workflow, Makefile, scripts) and run those first.
2. Otherwise, use the usual Rojo and Wally order:
   - `stylua --check src` for formatting
   - `selene src` for linting
   - the project's type check, such as `luau-lsp analyze`
   - `rojo build default.project.json -o build.rbxlx` to confirm the place builds and the tree maps correctly
   - `wally install` only when dependencies changed
3. Run the checks that fit the change, but always run the build after editing `default.project.json`, `wally.toml` or file names.
4. Fix root causes. Do not hide real problems with `--!nocheck`, `--!nolint` or `-- selene: allow` comments.
5. Playtesting, multiplayer behavior, real DataStore behavior and performance cannot be verified in a cloud sandbox. List what the user should test in Studio.
6. Report the commands you ran with their results, the checks you could not run, and any remaining risk. Do not claim a playtest happened.
````

---

## SKILL: roblox-game-growth

````markdown
---
name: roblox-game-growth
description: Use when planning or reviewing a Roblox game's onboarding, retention, friend co-play, store page and update plan to improve discovery.
---

# Roblox growth and retention

Discovery rules change. Treat specific numbers from creator reports (evaluation windows, thresholds, percentages) as hints, and check Roblox's official Creator documentation and the game's own analytics before relying on them. Never claim an algorithm result; only post-launch analytics can show one.

1. Plan retention in three windows: day 1 (first session), days 2-7 (return loop) and days 8-28 (long-term content). For each, write down why the player comes back.
2. Reduce first-play bounce. Give control within seconds of spawning, avoid long loading screens or cutscenes before play, set one clear first goal, and give a first reward within the first minute. Teach by playing, not by text walls.
3. Extend sessions with chained short goals, visible progress and an upgrade just within reach. Avoid dead ends where the player has nothing to do.
4. Support playing with friends: easy joining, shared goals, duo or party modes, and bonuses for playing together. Keep social features safe and within Roblox policy; do not force chat.
5. Plan day 8 and beyond before launch: a dated list of updates, daily or weekly rewards, events and new content. Content that ends after a week loses players.
6. Store page: use real gameplay footage and screenshots, not misleading cinematics. Make the icon, thumbnail and name original. Do not copy other games' names, thumbnails or assets.
7. Monetization must not hurt the first session. Sell convenience and cosmetics; never block core progress behind a purchase. Follow Roblox's monetization and content-maturity rules.
8. Instrument the game with `AnalyticsService` funnel and economy events, such as first spawn, tutorial done, first purchase and return visits. Decide the question and metric before adding an event, and log no personal data.
9. When proposing a change, name the window and metric it targets (for example, "reduces day-1 bounce"), and how it will be measured after launch.
10. For gameplay and server code, also apply `roblox-remote-security` and `roblox-data-persistence`; retention features such as streaks and rewards must be saved and validated on the server.
````

---

## SKILL: roblox-ui

````markdown
---
name: roblox-ui
description: Use when building, fixing or reviewing Roblox GUI (ScreenGui, HUD, menus, shop, popups) that must be readable and usable on phone, PC and gamepad.
---

# Roblox UI

1. Inspect first. List the existing ScreenGuis and the scripts and remotes that use them. Never remove or rename working UI without tracing its references. Keep one source of truth per screen (Rojo-managed Instances or one code helper).
2. Brief before styling. Write the game's genre, palette, camera and audience, and one primary action per screen. Words like "modern" or "clean" decide nothing.
3. Layout before decoration. A plain grey blockout must work at about 844x390 (phone landscape) and 1920x1080.
4. Use tokens. Colors, sizes, radii, fonts and durations come from one theme module, not scattered literals.
5. Sizing: use one scaled root per ScreenGui (`UIScale`) with offsets inside, or `UDim2.fromScale` with `UIAspectRatioConstraint`. Match `AnchorPoint` to the edge you position from. Windows fill the available space up to a maximum and scroll.
6. Respect the screen. Roblox owns the top bar, chat, player list, hotbar, thumbstick and jump button. Keep tappable UI inside the default safe insets (`ScreenInsets`), clear of those areas. Persistent HUD: at most about 15% of the screen, nothing in the center third. Set `ResetOnSpawn = false` for HUDs.
7. Budgets: 2 fonts, about 5 text sizes per screen, 1 accent color plus status colors, 2 corner radii, spacing in steps of 4 to 8. Touch targets 44 px or more (56 for primary and combat) with 8 px gaps. Body text 14 px or more, never below 12. Contrast 4.5:1 for text.
8. Input: use `GuiButton.Activated`. Read `UserInputService.PreferredInput` and listen for changes instead of testing `TouchEnabled`. Gamepad: opening a window selects a control (`GuiService.SelectedObject`), selection stays in the window (`SelectionGroup`), B closes it. No hover-only or drag-only actions.
9. Accessibility: honor `GuiService.ReducedMotionEnabled`, `PreferredTextSize` (prefer wrapped or `AutomaticSize` text; `TextScaled` ignores it) and `PreferredTransparency`. Confirm these newer properties exist in the Studio version in use.
10. The client only displays and sends intent. Prices, balances, ownership and rewards come from the server (see `roblox-remote-security`). Never hardcode Robux prices.
11. Performance: update on change, not every frame. Virtualize long lists. Use `CanvasGroup` and `ViewportFrame` sparingly, and give `BillboardGui` a `MaxDistance`. Open and close each window 20 times; the instance count should return to where it started. Disconnect connections on close.
12. Avoid generic defaults: emoji as icons, an unrequested purple gradient, a column of identical buttons, placeholder text, dead buttons. Honor the user's request and the game's existing look first.
13. Verify what you can. Without a Studio playtest, say the layout was not checked on screen. Do not claim "mobile-ready" or "works on console" unless you tested it.

For a review pass, use `roblox-ui-review`.
````

---

## SKILL: roblox-ui-review

````markdown
---
name: roblox-ui-review
description: Use to review a Roblox UI read-only and give a SHIP, FIX FIRST or REDO verdict with evidence, without editing anything.
---

# Roblox UI review

Do not edit files. Base every finding on something you inspected (source, screenshot or measurement), and say what you could not check.

1. Instant fails (any one means REDO):
   - emoji or symbols used as icons;
   - placeholder text, dead buttons or invented stats;
   - hardcoded Robux prices, or a client that sends a price, reward or amount to the server;
   - a phone layout that is the desktop layout scaled down;
   - a window a gamepad cannot enter, navigate and leave (when gamepad is supported);
   - working features removed or broken;
   - a testing claim that did not happen.
2. Five quick tests:
   - Swap: could this ship unchanged in an unrelated game? If yes, it is generic.
   - Squint: blurred, is the main action or number still seen first?
   - Grayscale: do hierarchy and meaning survive without color?
   - Thumb: on a landscape phone, can thumbs reach controls without covering play?
   - Delete: remove each decoration; if nothing is lost, it should stay removed.
3. Check the `roblox-ui` budgets: touch targets, text size, contrast, HUD coverage, fonts, radii and spacing.
4. Check code: theme tokens used, connections cleaned up, no per-frame text updates, server decides prices and rewards.
5. Verdict: SHIP (no fails, minor notes only), FIX FIRST (list the fixes in priority order) or REDO. Give the evidence for each finding, then list what was not checked.
````

---

## SKILL: roblox-blender-assets

````markdown
---
name: roblox-blender-assets
description: Use when modeling, texturing and exporting realistic 3D props or environment meshes from Blender into Roblox Studio, including PBR textures and import checks.
---

# Roblox 3D assets from Blender

Covers static props and environment meshes. Rigid accessories, layered clothing and avatar characters have separate Roblox specifications; use `roblox-ugc-creator` for them.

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
````

---

## SKILL: roblox-ugc-creator

````markdown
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
````

---

## SKILL: roblox-textures

````markdown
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
````

---

## SKILL: figcraft-design

````markdown
---
name: figcraft-design
description: Use when designing screens, UI mockups or design systems with the FigCraft editor through its MCP server instead of Figma.
---

# Designing with FigCraft over MCP

FigCraft is an offline, open-source design editor (alpha). Files are `.figcraft`. Its MCP server is started with `figcraft-cli mcp` (headless) or `figcraft-cli mcp --attach <port>` (drives the running app started with `figcraft --control <port>`).

1. Confirm the `figcraft` MCP tools exist (`list_commands`, `create_node`, `batch`...). If not, say the server is not connected and point to `docs/mcp.md` in the FigCraft repository; do not invent output.
2. Prefer a starter template over an empty page: `run_command` with `template.list`, then `file.newFromTemplate {template}` (`mobile-app`, `landing-page`, `dashboard`, `design-system`, `wireframe-kit`, `social-posts`, `slides`, `icon-set`).
3. Coordinates are page units, x right and y down. `x`/`y` in `create_node` and `set_properties` are relative to the parent frame.
4. Lay out with auto layout, not coordinates: set `layout`, `gap`, `padding`, `mainAlign`, `crossAlign` and `sizingH`/`sizingV` (`fixed`, `hug`, `fill`). A child cannot `fill` an axis its parent hugs.
5. Colours are `"#RRGGBB"` or `"#RRGGBBAA"`. Gradients: `{"type":"linearGradient","stops":["#7048E8","#1098AD"]}`.
6. Build reusable pieces as components and variants (`component.create`), and put colours and sizes in styles and variables (`style.create`, `variable.bind`) instead of repeating raw values.
7. Group related edits in `batch` so they are one undo step. A later step can reuse an earlier id with `{"$step": n}`. A failed command leaves the document unchanged.
8. Find exact command names and parameters with `list_commands {filter}` before guessing.
9. Verify every change: `get_node` or `inspect_document` for numbers, `screenshot` for pixels. Do not report a design as done without a screenshot.
10. Hand off with `export` (png, jpg, svg, webp, pdf) or `inspect.code` (CSS, HTML, React, SwiftUI, Compose). Save with `save_file`.
11. Restrict file access when asked: start the server with `--automation-read-root DIR` and `--automation-write-root DIR`.

FigCraft is alpha and has not been tested on real Figma files. Say so when importing `.fig` files, and report anything that fails instead of working around it silently.
````
