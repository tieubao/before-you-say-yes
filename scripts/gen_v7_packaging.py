#!/usr/bin/env python3
"""
V7 Packaging Suite
==================
Generates all marketing and distribution assets for Before You Say Yes.

Output:
  v7_cover_front.png   - Front cover (1800x2700)
  v7_cover_back.png    - Back cover (1800x2700)
  v7_cover_kdp.png     - Full-wrap KDP cover (front + spine + back)
  v7_free_sample.pdf   - Free excerpt (Opening + Ch 1-3)
  v7_product_copy.md   - Gumroad + KDP descriptions
"""

import cairosvg
from PIL import Image, ImageDraw, ImageFont
import io, os, subprocess, math

# ================================================================
# DESIGN SYSTEM (matches gen_series_covers.py)
# ================================================================
BROWN = '#451A03'
GRAY = '#78716C'
AMBER = '#B45309'
TEXT_WHITE = '#F5F5F4'
TEXT_MUTED = '#A8A29E'
BG_DARK = '#1C1917'
BG_GRADIENT_END = '#292524'

WIDTH = 1800
HEIGHT = 2700

import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = ROOT

# ================================================================
# V7 FRONT COVER
# ================================================================
def gen_front_cover():
    # Visual: 21 small containers arranged in a grid, some open, some closed
    # Representing the 21 chassis as structural boxes
    visual = ''
    chassis_count = 0
    for row in range(5):
        for col in range(5):
            chassis_count += 1
            if chassis_count > 21: break
            x = -80 + col * 40
            y = -80 + row * 40
            # First 5 filled (time+info), next 4 amber (power), next 7 amber faded (trust), last 4 outlined (structural)
            if chassis_count <= 3:
                visual += f'<rect x="{x-12}" y="{y-12}" width="24" height="24" rx="3" fill="{AMBER}" opacity="0.85"/>\n'
            elif chassis_count <= 6:
                visual += f'<rect x="{x-12}" y="{y-12}" width="24" height="24" rx="3" fill="{AMBER}" opacity="0.6"/>\n'
            elif chassis_count <= 10:
                visual += f'<rect x="{x-12}" y="{y-12}" width="24" height="24" rx="3" fill="{AMBER}" opacity="0.4"/>\n'
            elif chassis_count <= 17:
                visual += f'<rect x="{x-12}" y="{y-12}" width="24" height="24" rx="3" fill="none" stroke="{AMBER}" stroke-width="1.2" opacity="0.6"/>\n'
            else:
                visual += f'<rect x="{x-12}" y="{y-12}" width="24" height="24" rx="3" fill="none" stroke="{GRAY}" stroke-width="0.8" opacity="0.4"/>\n'
    
    visual += f'<text x="0" y="120" text-anchor="middle" font-family="Georgia, serif" font-size="9" fill="{GRAY}">21 structural containers identified</text>'
    visual += f'\n<text x="0" y="137" text-anchor="middle" font-family="Georgia, serif" font-size="9" fill="{GRAY}">8 detection questions to stop them</text>'

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 900" width="{WIDTH}" height="{HEIGHT}">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="{BG_DARK}"/>
      <stop offset="100%" stop-color="{BG_GRADIENT_END}"/>
    </linearGradient>
  </defs>
  <rect width="600" height="900" fill="url(#bg)"/>
  <rect x="30" y="30" width="540" height="840" fill="none" stroke="{BROWN}" stroke-width="0.5" opacity="0.3"/>
  
  <text x="300" y="75" text-anchor="middle" font-family="Georgia, serif" font-size="11" fill="{TEXT_MUTED}" letter-spacing="4">A SYSTEM FOR WEALTH THAT LASTS</text>
  <text x="300" y="100" text-anchor="middle" font-family="Georgia, serif" font-size="10" fill="{GRAY}" letter-spacing="2">VOLUME SEVEN</text>
  
  <text x="300" y="185" text-anchor="middle" font-family="Georgia, serif" font-size="38" fill="{TEXT_WHITE}" letter-spacing="2">Before You</text>
  <text x="300" y="233" text-anchor="middle" font-family="Georgia, serif" font-size="38" fill="{TEXT_WHITE}" letter-spacing="2">Say Yes</text>
  
  <line x1="180" y1="255" x2="420" y2="255" stroke="{AMBER}" stroke-width="1.5"/>
  
  <text x="300" y="285" text-anchor="middle" font-family="Georgia, serif" font-size="13" fill="{TEXT_MUTED}" font-style="italic">21 Structural Containers That Take Your Money</text>
  <text x="300" y="305" text-anchor="middle" font-family="Georgia, serif" font-size="13" fill="{TEXT_MUTED}" font-style="italic">And the 8 Questions That Stop Them</text>
  
  <g transform="translate(300, 500)">
    {visual}
  </g>
  
  <text x="300" y="790" text-anchor="middle" font-family="Georgia, serif" font-size="14" fill="{TEXT_WHITE}" letter-spacing="3">0xABADDEED</text>
  <text x="300" y="850" text-anchor="middle" font-family="Georgia, serif" font-size="9" fill="{GRAY}" letter-spacing="1" font-style="italic">The structure was the trap. Not you.</text>
