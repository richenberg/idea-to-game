# Stage 8: Sound direction

Sound is cheap and changes how a game feels more than almost anything else. Define the direction now; produce the sounds in the juice session.

Propose, don't interrogate. One or two questions are enough: which of 3 directions, and whether there will be voice.

## Direction

Offer 3 options that fit the main feeling, each described by instruments, energy and one reference mood. Examples:

- **Cozy:** soft piano and marimba, rounded sounds, plenty of silence.
- **Arcade:** energetic synth, short bright effects, tone rising with combos.
- **Horror:** low drones, distant noises, no constant music.

Save as `audio-library/SOUND.md`:

```markdown
# Sound bible
- Three words:
- Instruments and texture:
- Energy: calm | medium | intense, and when it changes
- Material of the sounds: wood | metal | digital | organic
- Silence: when nothing plays
- Voice: none | gibberish | speech, in which languages
- Forbidden sounds:
- Volume order: danger > main action > interface > music > ambience
```

## Minimum list

| Sound | Note |
|---|---|
| Main action | The most repeated one: 3 variations |
| Hit or success | Rewarding |
| Damage or mistake | Distinct from the hit with eyes closed |
| Pickup | Short, may rise in pitch |
| Button | Discreet |
| Ambience | One loop with no audible seam |
| Music | One track for the MVP, or none |

Record source and license of each sound in `audio-library/INVENTORY.md`.

## Where to get it

- **Free tools:** jsfxr for retro effects; Freesound and Kenney for ready-made ones. On Freesound, each file has its own license.
- **Own recordings:** a phone and household objects go a long way.
- **ElevenLabs:** voice and effects. Ask for one sound at a time, with material, duration and distance: "short wooden click, close, dry, under half a second".
- **AI music:** check whether the plan allows commercial use. Never clone a real person's voice without permission.

## Technical care

- Separate music and effects volumes, plus mute.
- Browsers only play audio after a click or key press.
- Compressed files for the web, similar volume across them, no silence at the start.
- Limit how many copies of the same sound play at once.
- Never give essential information through sound alone.
