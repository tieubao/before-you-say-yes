#!/usr/bin/env python3
"""Generate Tier 1-3 visual assets for V7 reader experience expansion"""

import cairosvg, math, os
from PIL import Image

BROWN = '#451A03'
GRAY = '#A8A29E'
FILL = '#F0EFED'
CARD = '#F7F6F5'
WHITE = '#FFFFFF'
AMBER = '#B45309'

import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'assets', 'visuals')
os.makedirs(OUT, exist_ok=True)

def save(svg, name, w=None, h=None):
    kw = {}
    if w: kw['output_width'] = w
    if h: kw['output_height'] = h
    path = f'{OUT}/{name}.png'
    cairosvg.svg2png(bytestring=svg.encode(), write_to=path, **kw)
    img = Image.open(path)
    print(f'  {name}.png ({img.size[0]}x{img.size[1]})')

# ═══════════════════════════════════════════
# TIER 1
# ═══════════════════════════════════════════

print("=== TIER 1 ===")

# 1. Five-category wheel diagram
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 500 500">
  <circle cx="250" cy="250" r="200" fill="none" stroke="{GRAY}" stroke-width="1" stroke-dasharray="4,3"/>
  <circle cx="250" cy="250" r="40" fill="{BROWN}" opacity="0.9"/>
  <text x="250" y="245" text-anchor="middle" font-family="Georgia" font-size="10" fill="{WHITE}">21</text>
  <text x="250" y="258" text-anchor="middle" font-family="Georgia" font-size="8" fill="{CARD}">chassis</text>
'''
categories = [
    ('Time', 'Who holds the\ntime risk?', 3, 90),
    ('Information', 'Who knows\nmore?', 3, 162),
    ('Power', 'Who controls\nthe exit?', 4, 234),
    ('Trust', 'Who do you\nbelieve?', 7, 306),
    ('Structural', 'Who bears the\nconsequences?', 4, 18),
]
for name, question, count, angle_deg in categories:
    a = math.radians(angle_deg - 90)
    cx = 250 + 140 * math.cos(a)
    cy = 250 + 140 * math.sin(a)
    # Outer circle for category
    svg += f'  <circle cx="{cx:.0f}" cy="{cy:.0f}" r="52" fill="{CARD}" stroke="{BROWN}" stroke-width="1.5"/>\n'
    svg += f'  <text x="{cx:.0f}" y="{cy-15:.0f}" text-anchor="middle" font-family="Georgia" font-size="10" fill="{BROWN}">{name}</text>\n'
    lines = question.split('\n')
    for i, line in enumerate(lines):
        svg += f'  <text x="{cx:.0f}" y="{cy+i*11:.0f}" text-anchor="middle" font-family="Georgia" font-size="7" fill="{GRAY}">{line}</text>\n'
    svg += f'  <text x="{cx:.0f}" y="{cy+25:.0f}" text-anchor="middle" font-family="Georgia" font-size="9" fill="{AMBER}">{count}</text>\n'
    # Line from center to category
    ix = 250 + 45 * math.cos(a)
    iy = 250 + 45 * math.sin(a)
    ox = 250 + 88 * math.cos(a)
    oy = 250 + 88 * math.sin(a)
    svg += f'  <line x1="{ix:.0f}" y1="{iy:.0f}" x2="{ox:.0f}" y2="{oy:.0f}" stroke="{GRAY}" stroke-width="0.8" opacity="0.4"/>\n'

svg += '</svg>'
save(svg, 'category_wheel', 1000, 1000)

# 2. Chassis-to-chapter reference map
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 700 500">
  <text x="350" y="18" text-anchor="middle" font-family="Georgia" font-size="12" fill="{BROWN}">Chassis Reference Map: Which chassis appears in which chapter</text>
  <line x1="10" y1="25" x2="690" y2="25" stroke="{GRAY}" stroke-width="0.5"/>
'''
# Chassis rows, chapter columns
chassis_names = ['Prepaid','Fwd Commit','Sunk Cost','Info Asym','Phantom','Theater',
                 'Platform','Collateral','Reg Capture','Contract','Authority','Exclusivity',
                 'Social Proof','Emotional','Credential','Escrow','Proxy','Labor','Decay','Recovery','Complicity']
