# CLAUDE.md

## Project

This is the build system for **"Before You Say Yes"** (Volume 7 of "A System for Wealth That Lasts") by 0xABADDEED. It produces a 231-page trade paperback (6x9) from a markdown manuscript, through DOCX, to PDF.

## Repository Structure

```
src/                    Canonical manuscript (edit here)
scripts/                Build scripts (Node.js + Python)
assets/                 Generated icons, diagrams, visuals (54 total)
build/                  Build outputs (DOCX + PDF, latest + versioned)
dist/                   Distribution packages by channel
  gumroad/              Digital bundle (PDF + DOCX + cheat sheet)
  kdp/                  Amazon KDP (cover + interior PDF)
  vietnamese/           Vietnamese retail (Fahasa, Tiki)
docs/
  reference/            Handoff package, session state, voice fingerprint, cross-refs
  marketing/            Product copy, free sample, cheat sheet, launch plan
prompts/                Voice guides, design system, production checklist, continuity protocol
```

## Build Commands

```bash
npm install                    # First time only
npm run build                  # Full pipeline: icons + visuals + docx + pdf
npm run build:quick            # DOCX + PDF only (skip asset regeneration)
npm run icons                  # Regenerate 19 chapter icons + 4 diagrams
npm run visuals                # Regenerate 31 expansion visuals
npm run docx                   # Build DOCX from manuscript
npm run pdf                    # Convert DOCX to PDF (requires LibreOffice)
npm run covers                 # Generate cover + marketing PNGs
```

## Versioning

The build script reads `version` from `package.json` and writes both:
- `build/before_you_say_yes.docx` (latest, always overwritten)
- `build/before_you_say_yes_v{version}.docx` (versioned snapshot)

To bump version before a build:
```bash
npm version patch   # 7.0.0 -> 7.0.1
npm run build
git add -A && git commit -m "Build v7.0.1: [description of changes]"
```

## Writing Rules (absolute, zero tolerance)

- **No em dashes** (U+2014, chr 8212). Current count: 0. Must stay 0. Use commas, periods, colons, or parentheses instead.
- **No "Furthermore/Moreover/Nevertheless/It should be noted/One might argue/In conclusion"**
- **No "In Kurosagi..." framing.** Max 2-3 Kurosagi references total in the book.
- **No italic inside blockquote chassis sidebars or summary boxes**
- **SEA cases only.** Zero US cases. All named persons, places, dates, amounts must be Southeast Asian.
- **No prior series knowledge required.** V7 is standalone.

## Voice Modes

The book uses three voice modes. Read `prompts/V7_voice_fingerprint.md` for calibration passages.

1. **Guide** (Opening, Ch 1-2, Ch 18 Part B): First person occasionally. Warm, direct. Like an older sibling.
2. **Investigator** (Ch 3-17 case narratives): Third person. Documentary precision. Named persons, specific numbers. No editorializing.
3. **Teacher** (depth sections, practice scenarios, summary boxes): Introduces researchers by narrative, not citation.

## Sentence Patterns

- 60% short (12 words or fewer), 31% medium (13-25), 8% long (25+)
- 72% of paragraphs open with declarative statements
- Fragments only for emphasis at chapter closes: "Not you." "The structure was the trap."

## Design System

Read `prompts/design_system.md` for the full spec. Key rules:
- **Font:** Georgia. No font-weight on body text (cairosvg stretching bug).
- **Colors:** Brown #451A03, Gray #A8A29E, Amber #B45309, Fill #F0EFED, Card #F7F6F5
- **Page size:** 6x9 trade paperback (8640 x 12960 DXA)
- **Icon PNGs:** 3x resolution (1200x960 from 400x320 viewBox). `<style>text { stroke: none; }</style>` in all icon SVGs.
- **KDP spine:** page_count x 0.002252 inches

## Build Script Patterns (bugs to watch for)

These have bitten us before. Do not reintroduce them:

