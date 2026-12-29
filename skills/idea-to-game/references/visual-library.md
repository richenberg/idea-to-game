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
- Title font (logo, headings) and license:
- Text font (menus, dialogue, numbers) and license:
- Sizes: title, heading, text, smallest allowed
- Outline or shadow on text over the game:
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

Measurements by format:

| Format | Define |
|---|---|
| Pixel art | Tile size (16 or 32 px), base resolution, whole-number scaling only, no smoothing |
| Voxel | Voxels per unit, the same for every model |
| 3D | 1 unit = 1 meter, orientation, scale applied before exporting to GLB |
| HD-2D | Sprite pixels per unit, camera angle, how 3D light affects sprites |
| Illustrated 2D | Source resolution, line thickness |

### Choosing the fonts

Two fonts are enough: one with personality for titles, one easy to read for everything else. A single family with several weights also works.

1. Pick 3 pairs that fit the aesthetic. Starting points on Google Fonts:

| Aesthetic | Title | Text |
|---|---|---|
| Cute, cartoon | Lilita One, Baloo 2 | Nunito |
| Gothic, dark fantasy | UnifrakturCook, Cinzel | Alegreya Sans |
| Pixel, retro | Press Start 2P | Pixelify Sans, VT323 |
| Sci-fi, neon | Orbitron, Audiowide | Exo 2 |
| Cozy, storybook | Fredoka, Chewy | Quicksand |
| Minimalist | Outfit | Outfit |
| Horror | Creepster, Special Elite | Source Sans 3 |

2. Show them side by side in `visual-library/ui/fonts.html`, over the game's colors, using **real game text**: the title, a button, a line of dialogue, the score `0123456789` and a sentence full of accents in the user's language. The user picks by looking.
3. Check before approving:
   - **Characters:** accents and symbols of every planned language, such as ã, ç, ñ or ß. Many game fonts lack them, and Japanese, Chinese, Korean, Cyrillic or Arabic usually need a separate font.
   - **Legibility:** `0` and `O`, `1`, `l` and `I` are distinct, at the smallest size on the smallest screen. About 16 px is a good minimum on web and mobile, more for games played from the sofa.
   - **Numbers:** counters that change shouldn't wobble. Use same-width digits (`font-variant-numeric: tabular-nums`) when the font has them.
   - **License:** it allows use inside a game, not only on websites or in images. Fonts on Google Fonts are open; "free for personal use" doesn't cover a commercial game. Save the license file with the font.
4. Ship the font file with the game instead of loading it from the internet, so it works offline. In pixel art, use the font only at its native size or whole multiples.

Decorative fonts stay in titles: gothic, horror and heavy pixel fonts tire the reader in dialogue.

## Step 3: Style anchors

A few master images that everything else refers to:

1. **Main character,** front and side.
2. **Scale:** the character beside an enemy, an object and a door.
3. **Target scene with HUD:** how one screen of the finished game should look, with health, score, buttons or whatever this game needs.

HUD check: does it show only what the player needs for the next decision? Is it readable at the smallest target screen, and clear of the action?

Generate or assemble them with the tools they have. Without tools: simple shapes in the right palette, or a recolored free pack.

Iterate until approved, then **stop changing the anchors**. Every new asset is generated with the anchor image attached, not from text alone.

## Step 4: Prompt board

Read `references/prompt-board.md` and make `visual-library/prompts.html`: a page with one card per image, the finished prompt to copy, what to attach, the file name and an approval checkbox. The user generates the images in their favorite tool, such as Nano Banana, without writing a single prompt.

Make it as soon as the bible is approved, starting with the anchors from step 3. Add the other cards after step 6 defines the inventory.

- For 3D generation, use the character image in a neutral pose as the source.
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
├── prompts.html    # Prompt board: open in the browser
├── INVENTORY.md
├── refs/          # Approved anchors and references
├── palette/       # Palette as .hex, .png or .gpl
├── logo/          # Placeholder, final, icon and cover
├── source/        # .blend, .psd, .aseprite, .vox
├── exports/       # Final files before entering the game
└── ui/            # Fonts and licenses, icons, panels, cursors, HUD mockup
```

Names: lowercase, no spaces or accents, `type_name_state_number`, such as `enemy_slime_walk_01.png`.

## Gate 1

A gate is a stopping point: no approval, no passage. Include the sound direction from `audio.md`. Show this summary:

- [ ] The direction fits the game's main feeling
- [ ] Palette defined, with a role for each color
- [ ] Prompt board made, with the anchors marked as approved
- [ ] Anchors approved, including the scene with HUD
- [ ] Player and danger readable at real size and in grayscale
- [ ] Scale, pivot and file format defined
- [ ] Title and text fonts chosen, licensed and showing every character of the planned languages
- [ ] Placeholder logo done
- [ ] Sound direction approved
- [ ] One test asset went all the way: created, exported and opened in the engine
- [ ] MVP inventory fits the available time
- [ ] Licenses recorded

In quick mode, only the palette, legibility, scale, placeholder logo and license items apply.

The test asset matters most: it reveals scale, axis and texture errors before twenty models are made. A minimal viewer to open it is allowed at this stage; it isn't game code yet.

If the inventory doesn't fit the time, reduce quantity before quality: one enemy in three colors counts as three.
