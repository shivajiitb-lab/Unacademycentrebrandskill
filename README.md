# Unacademy Design Skills

The **Unacademy Centre** skill creates campaign graphics in code. It includes the retail brand guidance, two logo lockups, four square layouts and a sample brief.

![Unacademy Centre](unacademy-centre/assets/colour.png)

## Install

Download [the Centre skill ZIP](https://github.com/shivajiitb-lab/Unacademycentrebrandskill/raw/refs/heads/main/unacademy-centre.zip). Keep the contents of the unacademy-centre folder together.

- **Codex** — Extract into ~/.agents/skills/ and invoke with $unacademy-centre.
- **Claude Code** — Extract into ~/.claude/skills/ and invoke with /unacademy-centre.
- **Claude.ai** — Upload the skill ZIP from Plugins or Customize → Skills.

Example prompt

> Use the Unacademy Centre skill to design four 1080 × 1080 creatives from the attached offer brief. Preserve the terms and export PNGs.

## Render locally

From the repository root with Python 3 and Pillow 10 or later, run

    python -m pip install "Pillow>=10"
    python unacademy-centre/scripts/render.py unacademy-centre/assets/early-bird.json renders --preview

Set `UNACADEMY_FONT_DIR` to a private folder containing Averta OTF or TTF files. No fonts are distributed with the skill. Final artwork requires licensed Averta Std Regular, Semibold and Bold. Omit `--preview` for final artwork.

Internal previews require upright Averta PE Trial Regular, Semibold and Bold or the complete Averta Std set. Supply a separate upright `Averta-Regular.ttf` alongside the trials to reproduce the approved fallback for lowercase x, 2, % and the straight apostrophe. The renderer adjusts stroke thickness, height and spacing separately for each glyph in Regular, Semibold and Bold. Other missing characters use Averta Regular in Regular when available or the corresponding Segoe UI weight on Windows. The renderer checks each character and stops if it cannot render the text. Never use synthetic slants or italic styles. Replace the example brief before starting another campaign.

Large offer headlines use a vertically centred percent sign at 72% of the numeral size. Body text and terms keep their normal size.

## Results and centre information

Keep the private library outside this repository. The skill reads a local 2026 index for single portraits, exam groups, rank lists, national figures and branch contacts. See [skill guidance](unacademy-centre/SKILL.md) for data handling and design choices.

## Maintaining this repository

Edit the unacademy-centre folder, test the renderer and rebuild the ZIP with the folder at its root before sharing an update. The Unacademy name and logos belong to their respective owners. Public access to this repository does not grant permission to use the brand.
