# Prompt board

A page the user opens in the browser, with one card per image the game needs: what it is for, what to attach, the finished prompt with a copy button, the file name and an approval checkbox. They generate each image in the tool of their choice and see progress. Nobody has to write a prompt.

Make it for every game that uses AI-generated images. If you can generate images yourself, offer to, and still make the board: it keeps the prompts and the order.

## Making it

1. Finish the style bible first. The board only repeats decisions already made.
2. Copy `assets/prompt-board.html` from this skill to `visual-library/prompts.html` in the project. Don't rewrite it from scratch.
3. Edit only the colors and font in `:root` and the block between the EDIT marks: texts in the user's language, palette, fixed blocks, and `BOARD`. Replace every `[bracket]`.
4. Set `lang` on the `<html>` tag, open the page to check it, and tell the user how to open it (double-click the file).

If you can't create files, give the same cards in the chat, one group at a time.

## What goes in

Take the list from the MVP inventory in `visual-library.md`. Suggested order:

1. **Style anchors:** hero from all sides, then size lineup with hero, enemies and objects side by side.
2. **Target scene** in the game's camera.
3. **MVP characters:** poses for the hero, then one sheet per enemy.
4. **World:** ground, main building or obstacle, props.
5. **Interface:** one complete screen, then loose pieces, then icons.
6. **Effects.**
7. **Later:** everything outside the MVP, in its own phase. Write these prompts only when the first group is approved, because the style may still change.

Start with 5 to 15 cards. A wall of 60 makes people quit.

Each card has:
- **title** and **use:** plain words saying what the image is for in the game;
- **file:** the inventory name without extension, such as `refs/hero-anchor`. When the user saves the image with that name, it appears on the card;
- **attach:** the approved image to copy the style from. Every card has one except the first anchor;
- **prompt:** only the subject. The template adds style, colors, background and format.

## Writing the prompts

- Write in English and in full sentences. Describe what should appear, more than what shouldn't.
- **Same words, same character.** Put each character's description in a constant and reuse it. Never paraphrase it.
- **Sheets with a fixed count:** "four views in one row, same scale, not overlapping" or "eight icons in a grid of four columns and two rows".
- **Separable background:** plain and flat, for anything that will be cut out or modeled. Save glow, blur and mist for scenes.
- **Protect the gameplay:** reserve the danger color, ask for low-contrast ground and for silhouettes readable at small size.
- **Growth, damage or rarity:** ask for all the states in one image, so they match.
- **Season, night or variation:** use `edit` on the approved scene instead of generating again.
- **Interface:** ask for a mockup over a blurred game scene, with empty text areas. Asking for loose pieces on gray first tends to come out flat. Real text is added in the game.
- Avoid descriptions that match a famous character, and never name brands, games or living artists.

## Using it with an image generator

Any generator that accepts reference images works. Ask which one they use and check its current limits.

**Nano Banana (Google Gemini):** a good suggestion for beginners, because it understands plain sentences, takes several reference images and edits an existing image by instruction.
- Attach one or two approved images rather than all of them, and say what each is for: "first image: character; second image: scene style".
- Set the aspect ratio in the app when it offers the option, and keep it in the prompt too.
- To fix a detail, ask for the change on the same image instead of starting over. If it drifts after several edits, start a new chat with the anchor attached.

**Midjourney, ChatGPT, Stable Diffusion, Flux and others:** same board. Adapt the aspect ratio and reference format to the tool.

Transparent background varies by tool and plan. If it isn't available, keep the plain background and remove it later.

## Keeping it alive

- The checkboxes are saved only in the user's browser; you can't see them. The button at the bottom copies the approved list: ask them to paste it, or check which files exist and ask what they approved.
- Then set `ok: true` on those cards, update `INVENTORY.md`, and write the next group.
- When an image comes out wrong, ask what bothers them, fix the prompt **in the board** and say what you changed. Fix it in the fixed block if the same mistake would repeat on other cards.
- After two bad attempts on the same card, simplify the subject or split it in two.
- If an anchor changes, warn which approved images no longer match.
