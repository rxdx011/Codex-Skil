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