1. **Prefix matching:** Never use `startsWith('Part I')` or `startsWith('Chapter 1')` without a delimiter. `Part I` matches `Part II`, `Part III`, etc. Always match with colon: `startsWith('Part I:')` or use longest-first ordering.
2. **SVG text stroke:** The `<g stroke="...">` wrapper in icon SVGs applies stroke to ALL children including `<text>` elements, making text bold/scrambled. Always include `<style>text { stroke: none; }</style>` in icon SVGs.
3. **Numbered list counters:** Each distinct numbered list needs its own numbering reference in the docx library. A single shared reference makes all lists continue from the same counter. Detect list boundaries by looking backward past `category_header` and `bold_line` elements.
4. **cairosvg font-weight:** `font-weight` on Georgia text causes visible stretching in cairosvg PNG output. Only use font-weight on icon label text, never on diagram body text.
5. **LibreOffice vs Word:** Spacing and line-break decisions differ. Always spot-check the PDF visually after conversion, not just the DOCX.

## Manuscript Structure

The manuscript is at `src/before_you_say_yes.md`. It parses as:
- `# Heading` -> Chapter (page break + icon), Part (page break + illustration), or Section title (Appendix, Also By)
- `## Heading` -> H2 subheading. Some trigger page breaks (see build script `needsPageBreak`).
- `> CHASSIS #N:` blockquote -> Chassis sidebar card (left amber border)
- `> **WHAT THIS CHAPTER TAUGHT YOU**` blockquote -> Summary box (thin gray border)
- `1. Item` -> Numbered list (no background shading)
- `**Category-name (question)**` -> Category header (amber left border + warm fill)

## Content Spec Protocol

For any task producing 500+ words, expansion/revision passes, new chapters, translation work, or docx builds: draft a Content Spec first (task, inputs, voice, constraints, deliverable, failure modes, acceptance check). See `prompts/book_production_checklist.md`.

## Distribution Channels

| Channel | Directory | Format | Notes |
|---------|-----------|--------|-------|
| Gumroad | dist/gumroad/ | PDF + DOCX + cheat sheet HTML | Primary digital, $19.99 / $29.99 premium |
| Amazon KDP | dist/kdp/ | Interior PDF + full-wrap cover PNG | Paperback. Spine = pages x 0.002252" |
| Vietnamese retail | dist/vietnamese/ | Translated manuscript + local format | Fahasa, Tiki. Arial font (Georgia breaks Vietnamese diacritics) |

## Current Specs

| Metric | Value |
|--------|-------|
| Words | ~54,900 |
| Pages | 231 |
| KDP Spine | 0.520" |
| Chapters | 18 (Opening + Ch 1-18) |
| Parts | 6 |
| Appendices | 4 (A-D) |
| Visual elements | 54 (19 icons + 4 diagrams + 31 expansion) |
| Chassis sidebars | 21 |
| Summary boxes | 18 |
| Test-yourself sections | 6 |

## Requirements Ledger

| ID | Requirement | Status |
|----|-------------|--------|
| RL-V7-01 | Kurosagi secondary, max 2-3 refs | PASS |
| RL-V7-02 | Hair wash as structural framework | PASS |
| RL-V7-03 | Thesis: legitimate structures become fraud | PASS |
| RL-V7-04 | Three voice modes (Guide/Investigator/Teacher) | PASS |
| RL-V7-05 | Zero prior series knowledge required | PASS |
| RL-V7-07 | Audience: young professional/family member | PASS |
| RL-V7-08 | 21 chassis sidebars in case chapters | PASS |
| RL-V7-09 | SEA cases only, zero US cases | PASS |
| RL-V7-10 | Named persons, places, dates, amounts | PASS |
| RL-V7-11 | Chapter word targets met | PASS |
| RL-V7-12 | Depth layer: 18 sections, 19 researchers | PASS |
| RL-V7-13 | Current events: FTX, Wirecard, AI, compounds | PASS |
| RL-V7-14 | Reader experience: summaries, scenarios, glossary | PASS |