# Which chapters use which chassis (simplified mapping)
ch_map = {
    0:[3],1:[6],2:[5],3:[4,8],4:[6,9],5:[6],
    6:[14],7:[7],8:[15],9:[4],10:[12],11:[5,9],
    12:[5],13:[10],14:[4],15:[11],16:[17],17:[14],18:[3],19:[16],20:[17]
}
ch_labels = [f'{i}' for i in range(3,18)]
x_start = 120
y_start = 40
cell_w = 36
cell_h = 20

# Column headers
for ci, ch in enumerate(ch_labels):
    svg += f'<text x="{x_start + ci*cell_w + cell_w//2}" y="{y_start}" text-anchor="middle" font-family="Georgia" font-size="7" fill="{GRAY}">Ch{ch}</text>\n'

# Rows
for ri, name in enumerate(chassis_names):
    y = y_start + 10 + ri * cell_h
    svg += f'<text x="{x_start - 5}" y="{y + 13}" text-anchor="end" font-family="Georgia" font-size="7" fill="{BROWN}">{ri+1}. {name}</text>\n'
    chapters_used = ch_map.get(ri, [])
    for ci, ch_num in enumerate(range(3, 18)):
        cx = x_start + ci * cell_w
        if ch_num in chapters_used:
            svg += f'<rect x="{cx+2}" y="{y+2}" width="{cell_w-4}" height="{cell_h-4}" rx="2" fill="{BROWN}" opacity="0.7"/>\n'
        else:
            svg += f'<rect x="{cx+2}" y="{y+2}" width="{cell_w-4}" height="{cell_h-4}" rx="2" fill="{FILL}" stroke="{GRAY}" stroke-width="0.3"/>\n'

svg += '</svg>'
save(svg, 'chassis_chapter_map', 1400, 1000)

# 3. Eight Questions decision flowchart
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 500 600">
  <text x="250" y="20" text-anchor="middle" font-family="Georgia" font-size="13" fill="{BROWN}">Detection Flowchart</text>
  
  <rect x="150" y="35" width="200" height="35" rx="17" fill="{BROWN}"/>
  <text x="250" y="57" text-anchor="middle" font-family="Georgia" font-size="10" fill="{WHITE}">New financial decision?</text>
  
  <line x1="250" y1="70" x2="250" y2="90" stroke="{GRAY}" stroke-width="1"/>
  
  <rect x="100" y="90" width="300" height="30" rx="4" fill="{FILL}" stroke="{BROWN}" stroke-width="1"/>
  <text x="250" y="109" text-anchor="middle" font-family="Georgia" font-size="9" fill="{BROWN}">Step 1: Ask the 5 category questions</text>
  
  <line x1="250" y1="120" x2="250" y2="135" stroke="{GRAY}" stroke-width="1"/>
'''
cat_qs = [
    'Who holds the time risk?',
    'Who knows more?',
    'Who controls the exit?',
    'Who do I believe?',
    'Who bears the consequences?'
]
y = 135
for i, q in enumerate(cat_qs):
    svg += f'<rect x="120" y="{y}" width="260" height="22" rx="3" fill="{CARD}" stroke="{GRAY}" stroke-width="0.5"/>\n'
    svg += f'<text x="250" y="{y+15}" text-anchor="middle" font-family="Georgia" font-size="8" fill="{BROWN}">{q}</text>\n'
    y += 26

svg += f'''
  <line x1="250" y1="{y}" x2="250" y2="{y+15}" stroke="{GRAY}" stroke-width="1"/>
  <polygon points="245,{y+15} 255,{y+15} 250,{y+20}" fill="{GRAY}"/>
  
  <rect x="80" y="{y+25}" width="340" height="30" rx="4" fill="{FILL}" stroke="{BROWN}" stroke-width="1"/>
  <text x="250" y="{y+44}" text-anchor="middle" font-family="Georgia" font-size="9" fill="{BROWN}">Step 2: If any answer is uncomfortable, ask the 8 questions</text>
  
  <line x1="250" y1="{y+55}" x2="250" y2="{y+70}" stroke="{GRAY}" stroke-width="1"/>