</svg>'''
    
    png_data = cairosvg.svg2png(bytestring=svg.encode(), output_width=WIDTH, output_height=HEIGHT)
    path = f'{OUT}/v7_cover_front.png'
    with open(path, 'wb') as f:
        f.write(png_data)
    print(f"  Front cover: {path}")
    return png_data

# ================================================================
# V7 BACK COVER
# ================================================================
def gen_back_cover():
    blurb_lines = [
        "I still have the receipt somewhere. Ten sessions,",
        "prepaid, at a hair salon in Da Nang. The salon",
        "closed. My card was worthless.",
        "",
        "The structure that took my thirty dollars is the",
        "same structure that took a mother's tuition savings",
        "at a 130-center English chain. The same structure",
        "that trapped a farmer's rice field in a loan designed",
        "to default. The same structure that made a woman",
        "in Ho Chi Minh City fall in love with someone who",
        "did not exist.",
        "",
        "This book identifies 21 structural containers that",
        "move money from you to someone else. It organizes",
        "them into five families. It maps how they combine",
        "into 12 advanced plays. And it gives you 8 questions",
        "that detect them before you commit.",
        "",
        "You do not need to be suspicious of everyone.",
        "You need to see the structure.",
    ]
    
    series = [
        ('1', 'The Family Wealth Handbook', False),
        ('2', 'Wherever You Begin', False),
        ('3', 'How to Deal with People', False),
        ('4', 'Before You Lose Everything', False),
        ('5', 'How They Take Everything', False),
        ('6', 'Loi Xua Day Con', False),
        ('7', 'Before You Say Yes', True),
    ]
    
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 900" width="{WIDTH}" height="{HEIGHT}">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="{BG_DARK}"/>
      <stop offset="100%" stop-color="{BG_GRADIENT_END}"/>
    </linearGradient>
  </defs>
  <rect width="600" height="900" fill="url(#bg)"/>
  <rect x="30" y="30" width="540" height="840" fill="none" stroke="{BROWN}" stroke-width="0.5" opacity="0.3"/>
  
  <text x="300" y="75" text-anchor="middle" font-family="Georgia, serif" font-size="11" fill="{TEXT_MUTED}" letter-spacing="4">A SYSTEM FOR WEALTH THAT LASTS</text>
  <line x1="60" y1="90" x2="540" y2="90" stroke="{AMBER}" stroke-width="0.5" opacity="0.4"/>
'''
    y = 130
    for line in blurb_lines:
        if line == '':
            y += 18
        else:
            svg += f'  <text x="70" y="{y}" font-family="Georgia, serif" font-size="12.5" fill="{TEXT_MUTED}">{line}</text>\n'
            y += 20
    
    y += 30
    svg += f'  <line x1="60" y1="{y}" x2="540" y2="{y}" stroke="{AMBER}" stroke-width="0.5" opacity="0.4"/>\n'
    y += 35
    
    svg += f'  <text x="70" y="{y}" font-family="Georgia, serif" font-size="10" fill="{GRAY}" letter-spacing="3">ALSO IN THIS SERIES</text>\n'
    y += 28
    
    for vol, title, is_current in series:
        opacity = '1.0' if is_current else '0.6'
        weight = 'font-weight="bold"' if is_current else ''
        marker = '  *' if is_current else ''
        svg += f'  <text x="70" y="{y}" font-family="Georgia, serif" font-size="10" fill="{TEXT_MUTED}" opacity="{opacity}" {weight}>Volume {vol}: {title}{marker}</text>\n'
        y += 20
    
    svg += f'''
  <text x="300" y="830" text-anchor="middle" font-family="Georgia, serif" font-size="9" fill="{GRAY}">wagmicomics.com</text>
  <text x="300" y="855" text-anchor="middle" font-family="Georgia, serif" font-size="9" fill="{GRAY}" letter-spacing="1">0xABADDEED</text>
</svg>'''
    
    png_data = cairosvg.svg2png(bytestring=svg.encode(), output_width=WIDTH, output_height=HEIGHT)
    path = f'{OUT}/v7_cover_back.png'
    with open(path, 'wb') as f:
        f.write(png_data)
    print(f"  Back cover: {path}")
    return png_data

