# Before You Say Yes

**Volume 7 of "A System for Wealth That Lasts"**
*21 Structural Containers That Take Your Money and the 8 Questions That Stop Them*

By 0xABADDEED

---

## Quick Start

```bash
npm install
npm run build        # Full build: assets + DOCX + PDF
npm run build:quick  # DOCX + PDF only (when you only changed the manuscript)
```

Output goes to `build/`. Both a latest copy and a versioned copy are generated.

## Structure

| Directory | What's in it |
|-----------|-------------|
| `src/` | Manuscript (markdown). Edit here. |
| `scripts/` | Build scripts |
| `assets/` | Icons, diagrams, visuals (54 files) |
| `build/` | DOCX + PDF output |
| `dist/` | Distribution packages (Gumroad, KDP, Vietnamese retail) |
| `docs/` | Reference docs + marketing materials |
| `prompts/` | Voice guides, design system, production rules |
| `CLAUDE.md` | Instructions for Claude Code |
| `CHANGELOG.md` | Build version history |

## Workflow

1. Edit `src/before_you_say_yes.md`
2. `npm run build:quick`
3. Review the PDF in `build/`
4. If good: `npm version patch && git add -A && git commit -m "description"`

## Dependencies

- Node.js + npm (`docx` package)
- Python 3 (`cairosvg`, `matplotlib`, `Pillow`)
- LibreOffice (headless, for PDF conversion)