'''
y = y + 70
det_qs = [
    '1. Where is my money going?',
    '2. Can I verify this independently?',
    '3. Can I leave?',
    '4. Am I being rushed?',
    '5. Does my introducer profit?',
    '6. Can I monitor the proxy?',
    '7. Does the helper profit?',
    '8. Has quality declined?'
]
for i, q in enumerate(det_qs):
    fill = BROWN if i == 3 else CARD  # Q4 highlighted
    text_fill = WHITE if i == 3 else BROWN
    svg += f'<rect x="120" y="{y}" width="260" height="22" rx="3" fill="{fill}" stroke="{BROWN}" stroke-width="0.5"/>\n'
    svg += f'<text x="250" y="{y+15}" text-anchor="middle" font-family="Georgia" font-size="8" fill="{text_fill}">{q}</text>\n'
    y += 26

svg += f'''
  <line x1="250" y1="{y}" x2="250" y2="{y+12}" stroke="{GRAY}" stroke-width="1"/>
  <polygon points="245,{y+12} 255,{y+12} 250,{y+17}" fill="{GRAY}"/>
  
  <rect x="100" y="{y+20}" width="300" height="30" rx="15" fill="{AMBER}" opacity="0.9"/>
  <text x="250" y="{y+39}" text-anchor="middle" font-family="Georgia" font-size="9" fill="{WHITE}">Verify before you commit. Never rush.</text>
'''
svg += '</svg>'
save(svg, 'detection_flowchart', 1000, 1200)

# 4. Escalation gradient bars (one per chapter)
print("\n  Generating gradient bars...")
chapter_stages = {
    3: 2, 4: 2, 5: 3, 6: 4, 7: 3, 8: 2,
    9: 4, 10: 4, 11: 3, 12: 4, 13: 3, 14: 2,
    15: 4, 16: 4, 17: 2,
}
stage_labels = ['Normal', 'Tilted', 'Extractive', 'Criminal']
stage_colors = [GRAY, AMBER, BROWN, BROWN]
stage_opacities = ['0.3', '0.5', '0.7', '1.0']

for ch, stage in chapter_stages.items():
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 50">\n'
    for i in range(4):
        x = 10 + i * 95
        fill = stage_colors[i]
        opacity = stage_opacities[i] if i < stage else '0.15'
        svg += f'  <rect x="{x}" y="5" width="85" height="22" rx="3" fill="{fill}" opacity="{opacity}"/>\n'
        text_fill = WHITE if (i < stage and i >= 2) else (BROWN if i < stage else GRAY)
        svg += f'  <text x="{x+42}" y="20" text-anchor="middle" font-family="Georgia" font-size="8" fill="{text_fill}">{stage_labels[i]}</text>\n'
    # Marker dot
    dot_x = 10 + (stage - 1) * 95 + 42
    svg += f'  <circle cx="{dot_x}" cy="38" r="4" fill="{BROWN}"/>\n'
    svg += f'  <text x="{dot_x}" y="48" text-anchor="middle" font-family="Georgia" font-size="6" fill="{GRAY}">This chapter</text>\n'
    svg += '</svg>'
    save(svg, f'gradient_ch{ch}', 800, 100)

# ═══════════════════════════════════════════
# TIER 2
# ═══════════════════════════════════════════

print("\n=== TIER 2 ===")

# 5-8. Combo play stack diagrams
combos = [
    ('combo_inner_circle', 'The Inner Circle', ['Social Proof (#13)', 'Exclusivity (#12)', 'Prepaid (#1)'], 'Ch 5'),
    ('combo_pig_butchering', 'The Pig Butchering Stack', ['Emotional Leverage (#14)', 'Exclusivity (#12)', 'Phantom Asset (#5)'], 'Ch 9'),
    ('combo_marketplace', 'The Marketplace Squeeze', ['Platform (#7)', 'Labor Arbitrage (#18)', 'Decay (#19)'], 'Ch 14'),
    ('combo_institutional', 'The Institutional Predator', ['Regulatory Capture (#9)', 'Collateral (#8)', 'Proxy (#17)'], 'Ch 15'),
]

for fname, title, layers, ch_ref in combos:
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 350 180">
  <text x="175" y="16" text-anchor="middle" font-family="Georgia" font-size="10" fill="{BROWN}">{title} ({ch_ref})</text>
'''
    for i, layer in enumerate(layers):
        x = 30 + i * 25
        w = 290 - i * 50
        y = 30 + i * 45
        fill = BROWN if i == 0 else (FILL if i == 2 else CARD)
        text_fill = WHITE if i == 0 else BROWN
        svg += f'  <rect x="{x}" y="{y}" width="{w}" height="35" rx="4" fill="{fill}" stroke="{BROWN}" stroke-width="1"/>\n'
        svg += f'  <text x="{x + w//2}" y="{y+22}" text-anchor="middle" font-family="Georgia" font-size="9" fill="{text_fill}">{layer}</text>\n'
    svg += '</svg>'
    save(svg, fname, 700, 360)

