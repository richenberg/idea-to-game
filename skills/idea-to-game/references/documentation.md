# Stage 7: Documentation and grill

You write; the user reviews. A short document that gets read is worth more than a long one.

## Order

1. Create the folder and repository, if they don't exist yet.
2. Write `_docs/README.md`, `_docs/STATE.md` and `_docs/GDD.md` with what is already decided.
3. Run the grill.
4. Update the GDD, glossary and ADRs with the results.

## Grill

A grill is an interview that hunts for holes in the plan before they become rework.

### With Matt Pocock's skill

Check whether `grill-with-docs` is installed. If not, explain what it is, ask permission and install it. Confirm the current command at https://github.com/mattpocock/skills. As of December 2026:

- Claude Code: `claude plugin install mattpocock-skills@claude-plugins-official`
- Other agents: `npx skills@latest add mattpocock/skills`, including `setup-matt-pocock-skills` in the selection

Use only one method, or every skill appears twice.

**These skills are started by the user; you can't trigger them.** Guide them like this:

> Type `/setup-matt-pocock-skills` (only once in this project). When it finishes, type `/grill-with-docs` and tell me: "grill _docs/GDD.md". If the command doesn't show up, restart the agent.

During setup, suggest local files for tasks if they don't use GitHub Issues, and make sure `_docs/` is chosen as the documents folder, with ADRs in `_docs/adr/`. The default may be `docs/`; two documentation folders would confuse everyone.

### Without the skill

If it can't be installed, do it yourself: one question at a time, always with your recommended answer, until no doubt remains that would change the MVP. Cover:

- What happens when the player does the opposite of what you expect?
- Is there a dominant strategy that makes the rest pointless?
- What do they do in the first minute, with no instructions?
- What happens on pause, close, lost connection or window resize?
- Which part have you never built, and how could we test it in a day?
- What goes first if the deadline is cut in half?

With beginners, don't ask purely technical questions: decide, explain in one sentence and record it.

## Templates

All project documents live in `_docs/`. The underscore keeps the folder at the top of the list, where beginners find it.

### _docs/README.md

In the user's language, listing only files that exist. Link to it from the project's main `README.md`.

```markdown
# Where to find things
- **STATE.md**: where we stopped and what comes next. Start here.
- **GDD.md**: what the game is.
- **adr/**: important decisions and why we made them.
- **../GLOSSARY.md**: the names we use for things in the game.
- **../visual-library/prompts.html**: open in the browser to generate the game's images.
- **../visual-library/**: colors, references and art.
- **../audio-library/**: sound direction.
```

### _docs/STATE.md

```markdown
# Project state
- Current stage:
- Mode: full | quick | rescue
- User's language:
- Last thing done:
- Next step:
- Open questions:
- Unconfirmed assumptions:
```

### _docs/GDD.md

Two pages at most. A GDD is the document that describes the game.

```markdown
# [Working title]
**One-line pitch:**
**Genre / camera / platform / goal:**
**Languages:** at launch / later
**Main feeling:**
**Twist:**
**What it is not:**

## Loop
- 30 seconds:
- 10 minutes:
- Long term:

## Rules
Controls, victory, defeat, risk and reward.

## World and characters

## Look and sound
Summary; details in visual-library/BIBLE.md and audio-library/SOUND.md.

## MVP
- [ ] item

## Later (outside the MVP)

## Risks
| Risk | How to test it early |
```

### GLOSSARY.md

One name per concept, used the same way in conversation, documents and code.

```markdown
**Wave**: group of enemies that spawn together. Code: `Wave`. Avoid: horde, round.
```

### _docs/adr/0001-title.md

An ADR records a decision and its reason. Create one only when the decision is hard to undo, not obvious, and had a real alternative. Typically: engine, visual style, save format, multiplayer.

```markdown
# 0001: Use Three.js
- Date:
- Context:
- Decision:
- Rejected alternatives and why:
- Consequences and accepted risks:
```

If the grill skill puts the glossary or ADRs elsewhere, follow its paths and don't duplicate them.

### Instructions for the AI

Create `AGENTS.md` at the root (or `CLAUDE.md`, depending on the tool) in 30 lines or fewer: what the game is, commands to run and test, where the documents are, code rules and "read _docs/STATE.md before starting".
