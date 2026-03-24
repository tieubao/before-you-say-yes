# Book Production Checklist
## A System for Wealth That Lasts — Series Standard

*Every volume follows this checklist. Skip nothing. The order matters.*
*Last updated: March 2026 (after V5 production)*

---

## PHASE 0: PRE-PRODUCTION

### 0.1 Manuscript readiness
- [ ] Manuscript exists as a single markdown (.md) file
- [ ] Word count confirmed (target: 30,000-155,000 depending on volume)
- [ ] All content is final (no placeholder text, no TODO markers)
- [ ] Voice rules applied and verified:
  - [ ] Zero em dashes
  - [ ] No "in the manga" (V4/V5 only)
  - [ ] Wisdom-sharing tone (see `wisdom-sharing-style.md`)
  - [ ] Volume-specific voice addendum applied if exists

### 0.2 Structure verification
- [ ] Markdown follows expected patterns (see `book_build_guide.md`)
- [ ] Every chapter/section has a heading at the correct level
- [ ] No orphaned content (text outside any section)
- [ ] Front matter defined: title, subtitle, epigraph, dedication
- [ ] Back matter defined: Author's Note, Also By, appendices

### 0.3 Requirements Ledger
- [ ] Volume-specific requirements documented in `content_spec_tool.md`
- [ ] All requirements have IDs (e.g., RL-V5-01)
- [ ] Word count minimums defined per section type
- [ ] Content completeness criteria defined (what must every chapter/case have?)

### 0.4 Environment setup
```bash
npm install docx                          # Node.js docx builder
pip install cairosvg Pillow matplotlib --break-system-packages  # Python visuals
# Verify LibreOffice is available
libreoffice --version
```

---

## PHASE 1: BUILD MANIFEST

Before generating anything, analyze the manuscript and produce a manifest.

- [ ] Parse manuscript structure: list every Part, Chapter, Section, Appendix
- [ ] Count elements: total chapters, total H3 subheadings, total appendices
- [ ] Identify icon candidates: one concept label per chapter/section
- [ ] Identify diagram candidates: which H3 subheadings benefit from a visual?
- [ ] Map diagram triggers: `{ 'Subheading text': 'diagram_filename' }`
- [ ] Define front matter text: title, subtitle, author, epigraph, dedication
- [ ] Define running header text (book title in spaced caps)
- [ ] Define Also By entries (other volumes in series)
- [ ] Confirm page size: 6x9 trade paperback (8640 x 12960 DXA)

**Output:** Build manifest document with all of the above.

---

## PHASE 2: VISUAL ASSET GENERATION