# 9. Part divider illustrations (6)
part_visuals = [
    ('part_i', 'I', 'Your First Paycheck', 'M30,40 L50,20 L70,40 L90,25 L110,40'),
    ('part_ii', 'II', 'Your First Big Purchase', 'M30,25 L70,25 L70,50 L30,50 Z'),
    ('part_iii', 'III', 'Your First Investment', 'M50,20 L80,35 L65,55 L35,55 L20,35 Z'),
    ('part_iv', 'IV', 'Your First Responsibility', 'M50,20 L50,50 M30,35 L70,35'),
    ('part_v', 'V', 'Your First Time in the System', 'M20,35 Q50,10 80,35 Q110,60 140,35'),
    ('part_vi', 'VI', 'When You Are Already a Victim', 'M30,45 Q50,15 70,45 M40,40 L60,40'),
]
for fname, num, title, path_d in part_visuals:
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 100">
  <path d="{path_d}" fill="none" stroke="{BROWN}" stroke-width="1.5" opacity="0.5" transform="translate(50,10)"/>
  <text x="100" y="85" text-anchor="middle" font-family="Georgia" font-size="8" fill="{GRAY}" letter-spacing="2">PART {num}</text>
</svg>'''
    save(svg, fname, 400, 200)

# 10. Victim journey timeline (Ch 10)
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 200">
  <text x="300" y="18" text-anchor="middle" font-family="Georgia" font-size="11" fill="{BROWN}">The Romance Scam Timeline</text>
  <line x1="30" y1="80" x2="570" y2="80" stroke="{GRAY}" stroke-width="1"/>
'''
timeline = [
    (50, 'Week 1', 'First message.\nDaily texting begins.', '0.4'),
    (160, 'Month 1', 'Emotional bond.\nVideo calls. Plans.', '0.5'),
    (270, 'Month 3', 'Investment mention.\n"Try with a small amount."', '0.6'),
    (380, 'Month 4', 'First deposit.\nPlatform shows profits.', '0.8'),
    (490, 'Month 5', 'Withdrawal blocked.\n"Tax clearance" fee.', '1.0'),
]
for x, label, desc, opacity in timeline:
    svg += f'<circle cx="{x}" cy="80" r="8" fill="{BROWN}" opacity="{opacity}"/>\n'
    svg += f'<text x="{x}" y="105" text-anchor="middle" font-family="Georgia" font-size="8" fill="{BROWN}">{label}</text>\n'
    for i, line in enumerate(desc.split('\n')):
        svg += f'<text x="{x}" y="{120+i*12}" text-anchor="middle" font-family="Georgia" font-size="7" fill="{GRAY}">{line}</text>\n'

svg += '</svg>'
save(svg, 'victim_timeline', 1200, 400)

# ═══════════════════════════════════════════
# TIER 3
# ═══════════════════════════════════════════

print("\n=== TIER 3 ===")

# 11. Threat landscape infographic
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 500 340">
  <text x="250" y="18" text-anchor="middle" font-family="Georgia" font-size="12" fill="{BROWN}">The Threat Landscape (2024-2026)</text>
  <line x1="20" y1="28" x2="480" y2="28" stroke="{GRAY}" stroke-width="0.5"/>