# ================================================================
# KDP FULL-WRAP COVER
# ================================================================
def gen_kdp_wrap(front_png, back_png):
    page_count = 222
    spine_inches = page_count * 0.002252
    spine_px = int(spine_inches * 300)  # 300 DPI
    bleed = 38  # 0.125" bleed at 300 DPI
    
    total_w = WIDTH + spine_px + WIDTH + (bleed * 2)
    total_h = HEIGHT + (bleed * 2)
    
    wrap = Image.new('RGB', (total_w, total_h), (28, 25, 23))
    
    back_img = Image.open(io.BytesIO(back_png))
    front_img = Image.open(io.BytesIO(front_png))
    
    wrap.paste(back_img, (bleed, bleed))
    wrap.paste(front_img, (bleed + WIDTH + spine_px, bleed))
    
    # Spine text (rotated)
    spine_img = Image.new('RGB', (spine_px, HEIGHT), (28, 25, 23))
    # We'll draw spine text as SVG then paste
    spine_svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {spine_px} {HEIGHT}" width="{spine_px}" height="{HEIGHT}">
  <rect width="{spine_px}" height="{HEIGHT}" fill="{BG_DARK}"/>
  <text x="{spine_px//2}" y="{HEIGHT//2}" text-anchor="middle" font-family="Georgia, serif" font-size="42" fill="{TEXT_WHITE}" letter-spacing="2" transform="rotate(-90 {spine_px//2} {HEIGHT//2})">Before You Say Yes</text>
  <text x="{spine_px//2}" y="80" text-anchor="middle" font-family="Georgia, serif" font-size="20" fill="{TEXT_MUTED}" transform="rotate(-90 {spine_px//2} 80)">0xABADDEED</text>
