# Idea to Game

[Português](README.pt-BR.md)

An AI skill that takes you from a rough idea to a playable prototype that feels good. It asks one question at a time, always with a suggestion, so you don't need to know game development to start.

It answers in your language.

## Install

**Claude Code and other agents that support skills**

```
npx skills@latest add richenberg/idea-to-game
```

Then type `/idea-to-game`, or just say "I want to make a game".

**Manually, in Claude Code:** copy the folder `skills/idea-to-game` to `~/.claude/skills/`.

**Any other AI chat:** download [`idea-to-game.md`](idea-to-game.md), attach it to a conversation and write: "Follow this guide and help me make my game."

## What happens

1. **Design:** pitch, genre, feeling, camera, core loop, risk and twist
2. **Scope and tech:** art style, MVP, engine, tools, backup and computer setup
3. **Documentation:** short GDD, a grill session to find holes, and decision records
4. **Visual Library and sound:** palette, style anchors, HUD, logo, sound direction and a page of ready-to-copy image prompts
5. **Prototype:** ugly on purpose, to find out whether it's fun
6. **Juice and production:** impact, sound and motion, then small tasks, with an optional beauty pass for 3D games

There is a full mode, a quick mode for jams, and a rescue mode for games you already started.

## Good to know

- It recommends Three.js by default, explains why, and points to another engine when that fits better.
- It will disagree with you when the scope doesn't fit your time. The final decision is yours.
- Blender, Tripo AI, ElevenLabs and the grill skill are optional.

## Contributing

Edit the files in `skills/idea-to-game/`, then run `python3 scripts/build_standalone.py` to update the single-file version.

## Credits

The optional grill session uses [Matt Pocock's skills](https://github.com/mattpocock/skills). The design lenses are inspired by [Jesse Schell's Deck of Lenses](https://deck.artofgamedesign.com). This project is not affiliated with either.

[MIT License](LICENSE)
