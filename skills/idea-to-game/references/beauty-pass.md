# Beauty pass (optional, 3D games)

A short session that takes a 3D scene from "plastic model" to a place with atmosphere. Scenes made by AI tend to look artificial for three reasons: everything is smooth, everything is repeated, and everything moves at the same time.

**When:** in stage 11, on the vertical slice, after the prototype proved fun. Offer it; don't impose it. Skip it for 2D games.

**The style bible is in charge.** The goal is the approved look, not realism. Flat water can be right in a low poly game, and clean surfaces can be right in a cartoon one. Skip every item that contradicts the bible.

## Before touching anything

1. Commit.
2. Choose 2 or 3 fixed camera positions, including one from real gameplay with enemies or hazards on screen.
3. Take a screenshot from each and write down the FPS. This is the baseline.
4. Compare with the target scene in the visual library and list the 3 differences that matter most. Start there.

Don't change layout, rules, controls or camera during this session.

## Checklist

In this order, because the first items give the most for the least cost.

1. **Light:** one clear main direction, a softer fill, and a color contrast between light and shadow. Fix this before adding any effect.
2. **Grounding:** every object touches the floor with a shadow, even a simple dark blob. Floating objects are the most common giveaway.
3. **Variation:** repeated planks, rocks and plants differ slightly in size, rotation, color and wear. Use a fixed seed so the scene is the same every time.
4. **Desynchronized motion:** grass, leaves, flags and lights each start at a different moment and move at a slightly different speed.
5. **Hints of a larger world:** something off-camera that affects the scene, such as the shadow of a tree swaying on the ground.
6. **Depth:** light fog or color change with distance separates background from action.
7. **Water, if there is any:** color changes with depth, the surface moves, highlights follow the waves, and the edge meets the shore with foam or a soft line.
8. **Small life:** dust, leaves, insects or sparks, few and discreet.
9. **Finish:** color adjustment first, then a little bloom. Blur last, if at all.

## Rules

- **One effect at a time,** each with its own on/off switch. Take the same screenshots again and show before and after.
- **The effect never hides the game.** Player, danger and path stay as clear as before, in the gameplay camera and in grayscale. If not, reduce it or remove it.
- **No strong blur during play.** It looks good in a still image and hides enemies in motion. Keep it for menus, cutscenes and photos.
- **If FPS falls below the target, the effect gets lighter or leaves.**
- Keep the heavier effects in a graphics quality option.
- Stop when the 3 differences from the list are solved. Without a limit, this session never ends.

## Tools

All open source. Install one only when the checklist item calls for it, and check that its version supports the project's Three.js version.

| Tool | Use it for | Without it |
|---|---|---|
| Playwright | Opening the game and taking the same screenshots automatically | The user takes them, always from the same spot |
| stats.js | Showing FPS on screen | The browser's performance panel |
| glTF Transform | Making GLB models and textures lighter | Simplifying in Blender |
| postprocessing | Bloom and color adjustment | Effects included with Three.js |
| three.quarks | Many or complex particles | Simple instanced particles |

- **Measure FPS on the user's real browser and computer.** An automated browser often runs without the graphics card, so its number means nothing for the player.
- `postprocessing` is made for `WebGLRenderer`. With `WebGPURenderer`, use the effects that come with Three.js.
- In Godot, Unity or Unreal, the checklist is the same; use the engine's own lighting, particles and post-processing.

## Exit

- [ ] The 3 main differences from the target scene are solved
- [ ] Before and after shown, and the user prefers the after
- [ ] Gameplay as readable as before
- [ ] FPS target met on the user's computer
- [ ] What worked is written in `visual-library/BIBLE.md`, so new scenes follow it