</svg>'''
    spine_data = cairosvg.svg2png(bytestring=spine_svg.encode(), output_width=spine_px, output_height=HEIGHT)
    spine_pil = Image.open(io.BytesIO(spine_data))
    wrap.paste(spine_pil, (bleed + WIDTH, bleed))
    
    path = f'{OUT}/v7_cover_kdp.png'
    wrap.save(path, 'PNG')
    print(f"  KDP wrap: {path} ({total_w}x{total_h}, spine={spine_px}px/{spine_inches:.3f}in)")
    return path

# ================================================================
# PRODUCT COPY
# ================================================================
def gen_product_copy():
    copy = """# V7 Product Copy

## Back Cover Blurb

I still have the receipt somewhere. Ten sessions, prepaid, at a hair salon in Da Nang. The salon closed. My card was worthless.

The structure that took my thirty dollars is the same structure that took a mother's tuition savings at a 130-center English chain. The same structure that trapped a farmer's rice field in a loan designed to default. The same structure that made a woman in Ho Chi Minh City fall in love with someone who did not exist.

This book identifies 21 structural containers that move money from you to someone else. It organizes them into five families. It maps how they combine into 12 advanced plays. And it gives you 8 questions that detect them before you commit.

You do not need to be suspicious of everyone. You need to see the structure.

---

## Gumroad Product Description

**Title:** Before You Say Yes: 21 Structural Containers That Take Your Money and the 8 Questions That Stop Them

**Short description (for cards/thumbnails):**
21 fraud structures dissected. 12 combination plays mapped. 8 questions that detect them all. From a $30 hair wash to a $12.5 billion bank fraud, the architecture is identical.

**Full description:**

I still have the receipt somewhere. Ten sessions, prepaid, at a hair salon in Da Nang.

The salon closed. My card was worthless. I lost thirty dollars. Not enough to report. Not enough to fight. Just enough to throw away the card and move on.

It took me years to understand what had actually happened. Not to me specifically, but structurally. What I had participated in was a prepaid container: a structure where the business held my money, I held a promise, and the moment the business ceased to exist, the promise evaporated while the money stayed gone.

That same structure, scaled up, is how Apax Leaders collected 108 billion dong from Vietnamese parents before shutting down 130 English centers. It is how Alibaba Vietnam sold 6,700 families plots in developments that did not exist. It is how romance scammers in Myanmar compounds extract $36 billion annually from people who believed they were in love.

This book identifies 21 structural containers that move money from you to someone else. Not specific scams. Not "top 10 frauds to watch for this year." Structures. The underlying mechanics that every fraud, every predatory business model, and every extractive contract uses, whether the operator is a street-level con artist or a publicly listed corporation.

**What you will learn:**
- The 21 chassis: every structural container used to extract money, organized into 5 families
- The 4-stage escalation gradient: how legitimate businesses tilt toward extraction
- 12 combination plays: how containers stack to create sophisticated fraud
- 8 detection questions: a portable system that works for any financial decision
- The behavioral science: why intelligent people fall for these structures (Kahneman, Cialdini, Milgram, and 25+ other researchers mapped to real cases)
- The current threat landscape: AI deepfakes, scam compounds, fraud-as-a-service, and what is coming next

**Who this book is for:**
Anyone who earns money, signs contracts, makes investments, or trusts other people with their assets. The cases are drawn from Vietnam and Southeast Asia. The structures are universal.

**222 pages. 54,000+ words. 18 chapters. 4 appendices. A one-page cheat sheet you can print and tape to your wall.**

---

## Amazon KDP Description

Every financial decision you make passes through a structure someone else designed. A gym membership. A tuition contract. A loan. An investment. A job offer overseas.

Most of these structures are legitimate. Some are tilted. A few are traps. And by the time you discover which one you are inside, your money is already on the other side of it.

Before You Say Yes identifies 21 structural containers that move money from you to someone else. Not specific scams that change every year. Structures. The underlying mechanics that remain constant whether the operator is a hair salon in Da Nang or a $12.5 billion bank in Ho Chi Minh City.

Drawing on real cases from Vietnam, the Philippines, Japan, Cambodia, and across Southeast Asia, and grounded in behavioral science from Kahneman, Cialdini, Milgram, Akerlof, and more than 25 other researchers, this book gives you a framework for seeing the architecture of financial risk before you are inside it.

21 structural containers. 5 families. 12 combination plays. 8 detection questions. One rule: never commit faster than you can verify.

Volume 7 in the series A System for Wealth That Lasts.

---

## Pricing

| Product | Contents | Price |
|---------|----------|-------|
| V7 Standard | PDF | $19.99 |
| V7 Premium | PDF + DOCX + Cheat Sheet | $29.99 |
| V7 Free Sample | Opening + Ch 1-3 excerpt | $0 (email gate) |

---

## Free Sample Contents

- Opening: The Hair Wash Receipt (full)
- Chapter 1: The 21 Containers (full, includes depth layer)
- Chapter 2: How Structures Tilt (first half, cuts before 8 questions)
- Chapter 3: The Membership Trap (full, first case chapter)
- Appendix D: One-Page Quick Reference (full, as a teaser for the framework)
- "Continue reading" CTA page with purchase link
"""
    path = f'{OUT}/v7_product_copy.md'
    with open(path, 'w') as f:
        f.write(copy)
    print(f"  Product copy: {path}")

# ================================================================
# FREE SAMPLE PDF
# ================================================================
def gen_free_sample():
    """Extract Opening + Ch1-3 + Appendix D from manuscript, build mini PDF"""
    with open(f'{OUT}/before_you_say_yes_v2.md', 'r') as f:
        text = f.read()
    
    # Extract sections
    opening_start = text.find('# Opening:')
    ch4_start = text.find('# Chapter 4:')
    sample_body = text[opening_start:ch4_start].strip()
    
    # Add Appendix D
    appd_start = text.find('# Appendix D:')
    also_start = text.find('# Also By')
    appendix_d = text[appd_start:also_start].strip()
    
    # Build sample markdown
    sample = f"""# Before You Say Yes
## A System for Wealth That Lasts, Volume 7
*0xABADDEED*

---

*This is a free sample containing the Opening and Chapters 1-3.*
*The full book contains 18 chapters, 4 appendices, and a response toolkit.*

---

{sample_body}

---

{appendix_d}

---

# Continue Reading

The full book contains 18 chapters covering every stage of financial life:
- Your first paycheck (memberships, contracts, MLM)
- Your first big purchase (real estate, loans, medical tourism)  
- Your first investment (crypto scams, romance cons)
- Your first responsibility (family custodians, phone scams, family fixers)
- Your first time in the system (platforms, regulations)
- When you are already a victim (recovery scams, complicity traps)

Plus: a complete response toolkit, 21 chassis field reference, 12 combination plays table, and a one-page quick reference you can print.

**Available at wagmicomics.com**
"""
    
    sample_path = f'{OUT}/v7_free_sample.md'
    with open(sample_path, 'w') as f:
        f.write(sample)
    
    # Word count
    print(f"  Free sample: {sample_path} ({len(sample.split())}w)")
    return sample_path

# ================================================================
# MAIN
# ================================================================
if __name__ == '__main__':
    print("=== V7 PACKAGING SUITE ===\n")
    
    print("Generating covers...")
    front_png = gen_front_cover()
    back_png = gen_back_cover()
    kdp_path = gen_kdp_wrap(front_png, back_png)
    
    print("\nGenerating product copy...")
    gen_product_copy()
    
    print("\nGenerating free sample...")
    gen_free_sample()
    
    # Copy to outputs
    import shutil
    for f in ['v7_cover_front.png', 'v7_cover_back.png', 'v7_cover_kdp.png', 'v7_product_copy.md', 'v7_free_sample.md']:
        src = f'{OUT}/{f}'
        if os.path.exists(src):
            shutil.copy2(src, dst)
    
    print("\n=== DONE ===")
