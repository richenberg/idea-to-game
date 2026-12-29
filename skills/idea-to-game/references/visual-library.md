# Stage 8: Visual Library

The visual library is the set of approved rules and images that keeps the game looking like one game. It comes before code because AI forgets the style between requests: without a fixed reference, every asset looks like it came from a different game.

You propose, the user reacts. Beginners can say "I like it" or "I don't" when they see options; don't ask them to describe art direction from scratch.

**Do only what the MVP needs.** The prototype uses simple shapes; the library sets the target and prevents rework.

## Step 1: Direction

Start from the technique, aesthetic and intensity chosen in stage 4. Present 3 clearly different directions within them that fit the available time. For each: a name, the mood in one sentence, 5 colors and the production cost. Show them visually when you can, with an HTML sample page or generated images.

They pick one or mix. Ask what they liked most and what bothered them.

## Step 2: Style bible

Fill it in yourself and ask for approval. Save as `visual-library/BIBLE.md`.

```markdown
# Visual bible

## Essence
- Three words:
- Feels like / doesn't feel like:

## Color
- Palette (hex and role): background, ground, player, danger, reward, interface
- Forbidden colors and why:

## Shape
- Language: round | angular | mixed
- Character proportion (height in heads):
- Level of detail:

## Light and outline
- Light direction and shadow type:
- Outline: no | yes, thickness and color
- Material: matte | glossy | cel shading

## Measurements
- Base unit:
- Height of character, door and obstacle:
- Pivot: bottom center of the feet
- Model's forward direction:
- Polygon and texture limits per asset type:

## Interface
- Font, license and supported characters:
- Border thickness, corners, icons:

## Effects
- Style: pixel | flat shapes | soft | realistic
- Color and duration of impact, explosion, smoke and glow:
- Violence: none | cartoon | moderate | gore, and what is never shown:

## Motion
- Fast and springy | heavy | smooth

## Base prompt
Fixed text that opens every art request:
```

Legibility rules:
- **Color has a role:** the danger color never appears in decoration.
- **Silhouette:** paint everything black. Can you still tell who is who?
- **Contrast:** player and threats stand out from the background in grayscale too.
- Don't rely on color alone to inform: add shape or icon, for color-blind players.
- **Font:** test the accents and special characters of every planned language. Many game fonts lack ã, ç, ñ or ß.

Measurements by format:

| Format | Define |
|---|---|
| Pixel art | Tile size (16 or 32 px), base resolution, whole-number scaling only, no smoothing |
| Voxel | Voxels per unit, the same for every model |
| 3D | 1 unit = 1 meter, orientation, scale applied before exporting to GLB |
| HD-2D | Sprite pixels per unit, camera angle, how 3D light affects sprites |
| Illustrated 2D | Source resolution, line thickness |

## Step 3: Style anchors

A few master images that everything else refers to:

1. **Main character,** front and side.
2. **Scale:** the character beside an enemy, an object and a door.
3. **Target scene with HUD:** how one screen of the finished game should look, with health, score, buttons or whatever this game needs.

HUD check: does it show only what the player needs for the next decision? Is it readable at the smallest target screen, and clear of the action?

Generate or assemble them with the tools they have. Without tools: simple shapes in the right palette, or a recolored free pack.

Iterate until approved, then **stop changing the anchors**. Every new asset is generated with the anchor image attached, not from text alone.

## Step 4: Prompt recipes

Save them in `visual-library/PROMPTS.md`, filled in with this game's bible. Always attach the anchor and change only the subject.

```text
CHARACTER
[base prompt]. [who, one striking trait, clothing]. Full body, neutral pose,
arms away from the body, [front | side] view, plain background, even light.
Match the proportions, palette and outline of the attached image.

PROP
[base prompt]. A single [object], centered, three-quarter view, plain background,
no cast shadow. Same scale and level of detail as the attached image.

ENVIRONMENT
[base prompt]. [place], [time of day], [game camera]. Clear empty area where
gameplay happens, less contrast in the background than on characters.

ICON
[base prompt]. Icon of [item], one simple shape, thick silhouette, readable at 32 px,
no text, plain background.

TEXTURE
[base prompt]. Seamless tileable texture of [material], top view, even light,
no shadows, no focal point.
```

