# Family Wealth Handbook Series: Book Build Guide

## What you need to start

- A completed manuscript as a single markdown file
- Node.js with `docx` package (`npm install -g docx`)
- Python 3 with `cairosvg`, `matplotlib`, `Pillow` packages
- LibreOffice (for PDF conversion)

## The markdown format

The build script expects these patterns:

```
## Foreword                              → Foreword section
## Part I: Title Here                    → Part divider page
# Chapter N: Title here                  → Chapter opening (page break, icon, accent bar)
### Subheading here                      → H2 section heading (diagram trigger point)
### The practice, in brief               → Chapter recap section
> Quoted text here                       → Blockquote (brown left border, gray fill)
**Bold line on its own**                 → Bold standalone line
1. Numbered item                         → Numbered list item
Regular paragraph text                   → Body paragraph
## Appendix X: Title                     → Appendix section
## Author's Note                         → Author's note section
## The 25 Practices at a Glance          → Practice summary (or similar)
```

---

## Phase 1: Analyze the manuscript

Before generating anything, parse the manuscript and produce a build manifest.

### Prompt for Phase 1

```
Read the attached manuscript markdown file. Produce a build manifest with:

1. STRUCTURE: List every Part, Chapter (with number and title), and Appendix.
2. CHAPTER ICONS: For each chapter, suggest a 2-3 word concept label and a brief
   description of a minimal geometric icon (stroke-only, no fills, abstract).
   Examples from Volume 3:
   - Ch 1 "The Convergence": interconnected circles (people network)
   - Ch 7 "Feed First": bowl with steam rising
   - Ch 10 "Escalation": ascending staircase with arrow
   - Ch 19 "Repair": broken circle being rejoined
3. INLINE DIAGRAMS: For each H3 subheading (### lines), decide whether it needs
   a diagram. Not every subheading needs one. Only add diagrams where visual
   representation genuinely helps comprehension. For each diagram, specify:
   - The subheading text (this becomes the trigger in the build script)
   - Diagram type: "matrix" (matplotlib dot grid) or "svg" (process/structure)
   - Brief description of what the diagram shows
   - Data content (for matrices: rows, columns, which cells are filled)
4. TITLE ILLUSTRATION: Suggest one conceptual illustration for the title page.
   Describe it in terms of simple geometric shapes (stroke-only, brown, minimal).
5. FRONT MATTER: Confirm the book title, subtitle, author name, epigraph text,
   and dedication text.
6. BACK MATTER: List what goes after the last chapter (Author's Note, Also By,
   appendices, etc.)

Output as a structured document I can use as a checklist for the next phases.
```

---

## Phase 2: Generate chapter icons

One icon per chapter. SVG source, converted to PNG.

### Specs

```
ViewBox:       400 x 320
Output PNG:    800 x 640 (2x via cairosvg)
Embed size:    211 x 169 px in docx (2.2" x 1.76" at 96 DPI)
Colors:        stroke #451A03, fill none, stroke-width 2
Label:         font-size 14, letter-spacing 4, font-weight 600, fill #451A03
               Placed at y="300", text-anchor middle, x="200"
Style:         Minimal geometric. Stroke-only shapes. Use opacity 0.3-0.7
               for secondary/background elements. No font-weight on shapes.
```

### Prompt for Phase 2

```
Using the build manifest from Phase 1, generate a Python script that creates
all chapter icons as SVG files and converts them to PNG.

Requirements:
- Each icon is a 400x320 SVG with viewBox="0 0 400 320"
- All shapes use stroke="#451A03", fill="none", stroke-width="2",
  stroke-linecap="round", stroke-linejoin="round"
- Each icon has a label at the bottom:
  <text x="200" y="300" text-anchor="middle" font-family="Georgia, serif"
  font-size="14" letter-spacing="4" font-weight="600" fill="#451A03">LABEL</text>
- Use opacity for depth (0.3-0.7 for secondary elements)
- Convert each SVG to PNG using cairosvg at output_width=800, output_height=640
- Save SVGs to svg_icons/ and PNGs to png_icons/
- Name files: ch01.png, ch02.png, etc.

CRITICAL: Do NOT use font-weight on any SVG element except the label text.
cairosvg stretches text when font-weight is applied to non-label elements.

Here are the icon concepts from the manifest:
[paste the icon concepts from Phase 1 here]
```

---

## Phase 3: Generate inline diagrams

Two types: matplotlib (for comparison grids/matrices) and SVG-to-PNG (for flows/structures).

### Specs for SVG diagrams

