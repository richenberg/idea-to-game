# Stages 9 to 11: Prototype, juice and production

## Stage 9: Prototype

Single goal: find out whether the 30-second loop is fun.

**Rules**
- Cubes, circles and the palette's colors. No menu, story or final art.
- Only the MVP's main loop.
- A panel with the numbers that change the feel: speed, jump, damage, interval.
- Delivered in small steps: something that runs → movement → main action → challenge → victory and defeat.
- After each step, run it, check for errors, explain how to test and commit.

**When handing a step to a beginner,** say how to open it, what to press, what to notice and what is ugly on purpose.

**Playtest**
1. The user plays for 10 minutes.
2. Someone else plays **with no explanation**. The user only watches and takes notes, without helping.
3. Questions afterward: "What were you trying to do?", "When did it get boring?", "Would you play again?"

What players **do** matters more than what they say. "Kinda nice" usually means no.

**Decide together**
- **Go:** they wanted to play again without being asked.
- **Adjust:** there is one good moment. Expand it, cut the rest and test again.
- **Change:** nothing worked after 2 or 3 rounds. Return to stage 3 with what you learned. Say that this is a normal, cheap result, not failure.

Record it in `_docs/STATE.md`.

## Stage 10: Juice session

Juice is the game's exaggerated response to each action: sound, shake, particles, bounce. It makes the same game feel far better, but it doesn't save a boring loop, which is why it comes after the prototype.

**How to run it**
1. List the 3 most repeated actions.
2. Start with the main one. Add **one layer at a time** and let the user test.
3. Show it with and without, using a key that toggles it.
4. Stop when the action is pleasant to repeat alone in an empty scene.

**Layers, in order of return for effort**

| Layer | Starting point |
|---|---|
| Immediate response | Something visible on the same frame as the button |
| Sound | Volume and pitch varying about 10% to avoid fatigue |
| Squash and stretch | Scale from 0.8 to 1.2, returning in 100 to 200 ms |
| Hit flash | 50 to 80 ms |
| Impact pause (hitstop) | 30 to 80 ms; longer only for heavy hits |
| Particles | 5 to 15, short-lived, in the direction of impact |
| Knockback | Light on the target; recoil on the attacker |
| Camera shake | Short, proportional and rare |
| Easing | Curves instead of constant speed |
| Living interface | Buttons that react, numbers that swell when they rise |
| Controller vibration | Impacts only |

These are starting values: tune them by playing. Follow the visual and sound bibles.

**Adapt to the tone**
- Cozy: soft springs, gentle sounds, no shake.
- Action: strong impact and contrast.
- Horror: hold back. Silence, delay and distant sound beat particles.
- Desktop: discreet, so it doesn't disturb someone working.

**Limits**
- An effect never hides danger.
- If everything is intense, nothing is. Save the maximum for rare moments.
- Include an option to reduce shake, flashes and motion.
- Check FPS after each layer.

## Stage 11: Production

1. Update the GDD with what the prototype taught.
2. Make the final logo, icon and cover (`visual-library.md`, step 5).
3. Break the MVP into tasks of up to a day, each ending in something playable.
4. Order by risk: whatever could sink the game comes first.
5. Build a **vertical slice**: a short stretch with final art, sound and juice. It shows the real cost of the rest. In 3D games, offer the optional beauty pass here (`references/beauty-pass.md`).
6. Recalculate the schedule from that cost and cut if needed.

**Every session:** read `_docs/STATE.md`, do one task, test, commit, update the state and name the next step.

**New idea midway:** praise it if it's good, write it under "Later" and return to the task. It enters the MVP only if something of similar size leaves.

**Before release**
- [ ] Volume, fullscreen, pause and quit
- [ ] Remappable controls, readable text and reducible effects
- [ ] Every launch language played through, with no cut or missing text
- [ ] Saving tested, including after updating the game
- [ ] Tested on another computer, preferably a weak one
- [ ] Licenses and credits checked
- [ ] Current store rules checked, including AI-generated content and age rating
- [ ] No key or password in the project
- [ ] Page with a short video that shows the loop in the first seconds
