"""Build idea-to-game.md, the single-file version, from the skill folder."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / "skills" / "idea-to-game"
PARTS = {
    "questions": "Part A: Questions",
    "modules": "Part B: Modules",
    "tech": "Part C: Tech",
    "setup-and-rescue": "Part D: Setup and rescue",
    "documentation": "Part E: Documentation",
    "visual-library": "Part F: Visual Library",
    "prompt-board": "Part G: Prompt board",
    "audio": "Part H: Sound",
    "prototype-and-juice": "Part I: Prototype and juice",
    "beauty-pass": "Part J: Beauty pass",
}
INTRO = (
    "# Idea to Game\n\n> **How to use:** attach this file to an AI conversation and write: "
    '"Follow this guide and help me make my game."\n'
)

main = (SKILL / "SKILL.md").read_text(encoding="utf-8")
main = re.sub(r"\A---.*?\n---\n+", "", main, flags=re.S)
main = main.replace("# Idea to Game\n", INTRO, 1)
main = main.replace(
    "Read the listed file only when you reach its stage.",
    "Use the listed part, further down in this file, when you reach its stage.",
)
sections = [main]
for name, title in PARTS.items():
    text = (SKILL / "references" / f"{name}.md").read_text(encoding="utf-8")
    sections.append(re.sub(r"\A# .*\n", f"# {title}\n", text))

template = (SKILL / "assets" / "prompt-board.html").read_text(encoding="utf-8")
sections.append(f"# Part K: Prompt board template\n\n```html\n{template.strip()}\n```")

result = "\n\n---\n\n".join(s.strip() for s in sections) + "\n"
for name, title in PARTS.items():
    result = result.replace(f"`references/{name}.md`", title).replace(f"`{name}.md`", title)
result = result.replace(
    "Copy `assets/prompt-board.html` from this skill", "Copy the template in Part K of this file"
)
(ROOT / "idea-to-game.md").write_text(result, encoding="utf-8")
print(f"idea-to-game.md: {len(result.split())} words")
