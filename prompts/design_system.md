# Family Wealth Handbook Series: Design System

## Page Layout (6x9 trade paperback)

```
Page: 6" x 9" (8640 x 12960 DXA)
Margins:
  Top:     0.9"  (1296 DXA)
  Bottom:  0.9"  (1296 DXA)
  Inside:  0.8"  (1152 DXA) — gutter side for binding
  Outside: 0.7"  (1008 DXA)
Content width: ~4.5" (6480 DXA)
```

## Typography

**Font family:** Georgia throughout (body, headings, captions, page numbers).

**Text sizes** (docx-js uses half-points, so size 22 = 11pt):

| Element | Size | Weight | Color | Notes |
|---------|------|--------|-------|-------|
| Body text | 22 (11pt) | Normal | #1C1917 (near-black) | Line spacing: 312 (1.3x) |
| Chapter title (H1) | 32 (16pt) | Bold | #451A03 (dark amber) | pageBreakBefore, before: 2400, after: 200 |
| Section heading (H2) | 26 (13pt) | Bold | #92400E (warm brown) | before: 360, after: 180 |
| Blockquote | 21 (10.5pt) | Italic | #92400E | Left border: brown #451A03, bg: #F0EFED |
| Running header | 16 (8pt) | Normal | #A8A29E (gray) | letter-spacing: 80, centered |
| Page number | 18 (9pt) | Normal | #A8A29E | Centered footer, thin top border |
| Title page: book title | 44 (22pt) | Bold | #451A03 | letter-spacing: 200 |
| Title page: subtitle | 24 (12pt) | Italic | #92400E | |
| Title page: author | 22 (11pt) | Normal | #1C1917 | |
| Title page: edition | 18 (9pt) | Normal | #A8A29E | |
| Copyright page | 18 (9pt) | Normal | #A8A29E | Pushed to bottom third of page |
| Dedication | 24 (12pt) | Italic | #92400E | Centered, vertically centered |
| TOC: part title | 22 (11pt) | Bold | #451A03 | |
| TOC: chapter entry | 20 (10pt) | Normal | #1C1917 | indent-left: 360 |

## Paragraph Spacing

```
Body paragraph:    before: 0, after: 160, line: 312 (1.3x)
Chapter heading:   before: 2400, after: 200 (pageBreakBefore: true)
Section heading:   before: 360, after: 180
Blockquote:        before: 200, after: 200
Accent bar:        after: 400 (thin line under chapter title)
```

## Color Palette

Two colors for all visual elements and document formatting:

```
Primary (brown):     #451A03 — all strokes, headings, borders, text
Muted (warm gray):   #A8A29E — secondary text, captions, page numbers
```

Supporting fills (neutral, no color):

```
Highlight fill:      #F0EFED — light warm gray for box backgrounds
Card fill:           #F7F6F5 — near-white for subtle containers
White:               on dark header bars only
```

The palette is intentionally minimal. Brown for structure, gray for supporting text, neutral fills for depth. No green, no amber, no blue.

For the docx document body:

```
Heading 1 text:      #451A03 (brown)
Heading 2 text:      #92400E (warm brown, slightly lighter)
Accent bar:          #B45309 (amber) — chapter title underline only
Body text:           #1C1917 (near-black)
Muted text:          #A8A29E (warm gray)
Blockquote border:   #451A03 (brown, left side)
Blockquote bg:       #F0EFED (light gray)
Running header:      #A8A29E (warm gray)
```

## Illustrations

### Chapter/Letter Icons

Small conceptual illustrations at the start of each chapter/letter. Placed between the accent bar and the first paragraph.

```
Format:    SVG → PNG (cairosvg at 800x640)
ViewBox:   400 x 320
Embed:     2.2" x 1.76" (211 x 169 px at 96 DPI)
Alignment: Centered
Spacing:   before: 200, after: 300
Colors:    stroke #451A03, fill none, stroke-width 2
Label:     font-size 14, letter-spacing 4, font-weight 600, fill #451A03
Style:     Minimal geometric. No font-weight on anything except the label.
           Use opacity for depth (0.3-0.7 for secondary elements).
```

### Inline Diagrams

Larger informational diagrams placed at relevant subheadings (not at chapter openings to avoid stacking with icons).

```
Format:    SVG → PNG (cairosvg at 2x viewBox)
ViewBox:   400-500 wide, 280-400 tall (varies)
Embed:     4.3" wide, height calculated from viewBox aspect ratio
Alignment: Centered
Spacing:   before: 300, after: 300
Colors:    ONLY #451A03 (brown) and #A8A29E (gray). No other colors.
           Fills: #F0EFED (light gray) for highlighted boxes, #F7F6F5 for cards.
           White text on dark (#451A03) header bars is acceptable.
Strokes:   stroke-width 1.5-2 for shapes, 0.8-1.2 for secondary lines
Text:      NO font-weight anywhere. Use font-size for hierarchy:
             Title: 14px
             Labels: 10-11px
             Muted: 8-9px, fill #A8A29E
Fills:     Use #F0EFED (light gray) for highlighted boxes.
           Use opacity 0.3-0.5 for dashed/secondary shapes.
           White text on dark (#451A03) header bars is acceptable.
```

**Critical rendering rule:** cairosvg stretches Georgia text when `font-weight` is applied. Never use `font-weight` in diagram SVGs. Icons can use `font-weight="600"` for their single label line only.

### Title Page Illustrations

```
V1: Four-pillar temple (architectural, minimal)
    Embed: 2.0" x 2.2" — placed between epigraph and edition info
V2: Converging paths (10 dots → center point)
    Embed: 2.0" x 2.0" — placed between tagline and edition info
```

## Book Anatomy (page order)

1. Half-title (title only, no header/footer)
2. Title page with illustration (no header/footer)
3. Copyright page (no header/footer)
4. Dedication page (no header/footer)
5. Table of contents (with header/footer)
6. Body content (with header/footer)
7. Author's note (no header/footer)
8. "Also by" page with "Produced in 2025" at bottom (no header/footer)

## Build Pipeline

```
1. Parse markdown → structured blocks (h1, h2, h3, quote, para)
2. Clean escaped characters (\\, \', \", \-, \[, \], \|)
3. Filter image markdown (![](media/...))
4. Detect letter titles from bold paragraphs (**Letter N: Title**)
5. Detect bold section headings for diagram injection
6. Build docx sections with docx-js
7. Validate: python scripts/office/validate.py
8. Convert to PDF: LibreOffice headless
```

## Icon/Diagram Placement Rules

- Chapter icons: after accent bar, before first paragraph
- Inline diagrams: after relevant subheading (h3), never after chapter heading (h2)
- Never stack two images on the same page opening
- Diagram triggers are matched by subheading text, not chapter title
