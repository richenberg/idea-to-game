# Questions for stages 1 to 4

★ = essential, also used in quick mode. Ask the others only when the answer can't be inferred. The options are starting points: adapt them to what the user already said.

## Stage 1: Seed

**★ 1. The game in one sentence.** If it comes out muddled, rewrite it in 3 versions and let them pick. Formula: "You are [who] who [does what] to [goal], but [obstacle]."

**★ 2. Genre.** Suggest from the pitch. Examples: platformer, shooter, bullet hell, survivors-like, roguelike, puzzle, idle, cozy/simulation, tower defense, RPG, horror, racing, visual novel, desktop companion.
- If it mixes more than two genres, ask which one leads.

**★ 3. Goal.** Learning, portfolio, jam, free release or commercial.
- Learning or jam: prioritize finishing fast.
- Commercial: ask about platform and audience. Mention that stores have their own rules, including disclosure of AI-made content, and check the current ones.

**4. Platform.** Browser, PC, mobile or console. Recommend browser for experiments and jams: sharing is just a link.

**★ 5. Languages.** In which languages will players read the game? This is separate from the language of this conversation.
1. **The user's language only:** right for learning, a local jam or a local audience.
2. **The user's language and English:** recommend for a public or commercial release.
3. **English only:** simplest way to reach more people, if they can review the text.
4. **More languages:** decide after launch, based on where players come from. Prepare for it now.

- Whatever the answer, prepare the code for translation from the start; see `tech.md`. Adding it later means hunting for text across the whole project.
- Suggest symbols and icons where they are clear: less text means less to translate.
- Story-heavy games: warn that every line multiplies by the number of languages.

## Stage 2: Feeling

**★ 6. What should the player feel?** Tension, calm, power, curiosity, laughter, fear, affection. Pick one main feeling; it breaks ties in later decisions.

**7. Tone and mood.** Dark, gothic, cheerful, melancholic, absurd, cozy. Also suggest one unexpected contrast, such as cute with horror.

**8. References.** Two or three games, films or places, and **what exactly** they like about each. Borrow the feeling or the mechanic; don't copy characters, names or art.

**9. World.** Where, when and at what scale. Suggest something that fits the tone and is cheap to build: one well-made place beats ten empty ones.

**10. Protagonist.** Who they are, what they want and what stands in the way. Skip for abstract games.

**★ 11. What is the game NOT?** Suggest three limits that protect the scope, such as "no multiplayer", "no open world", "no long story".

## Stage 3: Gameplay

**★ 12. Camera.** Recommend based on genre, time and art skills.

| Camera | Fits | Cost |
|---|---|---|
| Side view | Platformer, fighting, metroidvania | Low |
| Top-down | Shooter, survivors, bullet hell | Low |
| Fixed screen | Puzzle, idle, cards, desktop | Very low |
| Isometric | Strategy, RPG, management | Medium |
| Third person | Adventure, 3D action | High: camera and animation |
| First person | Horror, FPS, exploration | Medium to high: environments |

**★ 13. 30-second loop.** What does the player repeat constantly? Write it as action → reaction → reward → reason to repeat. Propose 2 or 3 versions.
- Test: would it be fun with gray cubes, no story and no art? If not, improve it before moving on.

**14. Long loop.** What changes after 10 minutes, 1 hour and 1 week? For a jam, 10 minutes is enough.

**★ 15. Risk and punishment.** What can the player lose, and what do they gain by taking risks?
- Cozy: no defeat; the cost is time or opportunity.
- Action: restart within seconds.
- Roguelike: lose the run, keep knowledge or upgrades.
- Horror: lose resources or safety. Dying too often kills the fear.

**★ 16. Twist.** What is the single change from similar games? Propose three, each altering **one rule** of the genre rather than just the theme.

**17. How it teaches and how it ends.** Suggest teaching through the first level, with no wall of text. Define victory, defeat or end of session.

**Modules.** Open `modules.md` and use only what matches the genre.

## Stage 4: Look and scope

**★ 18. Team and time.** Solo or with whom? How many **real** hours per week? What can they already do?

**★ 19. Art technique.** How is the art made? Recommend based on camera, tone and skills.

| Style | Good when | Watch out |
|---|---|---|
| Pixel art | 2D, small team | Frame-by-frame animation is slow work |
| Vector/illustrated 2D | Puzzle, cozy, mobile | Keeping the line consistent across assets |
| Voxel | First 3D game | Looks generic without strong palette and light |
| Low poly/stylized 3D | Best value in 3D | Needs consistent palette and lighting |
| Rounded cartoon 3D | Colorful action, mobile | Depends on good animation |
| HD-2D | RPG, nostalgia | Combines 2D and 3D workloads |
| Realistic | Team with dedicated artists | Expensive, and every flaw shows |

- "I want it to look like [famous game]": identify the appeal (proportion, color, light) and propose an original version.
- Realistic and solo: disagree and offer stylized with good lighting.

**★ 20. Aesthetic.** What should it look like? Technique and aesthetic are separate choices: pixel art can be gothic or candy-colored. Offer 3 or 4 that fit the tone, and show images or color samples when you can.

| Aesthetic | Usually brings |
|---|---|
| Colorful and cheerful | Saturated palette, round shapes, bright light |
| Pastel and cozy | Soft colors, low contrast, warm light |
| Gothic | Black, deep red and purple, pointed shapes, candlelight |
| Dark and gritty | Muted colors, worn materials, heavy shadow |
| Neon or cyberpunk | Dark background, few glowing colors |
| Retro | Limited palette, look of a specific era |
| Minimalist | Few shapes, two or three colors, empty space |
| Surreal | Strange proportions, unexpected color combinations |

- Suggest one unusual combination too, such as cute characters in a gothic world.
- Ask for one thing they do **not** want to see.
- This is a starting point; the Visual Library turns it into 3 concrete directions.

**★ 21. Intensity.** How far do violence, gore and scares go? Skip if the game clearly has none.
1. **None:** enemies vanish or fall asleep.
2. **Cartoon:** stars, smoke, colored splashes.
3. **Moderate:** some blood, no detail.
4. **Gore:** explicit blood and dismemberment.

- Recommend the lowest level that still delivers the main feeling: it widens the audience and costs less art.
- Explain that gore and other mature content raise the age rating and may limit stores, ads and videos. Check the current rules.
- If gore is central, suggest an option to reduce it.

**★ 22. MVP.** The smallest version that already shows the fun: one level, one enemy, one full cycle. Propose it yourself and list everything left out under "later".

**23. Budget and assets.** What will be made, bought, AI-generated or taken from free packs. Remind them to keep the license of every item.

**Feasibility check.** Add up honest estimates for the MVP, double them and divide by weekly hours. If it exceeds the deadline, or about 3 months for a first game, cut before continuing and show what you would cut.

## Lenses for getting unstuck

Use one when the idea feels flat or contradicts itself. The full set is Jesse Schell's Deck of Lenses: https://deck.artofgamedesign.com

- **Toy:** is it fun to play with even without a goal?
- **Surprise:** what won't the player expect?
- **Curiosity:** what question stays in their head?
- **Choice:** is there a real decision, or is one option always best?
- **Skill:** what does the player do better after an hour?
- **Harmony:** do art, sound, rules and story reinforce the same feeling?
- **Cut:** if only one mechanic could stay, which one?