### 2.1 Chapter/section icons
- [ ] One SVG icon per chapter or major section
- [ ] Style: stroke-only, geometric, minimal, brown (#451A03)
- [ ] No fills (except white masking where needed for overlaps)
- [ ] Convert SVG to PNG at 3x resolution (output_width=800 typical)
- [ ] Naming: `{section_name}.png` in `png_icons/` directory
- [ ] Verify: no font-weight on Georgia text in SVG (cairosvg stretches it)

### 2.2 Inline diagrams
- [ ] Style: brown-only palette (#451A03 primary, #78716C gray, #B45309 accent)
- [ ] Light theme: white background
- [ ] Convert SVG to PNG at 3x resolution
- [ ] Calculate aspect ratio for each: `height / width`
- [ ] Record in `diagramAspects` lookup table
- [ ] Naming: `{diagram_name}.png` in `brown_diagrams/` directory

### 2.3 Title illustration
- [ ] One conceptual illustration for the title page
- [ ] Geometric, abstract, stroke-only, brown palette
- [ ] 200x200px display size in book (generate at 600x600 or 3x)

### 2.4 Cover
- [ ] Front cover: 1800x2700 px (6x9 at 300 DPI)
- [ ] Use `gen_series_covers.py` for series-consistent design
- [ ] Volume-specific visual element (see cover script for examples)
- [ ] Generate both PNG and PDF versions
- [ ] Back cover: same dimensions, blurb + series listing
- [ ] KDP full-wrap (if going to print): calculate spine from page count
  - Spine = page_count * 0.002252 inches (white paper)
  - Full width = 0.125 + 6 + spine + 6 + 0.125 inches

### 2.5 Visual QA
- [ ] Every icon renders cleanly at book size (~2.2 inches wide)
- [ ] Every diagram is readable at 6x9 page size
- [ ] No text cutoff, no overflow, no misaligned elements
- [ ] All aspect ratios recorded in diagramAspects table

---

## PHASE 3: BUILD SCRIPT DEVELOPMENT

Use `build_v5_book.js` as the template. Adapt, don't rewrite.

### 3.1 Script structure
- [ ] Load all image assets (icons, diagrams, title illustration)
- [ ] Parse manuscript markdown into structured elements
- [ ] Map diagram triggers to image files
- [ ] Record diagram aspect ratios
- [ ] Generate front matter (half-title, title page, copyright, dedication, TOC)
- [ ] Generate body content (chapters, sections, paragraphs, images)
- [ ] Generate back matter (appendices, author note, also-by)
- [ ] Pack to DOCX

### 3.2 Front matter checklist
- [ ] Half-title page (title only, centered)
- [ ] Title page with title illustration
- [ ] Copyright page with:
  - Book title + subtitle
  - Copyright line: "Copyright © [year] 0xABADDEED. All rights reserved."
  - Series line: "Volume N of A System for Wealth That Lasts"
  - Reproduction restriction
  - Fair use / attribution statement (if referencing external works)
  - Edition line
- [ ] Dedication page
- [ ] Table of Contents (auto-generated from parsed elements)

### 3.3 Body content rendering
- [ ] Chapter/section titles: H1, page break before, icon after
- [ ] H3 subheadings: H2 style, keepNext, diagram injection after if triggered
- [ ] Body paragraphs: Georgia 11pt, line spacing 312 (1.3x)
- [ ] Bold text: inline bold runs (not separate paragraphs unless tier labels)
- [ ] Blockquotes: left border, gray fill, italic
- [ ] Numbered lists: indented, smaller spacing
- [ ] Images: centered, calculated height from aspect ratio, proper spacing

### 3.4 Design system compliance
- [ ] Font: Georgia everywhere (body, headings, captions, page numbers)
- [ ] Colors: #451A03 (primary), #92400E (secondary), #B45309 (accent), #1C1917 (body), #A8A29E (muted), #78716C (gray)
- [ ] Page: 6x9 (8640 x 12960 DXA)
- [ ] Margins: top 0.9", bottom 0.9", inside 0.8", outside 0.7"
- [ ] Running header: book title in spaced caps, 8pt, gray
- [ ] Page numbers: centered footer, 9pt, gray, thin top border
- [ ] No font-weight issues in SVG (cairosvg + Georgia = stretching)

### 3.5 Common mistakes to avoid
- [ ] Never hardcode diagram heights (always calculate from aspect ratio)
- [ ] Always check `fs.existsSync()` before loading images
- [ ] Use `SectionType.CONTINUOUS` for body section (avoids extra page break)
- [ ] Smart quotes: clean escaped characters from markdown before building
- [ ] Blockquotes: strip `> ` prefix before creating paragraph text
- [ ] Explicitly set page size (docx-js defaults to A4, not 6x9)

---

## PHASE 4: BUILD + VALIDATE

### 4.1 Build
```bash
node build_vN_book.js                    # Generate DOCX
```
- [ ] Build completes without errors
- [ ] DOCX file size is reasonable (3-5 MB typical for 200-800 pages)
- [ ] Element count and paragraph count logged and verified

### 4.2 Convert
```bash
libreoffice --headless --convert-to pdf output.docx
```
- [ ] PDF conversion succeeds
- [ ] Page count matches expectations

### 4.3 Validate
```bash
python3 /mnt/skills/public/docx/scripts/office/validate.py output.docx
pdfinfo output.pdf | grep Pages
```

### 4.4 Visual spot-check (minimum 10 pages)
- [ ] Title page: title, subtitle, illustration, author, series line
- [ ] Copyright page: all required text present
- [ ] TOC: all entries present, no duplicates
- [ ] First chapter: icon renders, accent bar present, text flows correctly
- [ ] A diagram page: image renders at correct size, no stretching
- [ ] A blockquote page: left border, gray fill, italic text
- [ ] Last chapter: content complete, no truncation
- [ ] Author's Note: present and complete
- [ ] Page numbers: present, centered, correct sequence
- [ ] Running headers: present in body, absent in front matter

---

## PHASE 5: REQUIREMENTS AUDIT

Run against the volume-specific Requirements Ledger.

### 5.1 Automated checks
```python
# Word count per section (if minimums defined)
# Terminology compliance (banned words, required terms)
# Structural completeness (every chapter has required subsections)
# Voice rules (em dashes, banned phrases)
# Cross-reference integrity (no references to other volumes)
# Image count verification (icons, diagrams, etc.)
```

### 5.2 Manual checks
- [ ] Every requirement in the ledger passes
- [ ] Before/after table for any revision pass
- [ ] Word count totals match expectations

---

## PHASE 6: IP REVIEW (if referencing external works)

- [ ] Zero reproduction of copyrighted material (no dialogue, artwork, panels)
- [ ] All plot details paraphrased, not quoted
- [ ] Original analytical framework is the book's contribution
- [ ] Character names used only for analytical clarity (fair use)
- [ ] Copyright page has fair use / non-affiliation statement
- [ ] Cover has no IP-dependent branding (no "Based on X")
- [ ] Count branded references (should be minimal, all in analytical context)
- [ ] Verify terminology: "the series" not "the manga"
- [ ] No IP names in section headers or TOC

---

## PHASE 7: PACKAGING

### 7.1 Gumroad package
- [ ] Main book PDF
- [ ] Main book DOCX (premium tier)
- [ ] Companion materials (standalone PDFs, if any)
- [ ] Cover image (PNG)
- [ ] README.txt with contents list
- [ ] Zip all files, verify zip opens correctly

### 7.2 KDP package (if applicable)
- [ ] Interior PDF (validated, correct page size)
- [ ] Front cover (1800x2700 minimum for ebook)
- [ ] Full-wrap cover for paperback (calculated spine)
- [ ] ISBN assigned (Bowker or KDP free)
- [ ] Categories selected (2-3)
- [ ] Keywords selected (up to 7)
- [ ] Description written (4000 chars max)

### 7.3 Marketing materials
- [ ] Free sample PDF (standalone, email-gated)
- [ ] Lead magnet PDF(s) (standalone, email-gated or ungated)
- [ ] Social graphics (1080x1080 Instagram, 1200x628 Twitter)
- [ ] Product description copy (Gumroad + KDP versions)
- [ ] Email course or drip sequence (if applicable)
- [ ] Content calendar (social post schedule)

### 7.4 Cover generation
```bash
python3 gen_series_covers.py   # Regenerates all 5 front covers + back covers
```
- [ ] All covers use the shared design system
- [ ] Volume-specific visual element is distinct and communicates the theme
- [ ] Series label, volume number, title, subtitle, author, tagline all present

---

## PHASE 8: FINAL OUTPUT

- [ ] All files copied to `/mnt/user-data/outputs/`
- [ ] All files presented to user via `present_files`
- [ ] Build scripts saved (reproducible builds)
- [ ] Generator scripts saved (reproducible assets)
- [ ] Manuscript markdown saved (source of truth)

### File naming convention
```
V{N}_How_They_Take_Everything.pdf      # Main book
V{N}_How_They_Take_Everything.docx     # Source DOCX
V{N}_current_manuscript.md             # Working manuscript
build_v{n}_book.js                     # Build script
gen_v{n}_assets.py                     # Asset generator (volume-specific)
gen_series_covers.py                   # Cover generator (series-wide)
V{N}_gumroad_package.zip              # Ship-ready bundle
V{N}_Free_Sample.pdf                   # Lead magnet
v{n}_cover_front.png / .pdf           # Front cover
v{n}_back_cover.png                   # Back cover
v{n}_kdp_fullwrap.png / .pdf          # KDP print cover
```

---

## QUICK REFERENCE: Build Pipeline

```bash
# 1. Setup
npm install docx
pip install cairosvg Pillow matplotlib --break-system-packages

# 2. Generate icons (volume-specific Python script)
python3 gen_vN_assets.py

# 3. Generate diagrams (volume-specific Python script)
python3 gen_vN_visuals.py

# 4. Build the book
node build_vN_book.js

# 5. Validate and convert
python3 /mnt/skills/public/docx/scripts/office/validate.py output.docx
libreoffice --headless --convert-to pdf output.docx

# 6. Verify
pdfinfo output.pdf | grep Pages
pdftoppm -jpeg -r 200 -f 1 -l 5 output.pdf preview

# 7. Package
python3 gen_series_covers.py
zip -j package.zip output.pdf output.docx extras/* cover.png README.txt
```

---

## LESSONS LEARNED (accumulated across V3-V5)

1. **Always calculate diagram heights from aspect ratios.** Never use a fixed height. Every diagram has a different native aspect ratio.

2. **font-weight in SVG + cairosvg + Georgia = text stretching.** Only use font-weight on the icon label line, never on diagram body text.

3. **Bold paragraph detection matters.** `**Reconnaissance.**` followed by body text is NOT a tier label. Match tier labels by exact string, not by `**[A-Z]` pattern.

4. **LibreOffice PDF conversion is imperfect.** Some spacing and line-break decisions differ from Word. Always spot-check the PDF, not just the DOCX.

5. **Vietnamese text needs Arial, not Georgia.** Georgia does not render Vietnamese diacritics. Use Arial for Vietnamese companion materials.

6. **IP hardening goes in phases.** Cover first (highest risk), then headers/TOC, then bulk text, then body text. Character names and analytical references are fair use.

7. **Metadata text should be visually distinct from body text.** Use smaller size (18 vs 22) and muted color. Otherwise it reads as the first paragraph.

8. **Regular hexagons need trigonometry.** Do not eyeball vertex positions. Use `cos(angle) * radius` and `sin(angle) * radius` with 60-degree spacing.

9. **Cross-lines in icons must not overlap nodes.** Either shorten lines to stay in the center region, or use white-fill masking behind nodes.

10. **The docx pipeline (Node.js + docx + LibreOffice) beats reportlab for font consistency.** If the book uses Georgia, all companion PDFs should use the same pipeline.

11. **SVG viewBox overflow is invisible in code, visible in print.** If any element extends beyond the viewBox, it will be clipped in the PDF but may show in browser preview. Always check the rendered PNG, not the SVG source.

12. **"business model" vs "fraud scheme" is a terminology decision, not a search-and-replace.** Inside analytical prose ("the scheme as a business"), "business model" is correct usage. In framing and navigation, use "fraud scheme."

---

*0xABADDEED | A System for Wealth That Lasts*
*Checklist version: 1.0 | March 2026*
