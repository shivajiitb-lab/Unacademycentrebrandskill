# Unacademy Design Skills

The **Unacademy Centre** skill creates campaign graphics in code. It includes the retail brand guidance, two logo lockups, four square layouts and a sample brief.

![Four Early Bird layouts](preview.png)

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

Internal previews can use Averta PE Trial Regular, Semibold and Bold. Keep Averta Demo PE Cutted Demo Regular and ExtraBold alongside them for lines containing unsupported characters. The renderer reports substitutions within Averta and stops if no configured face covers the text. The example image uses Averta Demo PE. Replace the sample brief before creating a campaign.

## Results and centre information

Keep the private library outside this repository. The skill reads a local 2026 index for single portraits, exam groups, rank lists, national figures and branch contacts. See [skill guidance](unacademy-centre/SKILL.md) for data handling and design choices.

## Maintaining this repository

Edit the unacademy-centre folder, test the renderer and rebuild the ZIP with the folder at its root before sharing an update. The Unacademy name and logos belong to their respective owners. Public access to this repository does not grant permission to use the brand.