```
ViewBox:       400-500 wide, 280-400 tall (varies by content)
Output PNG:    2x viewBox dimensions via cairosvg
Embed width:   390 px in docx (~4.06" at 96 DPI)
Embed height:  Calculated from actual image aspect ratio. NEVER hardcode.
Colors:        ONLY #451A03 (brown) and #A8A29E (gray)
               Fills: #F0EFED for highlighted boxes, #F7F6F5 for cards
               White text on dark (#451A03) header bars is acceptable
Strokes:       1.5-2 for primary shapes, 0.8-1.2 for secondary lines
Text:          NO font-weight anywhere. Hierarchy via font-size only:
               Title: 14px, Labels: 10-11px, Muted: 8-9px fill #A8A29E
```

### Specs for matplotlib diagrams

```
Figure size:   7-9" wide, height varies by row count
DPI:           200
Background:    white (facecolor='white')
Colors:        Primary dots: #451A03, Secondary dots: #A8A29E at alpha=0.6
               Grid lines: #A8A29E at linewidth=0.5, alpha=0.2-0.3
               Caption text: #A8A29E, italic, 9pt
Labels:        X-axis on top (set_ticks_position('top')), rotated 45 degrees
               Y-axis right-aligned, 9-10pt, color #451A03
Spines:        All hidden
Tick marks:    length=0
Embed width:   400 px in docx (~4.17")
Embed height:  Calculated from actual image aspect ratio. NEVER hardcode.
```

### Prompt for Phase 3

```
Using the build manifest from Phase 1, generate the inline diagrams.

For each diagram in the manifest:

IF type is "matrix" (comparison grid with dots):
  - Use matplotlib with the specs above
  - Generate as PNG directly, save to brown_diagrams/
  - After saving, read back the image dimensions with PIL and record
    the aspect ratio (height/width) for the build script

IF type is "svg" (process flow, ladder, sequence, structure):
  - Generate as SVG, convert to PNG via cairosvg at 2x viewBox
  - Save SVG to svg_diagrams/ and PNG to brown_diagrams/
  - After saving, read back the PNG dimensions and record aspect ratio

CRITICAL RULES:
1. Every diagram uses ONLY brown (#451A03) and gray (#A8A29E). No other colors.
2. Never use font-weight in SVG diagrams (cairosvg stretches text).
3. After generating all diagrams, print a summary table:
   filename | width x height | aspect_ratio (h/w)
   This table is needed for the build script's diagramAspects lookup.

Also generate the title page illustration:
- SVG at viewBox 400x440 (slightly taller for title page)
- Convert to PNG at 2x
- Save as title_illustration.png

Here are the diagram descriptions from the manifest:
[paste the diagram specs from Phase 1 here]
```

---

## Phase 4: Build the docx

The build script assembles everything into a formatted book.

### Prompt for Phase 4

