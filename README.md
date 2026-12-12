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

For final artwork, omit `--preview`. Set `UNACADEMY_FONT_DIR` to a private folder with licensed Averta Std Regular, Semibold and Bold files (.otf or .ttf). The renderer also checks common installed font folders. It lists missing weights and stops before writing final images. With `--preview`, missing weights trigger a draft with a `-preview` filename suffix. For internal evaluation, the renderer first looks for Averta PE Trial Regular, Semibold and Bold in the configured font folders. The renderer warns and uses Plus Jakarta Sans for lines with detected trial placeholder glyphs. Keep trial files local and out of production. To use Averta Demo PE, extract AvertaDemoPECuttedDemo-Regular.otf and AvertaDemoPE-ExtraBold.otf locally into the folder specified by `UNACADEMY_FONT_DIR`. Regular covers body and semibold text, and ExtraBold covers headings. Without both demo files, drafts use Plus Jakarta Sans. Keep commercial fonts out of Git and the ZIP.

Copy the example JSON and replace all campaign details before using it for another offer. The preview uses Plus Jakarta Sans. See [the skill](unacademy-centre/SKILL.md) for Averta Std setup and palette choices.

## Maintaining this repository

Edit the unacademy-centre folder, test the renderer and rebuild the ZIP with the folder at its root before sharing an update. The Unacademy name and logos belong to their respective owners. Public access to this repository does not grant permission to use the brand. The bundled font has its own [licence](unacademy-centre/assets/OFL.txt).