'''
threats = [
    (70, 110, 'Fraud-as-a-Service', 'Turnkey kits sold\non Telegram', 65),
    (250, 110, 'AI Deepfakes', 'Voice cloning,\nvideo impersonation', 60),
    (430, 110, 'Crypto Plumbing', 'Instant, irreversible\ncross-border transfers', 55),
    (160, 240, 'Scam Compounds', '100,000+ workers\n$36B annually', 70),
    (340, 240, 'Victim Lists', 'Bought, sold, annotated.\n2x retargeting rate.', 50),
]
for x, y, title, desc, radius in threats:
    svg += f'<circle cx="{x}" cy="{y}" r="{radius}" fill="{FILL}" stroke="{BROWN}" stroke-width="1.2"/>\n'
    svg += f'<text x="{x}" y="{y-8}" text-anchor="middle" font-family="Georgia" font-size="9" fill="{BROWN}">{title}</text>\n'
    for i, line in enumerate(desc.split('\n')):
        svg += f'<text x="{x}" y="{y+5+i*11}" text-anchor="middle" font-family="Georgia" font-size="7" fill="{GRAY}">{line}</text>\n'

# Connecting lines
svg += f'<line x1="135" y1="110" x2="190" y2="110" stroke="{GRAY}" stroke-width="0.5" stroke-dasharray="3,3"/>\n'
svg += f'<line x1="310" y1="110" x2="375" y2="110" stroke="{GRAY}" stroke-width="0.5" stroke-dasharray="3,3"/>\n'
svg += f'<line x1="100" y1="165" x2="130" y2="200" stroke="{GRAY}" stroke-width="0.5" stroke-dasharray="3,3"/>\n'
svg += f'<line x1="280" y1="165" x2="310" y2="200" stroke="{GRAY}" stroke-width="0.5" stroke-dasharray="3,3"/>\n'

svg += '</svg>'
save(svg, 'threat_landscape', 1000, 680)

# 12. Before/After comparison (Ch 6 show flat)
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 500 200">
  <text x="250" y="18" text-anchor="middle" font-family="Georgia" font-size="11" fill="{BROWN}">What You See vs. What You Get</text>
  
  <rect x="20" y="30" width="210" height="140" rx="4" fill="{CARD}" stroke="{BROWN}" stroke-width="1.2"/>
  <text x="125" y="50" text-anchor="middle" font-family="Georgia" font-size="9" fill="{BROWN}">The Show Flat</text>
  <rect x="40" y="60" width="170" height="80" rx="2" fill="{FILL}" stroke="{GRAY}" stroke-width="0.5"/>
  <text x="125" y="90" text-anchor="middle" font-family="Georgia" font-size="8" fill="{GRAY}">Marble countertops</text>
  <text x="125" y="103" text-anchor="middle" font-family="Georgia" font-size="8" fill="{GRAY}">Imported fixtures</text>
  <text x="125" y="116" text-anchor="middle" font-family="Georgia" font-size="8" fill="{GRAY}">Professional staging</text>
  <text x="125" y="129" text-anchor="middle" font-family="Georgia" font-size="8" fill="{GRAY}">Bused-in "buyers"</text>
  
  <text x="250" y="105" text-anchor="middle" font-family="Georgia" font-size="16" fill="{GRAY}">vs.</text>
  
  <rect x="270" y="30" width="210" height="140" rx="4" fill="{CARD}" stroke="{GRAY}" stroke-width="1.2" stroke-dasharray="4,3"/>
  <text x="375" y="50" text-anchor="middle" font-family="Georgia" font-size="9" fill="{GRAY}">The Reality</text>
  <rect x="290" y="60" width="170" height="80" rx="2" fill="{WHITE}" stroke="{GRAY}" stroke-width="0.5" stroke-dasharray="3,3"/>
  <text x="375" y="90" text-anchor="middle" font-family="Georgia" font-size="8" fill="{GRAY}">Agricultural land</text>
  <text x="375" y="103" text-anchor="middle" font-family="Georgia" font-size="8" fill="{GRAY}">No construction permits</text>
  <text x="375" y="116" text-anchor="middle" font-family="Georgia" font-size="8" fill="{GRAY}">Shell company ownership</text>
  <text x="375" y="129" text-anchor="middle" font-family="Georgia" font-size="8" fill="{GRAY}">6,700 victims</text>
</svg>'''
save(svg, 'before_after', 1000, 400)

print(f"\n=== TOTAL: {len(os.listdir(OUT))} visual assets generated ===")
