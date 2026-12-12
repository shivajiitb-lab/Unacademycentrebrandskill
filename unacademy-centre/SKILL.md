---
name: unacademy-centre
description: Design Unacademy Centre retail and digital creatives entirely in code from a campaign brief. Use for admissions, offers, educator announcements, course posters, learner results, centre directories, social graphics and size or colour variants following the Centre retail design guide.
---

# Unacademy Centre

Build the final composition in code. Use the supplied logo assets and approved images directly. No Figma or generative imaging is needed. Treat campaign examples as references. Never carry sample claims, discounts, dates, locations, seats or legal terms into a new campaign without support in the brief.

## From prompt to artwork

1. Identify format, audience, exam, primary message, proof or benefit, action and any mandatory qualifiers. Preserve the exact meaning of supplied claims and terms. Flag expired offers. For missing commercial details use a clearly marked draft or ask when essential. Default to 1080 × 1080 for an unspecified square post.
2. Choose one dominant idea. For multiple directions vary reading order, alignment, scale and spacing as well as colour. A benefit-led layout and a price-led layout should read differently at thumbnail size.
3. For a square discount campaign, copy assets/early-bird.json into the current project and replace every field. Use two short strings in benefit that also read as one sentence after exam. Prefix, value and suffix form the offer. Include any required footnote markers. From the skill folder run the following with project paths and Python with Pillow 10+ (the Codex bundled Python includes Pillow).

    python scripts/render.py PATH_TO_BRIEF.json OUTPUT_DIRECTORY

   The four PNGs use fixed output names. Choose a fresh output directory. For new compositions, long text, regional scripts or other ratios, copy and adapt the drawing functions in scripts/render.py, point A at the skill assets and reflow for the target dimensions. The script is a square offer example. For other campaigns remove irrelevant offer fields and design around the actual message. Never stretch a finished square.
4. Inspect each render at full size and in a small preview. Check logo space, legibility, text boundaries, overlapping lines, rings behind copy, CTA alignment and every number and qualifier against the brief. Reflow cramped text before reducing type. Deliver final images and reproducible source with the brief. Disclose any type substitution.

## Brand decisions

Based on Retail Design_Guidelines.pdf, pp. 3–12 and 27–35, and the supplied Early Bird example.

- Use assets/colour.png on white or pale blue and assets/white.png on blue. Both primary Centre lockups come from p. 27. Keep the full lockup proportional, isolated and clear. No adjoining labels, effects, recolouring or busy backgrounds. Raster masters are 705 px wide. For large print obtain the full-resolution master.
- Use Averta Std for English and Poppins for supported regional scripts. Regular, Semibold and Bold only. For English finals use licensed Averta Std Regular, Semibold and Bold. Set UNACADEMY_FONT_DIR to a private folder containing the three OTF or TTF files, or install them locally. The renderer checks that folder, assets and common system font folders for Averta filenames and verifies internal names. Keep licensed fonts outside Git, ZIPs and shared source. If any weight is missing, identify it and use --preview only for drafts. For internal type evaluation prefer the complete upright Averta PE Trial Regular, Semibold and Bold set. Use only upright Averta in English artwork. Never use italic, oblique, slanted or synthetic styles. The trial can replace characters such as 2 and % with o. Use standalone upright Averta-Regular.ttf only for missing characters in internal previews. Use measure and paint for mixed runs and disclose the fallback. If no Averta face supports the line, stop and identify the missing text. Never change a rank, name or qualifier to fit a font. Disclose the actual faces and keep the -preview filename suffix. For custom layouts call check_fonts() before drawing or check_fonts(allow_preview=True) for drafts. For regional text use script-aware shaping and check glyph coverage.
- Use the printed hex labels on pp. 5 and 29 by default. Backgrounds are blue #2678BE, ice #E7F0FA or white. Main type is white, blue or slate #3C4A54. Use gold #FFD768 sparingly for contrast on blue. Light blue #92C5EA is for restrained details. Reserve green #00B375 for the CTA. The guide suggests roughly 50–60% background, 30% primary type and 5–10% secondary accents.
- Page 29's rendered digital chips differ from their labels. If explicitly matching the visual chips use sampled blue #2D81F7, green #08BD80, light blue #70AAFC, ice #E7F0FA, warm accent #FFC370 and slate #3C4852 as one set. For print the displayed CMYK values in that order are 83/48/0/0, 79/0/74/0, 40/11/0/0, 8/2/0/0, 0/15/70/0 and 76/60/50/36. Confirm trim, bleed, profile and resolution before calling a file press-ready.
- In large offer headlines, set the percent sign at 72% of the numeral font size. Centre it vertically on the visible height of the digits and leave a small gap (0.023 em). Keep ordinary percentages in body copy and terms at text size.
- Keep a quiet field, even outer margins and strong typography. Use subtle concentric arcs or rules at the edges. Avoid headline effects, extra badges and coloured highlight panels. A fine unfilled coupon outline is optional for offers. CTA padding is twice as large horizontally as vertically. Corner radius is one tenth of the shorter side.
- Capitalise IIT JEE and NEET UG. Spell out Unacademy. Use “and” in sentences. Use ₹ for cash, 12-hour time and MM/DD for short numeric dates. Preserve explicit years and unambiguous month names where relevant. Keep approved legal wording intact.
- For educator creatives keep names adjacent, use consistent tones, black shirts with intact glyphs, headroom and light circular backgrounds. Use approved brand icons only. For schedules use simple line separators.

## Local results and centres

For 2026 results or contact details, load ~/Documents/Codex/Unacademy Centre Library/2026/index.json when available. Resolve paths relative to that directory. Use results for individual portraits and groups for exam-specific transparent grids. Match each cell to the ordered photo list within the same exam. Labelled sheets are internal references. Preserve exam, year, programme, rank qualifiers and source footnotes. Never infer centre attribution. Check flagged contacts, claim approval and portrait permissions before external publication. Keep learner files and records private and separate from public skill packages.

Choose the result format from the brief. For a single learner, keep the name, exam, year and exact rank or score together. Include the approved portrait when requested. For multiple learners, use a group grid or a compact name and rank list. For a national claim use the claims entry with its metric, scope and original qualifier. Do not sum overlapping score bands or describe qualifiers as selections. For local work match the exact branch in centres, check the flag and keep the contact details separate from any national claim. If the private library is missing, request the relevant records or an approved brief.
