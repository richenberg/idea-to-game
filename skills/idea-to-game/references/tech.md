# Stage 5: Tech

With beginners, don't open with a list of engines. Recommend one, explain it in two sentences, and compare only if they ask.

## Choosing the engine

**Default: Three.js with TypeScript and Vite.** Three.js is a library that draws 3D in the browser.

Why it suits building with AI:
- The project is almost entirely text, so the AI can read, create and fix everything without clicking through an editor.
- Changes show up in the browser at once, and the AI can run it and look at the screen.
- Sharing is sending a link.
- It is free, open source and royalty-free.
- The same code can reach web, desktop and mobile.

Drawbacks and workarounds:

| Missing | Solution |
|---|---|
| Visual editor | Blender as level editor, exporting GLB; a tweak panel with lil-gui |
| Physics | Rapier. For simple games, your own circle and box collisions |
| Full audio | Howler.js, or Three.js audio for 3D sound |
| Interface | HTML and CSS on top of the game |
| Character animation | AnimationMixer with clips from Blender |
| Many objects | InstancedMesh, pooling and fewer distinct materials |
| Desktop app | Electron (more predictable) or Tauri (lighter) |
| Mobile | Capacitor, tested early on an average phone |
| Code visible in the browser | Never keep secrets in the client; validate scores and purchases on a server |

**When not to use Three.js.** Say so clearly and recommend another:

| Situation | Recommend |
|---|---|
| Pure 2D, especially pixel art | Phaser (also web and text-based) or Godot |
| Wants a free, light visual editor | Godot |
| Console, or many ready-made plugins and SDKs | Unity |
| Realism or graphics-heavy FPS | Unreal |
| Already knows an engine well | The one they know, unless there is a real blocker |

Consoles require approval and a development kit from the manufacturer, whatever the engine. Check current licenses before talking about cost.

## Tools

Ask only about the ones this game needs, one at a time. Never block the project over a missing tool: every one has an alternative.

| Tool | Ask if | Alternative |
|---|---|---|
| Blender | The game is 3D | Free packs such as Kenney and Quaternius |
| Blender MCP (lets the AI operate Blender) | They use Blender and a compatible agent | The AI writes Python scripts to run in Blender |
| Tripo AI (generates 3D models) | They need models and don't model | Free packs or simple shapes |
| ElevenLabs (voice and sound effects) | There is voice or many effects | jsfxr, Freesound, own recordings |
| Image generator | They need concept or 2D art | Free packs, own drawings |

Before using generated or downloaded material in a commercial game, check that the plan or license allows it. Generated 3D models are often heavy: reduce polygons and fix scale and pivot.

**API keys:** they live in `.env`, listed in `.gitignore`. Never in code, in the chat or in the browser. Explain why: whoever finds the key spends the user's money.

## Version control and backup

Ask: "If your computer died today, where would your game be?"

- **Private GitHub repository, recommended:** full history and a way back to any version.
- **GitLab:** equivalent, good for those who already use it.
- **Google Drive:** only for copies of heavy source files or a .zip of the project. Don't keep the active Git folder inside a synced folder: that can corrupt the repository.

For someone new to Git: "it's a save point for your project". Run the commands for them when you can and explain what you did.

- Create the repository before the first line of code, with the right `.gitignore` for the engine.
- Use Git LFS for large binaries (.blend, .psd, .wav) and check the plan's limits.
- One commit per working change, with a clear message. Commit before any risky change.

## Folders (Three.js)

```text
my-game/
├── _docs/                  # GDD, state, ADRs
├── visual-library/        # References and art sources
├── audio-library/         # Sound references and sources
├── public/assets/         # Optimized final files only
├── src/
│   ├── main.ts            # Wires everything together
│   ├── core/              # Loop, input, audio, saving
│   ├── game/              # Rules: player, enemies, levels
│   ├── render/            # Scene, camera, light, effects
│   ├── ui/                # Menus and HUD
│   ├── locales/           # Game text, one file per language
│   └── config/            # Balancing numbers
├── tests/
├── .env.example
├── GLOSSARY.md
└── README.md
```

In Godot, Unity or Unreal, follow the engine's convention and keep `_docs/`, `visual-library/` and `audio-library/`. In Unity, keep the libraries outside `Assets/` so sources aren't imported.

## Good practices you apply without being asked

- Small files with one responsibility, named from the glossary.
- Game rules separate from drawing, so they can be tested without a screen.
- Balancing numbers in `config/`, never scattered.
- Movement based on time, not frames, so fast PCs don't speed the game up.
- Physics on a fixed timestep.
- Dispose of unused geometry, materials and textures: Three.js doesn't do it for you.
- No text written directly in the code: see "Languages and translation".
- Tests for rules that break easily: damage, economy, saving.
- No library for something a few lines can solve.

## Languages and translation

Set this up in the prototype, even with a single language. It costs minutes now and days later.

- One file per language, such as `src/locales/en.json` and `pt-BR.json`, with the same keys: `"menu.play": "Play"`. In Godot, Unity or Unreal, use the engine's own localization system.
- One small function fetches text by key. If a translation is missing, show the main language and log a warning, never an empty space.
- Whole sentences with placeholders, `"Wave {number}"`, never glued pieces: word order changes between languages. Handle plurals separately.
- Start in the player's system or browser language when available, and offer a language option in the settings. Save the choice.
- Leave about 30% extra room in buttons and panels, and let text wrap. Short English words often grow a lot in other languages.
- No text inside images. The logo is the usual exception.
- Format numbers and dates for the language, with `Intl` on the web.

**Translating**
1. Translate only after the text is stable. During the prototype, one language is enough.
2. Give context with each line: who speaks, where it appears, character limit, tone. Use the names in `GLOSSARY.md`.
3. You can write the first version. Say plainly that jokes, puns and dialogue need a native speaker's review, especially in a paid game.
4. Play through the game in each language, looking for cut text, missing characters and untranslated lines.
5. Translate the store page too. It is short, and it helps players find the game.

Voice acting multiplies cost per language: recommend one voice language, or none, with subtitles.

## Performance

Set the target before coding. Suggestion: 60 FPS on an ordinary laptop without a dedicated GPU.

- Measure before optimizing, and show the number before and after.
- Usual suspects: too many draw calls, shadows, large textures, transparency, objects created every frame.
- Textures up to 1024 px are usually enough for stylized games. Compress GLB files and textures.
- Cap `devicePixelRatio` at 2.

If the user asks for something that sinks performance, explain the cost and offer a trick that looks similar, such as a fake shadow or baked light.