- For 3D generation, use the character image in a neutral pose as the source.
- One subject per request. If the result misses, change one part of the prompt at a time.
- Don't use names of living artists, brands or other games' characters.
- Real transparency, exact pixel grids and perfect tiling often need correction after generation. Check them.

## Step 5: Logo

**Now, a placeholder:** the working title in the bible's font and palette. About fifteen minutes, no symbol. It only makes the prototype feel real.

**After the prototype is approved, the final one:**
1. **Check the name first.** Search the target stores, the web, social handles and domain for the same or similar names in games. Warn that this doesn't replace a trademark search, which matters for commercial releases.
2. Propose 3 routes: lettering only, lettering with one element from the game replacing a letter, or symbol plus lettering.
3. Test it small, in one color, and on light and dark backgrounds. If the name can't be read in a thumbnail, simplify.
4. Deliver: horizontal, stacked and symbol-only versions, in SVG when possible and transparent PNG.

AI generators often misspell or deform lettering. Prefer building the text with a licensed font and generating only the illustration.

**Icon and store cover,** along with the final logo:
- Icon: one shape or face, no text, recognizable at 32 px.
- Cover: character, main feeling and readable logo. It must match what the game actually looks like.
- Check the store's current sizes and rules.

## Step 6: Minimum inventory

Derive it from the loop and MVP; don't use a generic list. Mark priorities.

**Character or companion**
- [ ] `idle`: standing
- [ ] `move`: walk, run or glide
- [ ] `action_main`: the loop's main action
- [ ] `react`: take damage or respond to a click
- [ ] depending on the game: `jump`, `die`, `sleep`, `celebrate`

**World:** ground, wall or boundary, one obstacle, one interactive object, one background.
**Opponent or challenge:** one type, with a clear signal before attacking.
**Interface:** button (normal, focus, pressed, disabled), panel, icons, font, placeholder logo.
**Effects:** impact, pickup, trail.

Record it in `visual-library/INVENTORY.md`:

| Asset | Status | Source | License | File |
|---|---|---|---|---|
| player_idle | approved | Tripo + Blender cleanup | per plan | player_idle.glb |

Statuses: placeholder → in review → approved. Only approved assets go to `public/assets/`.

## Folders

```text
visual-library/
├── BIBLE.md
├── PROMPTS.md
├── INVENTORY.md
├── refs/          # Approved anchors and references
├── palette/       # Palette as .hex, .png or .gpl
├── logo/          # Placeholder, final, icon and cover
├── source/        # .blend, .psd, .aseprite, .vox
├── exports/       # Final files before entering the game
└── ui/            # Icons, panels, cursors, HUD mockup
```

Names: lowercase, no spaces or accents, `type_name_state_number`, such as `enemy_slime_walk_01.png`.

## Gate 1

A gate is a stopping point: no approval, no passage. Include the sound direction from `audio.md`. Show this summary:

- [ ] The direction fits the game's main feeling
- [ ] Palette defined, with a role for each color
- [ ] Anchors approved, including the scene with HUD
- [ ] Player and danger readable at real size and in grayscale
- [ ] Scale, pivot and file format defined
- [ ] Font shows every character of the planned languages
- [ ] Placeholder logo done
- [ ] Sound direction approved
- [ ] One test asset went all the way: created, exported and opened in the engine
- [ ] MVP inventory fits the available time
- [ ] Licenses recorded

In quick mode, only the palette, legibility, scale, placeholder logo and license items apply.

The test asset matters most: it reveals scale, axis and texture errors before twenty models are made. A minimal viewer to open it is allowed at this stage; it isn't game code yet.

If the inventory doesn't fit the time, reduce quantity before quality: one enemy in three colors counts as three.
