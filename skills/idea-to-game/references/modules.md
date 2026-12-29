# Modules by game type

Use only the module for the chosen genre, two at most. Ask only what can't be inferred, always with a suggestion. If the genre isn't here, create 3 to 5 questions in the same shape: what makes it fun, what usually goes wrong, what to decide early.

## Platformer
- Is movement precise, heavy or floaty?
- Which ability besides jumping shapes the levels?
- Decide early: jump height and distance, because every level depends on them.
- Include from the start: a grace period for jumping just after leaving a ledge (coyote time) and remembering a jump pressed just before landing (jump buffer).

## Shooter
- Manual, assisted or automatic aim?
- What limits shooting: ammo, reload, heat, the risk of getting close?
- What sets weapons apart besides damage?
- Decide early: instant hit or visible projectile.

## Bullet hell and survivors-like
- Does the player shoot, or only position themselves?
- How many enemies and bullets on screen? This decides the technique.
- Which upgrades combine with each other?
- Required: a player hitbox smaller than the sprite, an exclusive color for enemy bullets, object reuse (pooling) and batch drawing (instancing).

## Roguelike
- What changes each run: map, items, enemies, rules?
- How long is a run? Suggest 10 to 20 minutes for a first game.
- What remains after death?
- Decide early: seeded generation, so a buggy run can be replayed and fixed.

## Puzzle
- What is the one central rule?
- How does each level show a new use for it?
- Is there undo? Recommend yes.
- Decide early: a data format for levels, so many can be made without touching code.

## Idle and incremental
- What does the player decide, besides waiting?
- Is there a reset with a bonus (prestige)? When does the first one happen?
- Is there progress while the game is closed? With what cap?
- Decide early: an economy spreadsheet and very large numbers. Simulate the curve before building screens.

## RPG and adventure
- Is the heart combat, story or exploration? Pick one.
- How many hours? For a first game, suggest up to 1.
- Decide early: dialogue and items in data files, separate from code, and the save system.

## Horror
- Does fear come from pursuit, scarcity, atmosphere or the unseen?
- Can the player fight back?
- Prioritize sound: it scares more than the monster model.
- Offer options to reduce jump scares and flashing lights.

## Cozy and simulation
- Which simple task is pleasant to repeat?
- What can the player customize?
- What gives a reason to return tomorrow without guilting those who didn't?

## Tower defense and strategy
- Does the player decide before the wave, during it, or both?
- Which weakness in each tower forces combinations?
- Decide early: how enemies find their path.

## Multiplayer
- Warn them: it multiplies work and testing. If possible, start with local play or leaderboards.
- If it is the heart of the game, it must exist from the prototype on; adding it later usually means a rewrite.
- Decide early: who has authority (the server, for competitive games), maximum players and monthly cost.

## Desktop companion (transparent window)

**Space**
- Where does it live: a strip at the bottom, a corner, free-floating, several windows?
- What size? Example: a 220 px strip above the taskbar.
- What happens with multiple monitors and with 125% or 150% display scaling?

**Click-through**
- Recommend: everything transparent lets clicks pass; only characters, items and buttons capture them.
- Electron does this with `setIgnoreMouseEvents(true, { forward: true })`, toggled when the cursor enters something clickable.
- Tauri has `set_ignore_cursor_events`, but a window that ignores the cursor may stop knowing where it is. Test this **before** choosing Tauri.

**Living alongside work**
- Is it open during work, or only in breaks?
- Fullscreen apps: recommend hiding and pausing by default.
- Sound off or very quiet by default.
- Always include: tray icon, quit, mute, hide. Start with the system only with permission.

**Resource use**
- Starting targets, to be measured on a real machine: 30 FPS in use, 5 to 10 when idle, 0 when hidden.
- Redraw only when something changes.

**Loop**
- 30 seconds: observe → interact → reaction or resource.
- 1 week: decoration, evolution, event.
- Never punish someone for having to work.