```
Using the attached files:
- manuscript.md (the markdown manuscript)
- png_icons/ directory (chapter icons from Phase 2)
- brown_diagrams/ directory (inline diagrams from Phase 3)
- title_illustration.png (from Phase 3)

Build a docx file using Node.js and the docx package.

DESIGN SYSTEM:

Page: 6" x 9" (8640 x 12960 DXA)
Margins: top 0.9" (1296), bottom 0.9" (1296), inside 0.8" (1152), outside 0.7" (1008)
Font: Georgia throughout
Colors:
  Primary brown:    #451A03 (headings, strokes, borders)
  Warm brown:       #92400E (H2, subtitle, blockquote text)
  Accent amber:     #B45309 (accent bar under chapter titles only)
  Body:             #1C1917 (near-black body text)
  Muted gray:       #A8A29E (headers, footers, page numbers)
  Fill:             #F0EFED (blockquote background)

Typography (docx-js half-points):
  Body:           size 22 (11pt), line spacing 312
  Chapter title:  size 32 (16pt), bold, color primary, pageBreakBefore
  Section head:   size 26 (13pt), bold, color warm brown
  Blockquote:     size 21 (10.5pt), italic, color warm brown,
                  left border brown, background fill
  Running header: size 16 (8pt), color muted, letter-spacing 40, centered
  Page number:    size 18 (9pt), color muted, centered footer, thin top border

BOOK STRUCTURE (page order):
  Section 1 (no header/footer):
    1. Half-title page (title only, centered, spaced down)
    2. Title page (title, subtitle, author, epigraph, illustration, edition)
    3. Copyright page (pushed to bottom third)
    4. Dedication page (centered, vertically offset)

  Section 2 (with header/footer):
    5. Table of Contents (auto-generated from parts + chapters + appendices)
    6. Body content (all parts, chapters, appendices)
    7. Also-By page (lists other volumes in the series)

MARKDOWN PARSING RULES:
  - ## Foreword → H1 section title + accent bar
  - ## Part X: Title → Part divider page with epigraph (provide epigraphs)
  - # Chapter N: Title → H1 + accent bar + chapter icon (from png_icons/chNN.png)
  - ### Subheading → H2, then check diagramTriggers for image injection
  - > text → Blockquote paragraph
  - **bold line alone** → Bold standalone paragraph
  - N. text → Numbered list item
  - Regular text → Body paragraph with inline **bold** support
  - ## Appendix/Author/Practices → H1 section title + accent bar

IMAGE EMBEDDING:
  Chapter icons: { width: 211, height: 169 } - fixed, all icons are same ratio
  Inline diagrams: { width: 400 for matrices / 390 for SVG diagrams,
                     height: Math.round(width * aspectRatio) }
  Title illustration: { width: 192, height: 211 } (adjust to actual ratio)

  CRITICAL: Never hardcode diagram heights. Always calculate from the image's
  actual aspect ratio (h/w). Use the diagramAspects lookup table generated
  in Phase 3.

DIAGRAM TRIGGERS:
  Map specific H3 subheading text to diagram filenames. When the parser
  encounters a matching ### heading, inject the corresponding image
  immediately after it. Example:
    'How the ledger works': 'invisible_ledger',
    'The four levels': 'escalation_ladder',

RUNNING HEADER:
  The book title in spaced capitals, e.g., 'H O W  T O  D E A L  W I T H  P E O P L E'

AFTER BUILDING:
  1. Validate: python scripts/office/validate.py output.docx
  2. Convert:  python scripts/office/soffice.py --headless --convert-to pdf output.docx
  3. Check page count: pdfinfo output.pdf | grep Pages
  4. Render sample pages: pdftoppm -jpeg -r 200 -f 1 -l 5 output.pdf check
     Visually verify: title page, first chapter opening, a diagram page

Here is the diagramAspects table from Phase 3:
[paste the aspect ratio table here]

Here is the diagramTriggers mapping from Phase 1:
[paste the subheading → filename mapping here]

Here is the front matter text:
  Title: [book title]
  Subtitle: [subtitle]
  Author: 0xABADDEED
  Epigraph: [epigraph lines]
  Dedication: [dedication text]
  Running header: [BOOK TITLE IN SPACED CAPS]

Here are the part epigraphs:
  Part I: [epigraph]
  Part II: [epigraph]
  ...

Here are the Also-By entries:
  [other volume titles and subtitles]
```

---

## Quick-start command sequence

For someone who has all the assets ready:

```bash
# 1. Setup
npm install -g docx
pip install cairosvg matplotlib Pillow --break-system-packages

# 2. Generate icons (run the Phase 2 script)
python3 gen_icons.py

# 3. Generate diagrams (run the Phase 3 script)
python3 gen_diagrams.py

# 4. Build the book
node build_book.js

# 5. Validate and convert
python scripts/office/validate.py output.docx
python scripts/office/soffice.py --headless --convert-to pdf output.docx

# 6. Check
pdfinfo output.pdf | grep Pages
pdftoppm -jpeg -r 200 -f 1 -l 5 output.pdf preview
```

---

## Common mistakes to avoid

1. **Hardcoded diagram heights.** Every diagram has a different aspect ratio. Calculate height from `width * (nativeHeight / nativeWidth)`. Never use a fixed height for all diagrams.

2. **font-weight in SVG diagrams.** cairosvg stretches Georgia text when font-weight is applied. Only use font-weight on the icon label line, never on diagram text.

3. **Missing diagramAspects entries.** If a diagram key exists in diagramTriggers but not in diagramAspects, it falls through to the default ratio (usually 0.70), causing vertical stretching. Always verify every trigger has a matching aspect ratio entry.

4. **Dead image loads.** If the build script tries to load an image file that doesn't exist, it crashes. Use `fs.existsSync()` checks or comment out unused image loads.

5. **Section type for header/footer control.** Front matter (no headers) and body (with headers) must be separate docx sections. Use `SectionType.CONTINUOUS` for the body section to avoid an extra page break.

6. **Smart quotes in markdown.** The markdown may contain escaped characters (`\'`, `\"`, `\\`). The parser must clean these before building paragraphs.

7. **Blockquote detection.** Lines starting with `> ` are blockquotes. The `> ` prefix must be stripped before creating the paragraph text.

8. **Page size.** docx-js defaults to A4. Always explicitly set page size to 6x9 (8640 x 12960 DXA) for trade paperback format.
