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
