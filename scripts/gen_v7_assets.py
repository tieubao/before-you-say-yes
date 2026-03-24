#!/usr/bin/env python3
"""Generate chapter icons and inline diagrams for V7: Before You Say Yes"""

import cairosvg
from PIL import Image
import os

BROWN = '#451A03'
GRAY = '#A8A29E'
FILL_LIGHT = '#F0EFED'
FILL_CARD = '#F7F6F5'
WHITE = '#FFFFFF'

import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ICON_DIR = os.path.join(ROOT, 'assets', 'icons')
DIAG_DIR = os.path.join(ROOT, 'assets', 'diagrams')

def save_icon(svg_str, name):
    """Save SVG as PNG icon at 2x resolution"""
    png_path = f'{ICON_DIR}/{name}.png'
    cairosvg.svg2png(bytestring=svg_str.encode(), write_to=png_path, output_width=1200, output_height=960)
    print(f'  Icon: {name}.png')

def save_diagram(svg_str, name, width=None, height=None):
    """Save SVG as PNG diagram at 2x resolution"""
    png_path = f'{DIAG_DIR}/{name}.png'
    kw = {}
    if width: kw['output_width'] = width
    if height: kw['output_height'] = height
    cairosvg.svg2png(bytestring=svg_str.encode(), write_to=png_path, **kw)
    # Read back dimensions
    img = Image.open(png_path)
    w, h = img.size
    ratio = h / w
    print(f'  Diagram: {name}.png ({w}x{h}, ratio={ratio:.3f})')
    return ratio

def icon_svg(shapes, label):
    """Wrap shapes in standard icon SVG"""
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 320">
  <style>text {{ stroke: none; }}</style>
  <g stroke="{BROWN}" fill="none" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
    {shapes}
  </g>
  <text x="200" y="306" text-anchor="middle" font-family="Georgia, serif"
    font-size="13" letter-spacing="4" fill="{BROWN}">
    {label}
  </text>
</svg>'''

# ─── CHAPTER ICONS ────────────────────────────────

print("=== GENERATING CHAPTER ICONS ===")

# Opening: Hair wash / receipt
save_icon(icon_svg('''
  <rect x="150" y="40" width="100" height="140" rx="4"/>
  <line x1="170" y1="70" x2="230" y2="70"/>
  <line x1="170" y1="90" x2="220" y2="90"/>
  <line x1="170" y1="110" x2="210" y2="110"/>
  <line x1="170" y1="140" x2="230" y2="140"/>
  <circle cx="200" cy="165" r="4" fill="{BROWN}"/>
  <path d="M180 200 Q200 220 220 200" opacity="0.4"/>
'''.format(BROWN=BROWN), 'THE RECEIPT'), 'opening')

# Ch1: 21 Containers - grid of small boxes
save_icon(icon_svg('''
  <g opacity="0.3">
    {boxes}
  </g>
  <rect x="155" y="80" width="40" height="30" rx="3" opacity="0.8"/>
  <rect x="205" y="80" width="40" height="30" rx="3" opacity="0.8"/>
  <rect x="155" y="120" width="40" height="30" rx="3" opacity="0.6"/>
  <rect x="205" y="120" width="40" height="30" rx="3" opacity="0.6"/>
  <rect x="155" y="160" width="40" height="30" rx="3" opacity="0.4"/>
  <rect x="205" y="160" width="40" height="30" rx="3" opacity="0.4"/>
'''.format(boxes=''.join(f'<rect x="{100+c*50}" y="{50+r*40}" width="30" height="22" rx="2"/>' for r in range(5) for c in range(4))), 'THE CONTAINERS'), 'ch01')

# Ch2: Escalation gradient - rising steps
save_icon(icon_svg(f'''
  <rect x="80" y="190" width="60" height="30" rx="2" opacity="0.3"/>
  <rect x="150" y="150" width="60" height="70" rx="2" opacity="0.5"/>
  <rect x="220" y="110" width="60" height="110" rx="2" opacity="0.7"/>
  <rect x="290" y="60" width="60" height="160" rx="2" opacity="0.9"/>
  <path d="M110 180 L180 140 L250 100 L320 55" stroke-width="1.5" stroke-dasharray="4,3"/>
''', 'THE GRADIENT'), 'ch02')

# Ch3: Membership Trap - card with stamp marks
save_icon(icon_svg(f'''
  <rect x="120" y="60" width="160" height="100" rx="6"/>
  <circle cx="155" cy="105" r="10" fill="{BROWN}" opacity="0.3"/>
  <circle cx="185" cy="105" r="10" fill="{BROWN}" opacity="0.3"/>
  <circle cx="215" cy="105" r="10" fill="{BROWN}" opacity="0.3"/>
  <circle cx="245" cy="105" r="10" opacity="0.5"/>
  <line x1="140" y1="80" x2="220" y2="80" opacity="0.5"/>
  <line x1="120" y1="180" x2="280" y2="180" stroke-dasharray="6,3" opacity="0.3"/>
  <text x="200" y="200" text-anchor="middle" font-family="Georgia" font-size="9" fill="{GRAY}">EXPIRED</text>
''', 'THE MEMBERSHIP'), 'ch03')

# Ch4: Contract Trap - document with lock
save_icon(icon_svg(f'''
  <rect x="140" y="40" width="120" height="160" rx="4"/>
  <line x1="160" y1="70" x2="240" y2="70" opacity="0.4"/>
  <line x1="160" y1="90" x2="240" y2="90" opacity="0.4"/>
  <line x1="160" y1="110" x2="230" y2="110" opacity="0.4"/>
  <line x1="160" y1="130" x2="220" y2="130" opacity="0.4"/>
  <line x1="160" y1="150" x2="240" y2="150" opacity="0.4"/>
  <rect x="185" y="168" width="30" height="24" rx="4"/>
  <path d="M193 168 V158 A7 7 0 0 1 207 158 V168" fill="none"/>
''', 'THE CONTRACT'), 'ch04')

# Ch5: Side Hustle - pyramid/network
save_icon(icon_svg(f'''
  <circle cx="200" cy="60" r="12"/>
  <circle cx="160" cy="120" r="10" opacity="0.7"/>
  <circle cx="240" cy="120" r="10" opacity="0.7"/>
  <circle cx="130" cy="175" r="8" opacity="0.4"/>
  <circle cx="170" cy="175" r="8" opacity="0.4"/>
  <circle cx="230" cy="175" r="8" opacity="0.4"/>
  <circle cx="270" cy="175" r="8" opacity="0.4"/>
  <line x1="200" y1="72" x2="160" y2="110"/>
  <line x1="200" y1="72" x2="240" y2="110"/>
  <line x1="160" y1="130" x2="130" y2="167" opacity="0.5"/>
  <line x1="160" y1="130" x2="170" y2="167" opacity="0.5"/>
  <line x1="240" y1="130" x2="230" y2="167" opacity="0.5"/>
  <line x1="240" y1="130" x2="270" y2="167" opacity="0.5"/>
''', 'THE NETWORK'), 'ch05')

# Ch6: Show Flat - building facade with curtain
save_icon(icon_svg(f'''
  <rect x="130" y="60" width="140" height="160" rx="2"/>
  <rect x="145" y="80" width="40" height="35" rx="1" opacity="0.5"/>
  <rect x="215" y="80" width="40" height="35" rx="1" opacity="0.5"/>
  <rect x="145" y="130" width="40" height="35" rx="1" opacity="0.5"/>
  <rect x="215" y="130" width="40" height="35" rx="1" opacity="0.5"/>
  <rect x="180" y="180" width="40" height="40" rx="1"/>
  <line x1="130" y1="60" x2="200" y2="35" opacity="0.3"/>
  <line x1="200" y1="35" x2="270" y2="60" opacity="0.3"/>
''', 'THE SHOW FLAT'), 'ch06')

# Ch7: Loan / Land - field with document overlay
save_icon(icon_svg(f'''
  <path d="M80 180 Q140 140 200 160 Q260 180 320 150" opacity="0.3"/>
  <path d="M80 200 Q140 160 200 180 Q260 200 320 170" opacity="0.3"/>
  <rect x="155" y="55" width="90" height="120" rx="3"/>
  <line x1="170" y1="80" x2="230" y2="80" opacity="0.4"/>
  <line x1="170" y1="100" x2="220" y2="100" opacity="0.4"/>
  <circle cx="200" cy="140" r="15" opacity="0.5"/>
  <line x1="190" y1="140" x2="210" y2="140"/>
  <line x1="200" y1="130" x2="200" y2="150"/>
''', 'THE LOAN'), 'ch07')

# Ch8: Expert - magnifying glass over document
save_icon(icon_svg(f'''
  <rect x="130" y="50" width="100" height="130" rx="3" opacity="0.4"/>
  <line x1="150" y1="75" x2="210" y2="75" opacity="0.3"/>
  <line x1="150" y1="95" x2="210" y2="95" opacity="0.3"/>
  <line x1="150" y1="115" x2="200" y2="115" opacity="0.3"/>
  <circle cx="230" cy="120" r="35"/>
  <line x1="255" y1="145" x2="285" y2="175" stroke-width="3"/>
  <text x="230" y="126" text-anchor="middle" font-family="Georgia" font-size="16" fill="{BROWN}">?</text>
''', 'THE EXPERT'), 'ch08')

# Ch9: Phantom Asset - screen with fake chart
save_icon(icon_svg(f'''
  <rect x="120" y="50" width="160" height="120" rx="6"/>
  <rect x="120" y="50" width="160" height="20" rx="6" fill="{BROWN}" opacity="0.2"/>
  <polyline points="140,150 170,130 190,140 220,100 250,90" opacity="0.6"/>
  <circle cx="250" cy="90" r="4" fill="{BROWN}" opacity="0.6"/>
  <line x1="140" y1="80" x2="140" y2="155" opacity="0.3"/>
  <line x1="140" y1="155" x2="265" y2="155" opacity="0.3"/>
  <text x="200" y="200" text-anchor="middle" font-family="Georgia" font-size="10" fill="{GRAY}">FABRICATED</text>
''', 'THE PHANTOM'), 'ch09')

# Ch10: Relationship Con - two profiles with broken connection
save_icon(icon_svg(f'''
  <circle cx="140" cy="100" r="25"/>
  <circle cx="260" cy="100" r="25"/>
  <line x1="165" y1="100" x2="190" y2="100" stroke-dasharray="4,3" opacity="0.5"/>
  <line x1="210" y1="100" x2="235" y2="100" stroke-dasharray="4,3" opacity="0.5"/>
  <path d="M193 95 L200 100 L193 105" fill="none" opacity="0.5"/>
  <path d="M207 95 L200 100 L207 105" fill="none" opacity="0.5"/>
  <circle cx="140" cy="90" r="8" opacity="0.4"/>
  <path d="M125 110 Q140 125 155 110" opacity="0.4"/>
  <circle cx="260" cy="90" r="8" opacity="0.4"/>
  <rect x="248" y="108" width="24" height="4" rx="1" opacity="0.4"/>
  <line x1="200" y1="140" x2="200" y2="180" stroke-dasharray="3,3" opacity="0.3"/>
  <text x="200" y="175" text-anchor="middle" font-family="Georgia" font-size="9" fill="{GRAY}">SCRIPTED</text>
''', 'THE RELATIONSHIP'), 'ch10')

# Ch11: Trusted Helper - key/hand
save_icon(icon_svg(f'''
  <circle cx="180" cy="90" r="30" opacity="0.4"/>
  <rect x="175" y="118" width="10" height="60" rx="2"/>
  <rect x="185" y="145" width="20" height="8" rx="1"/>
  <rect x="185" y="160" width="15" height="8" rx="1"/>
  <path d="M230 80 Q260 80 260 110 Q260 140 230 140" opacity="0.3"/>
  <line x1="230" y1="110" x2="260" y2="110" opacity="0.3"/>
''', 'THE CUSTODIAN'), 'ch11')

# Ch12: Call from Police - phone with warning
save_icon(icon_svg(f'''
  <rect x="165" y="40" width="70" height="130" rx="10"/>
  <rect x="175" y="55" width="50" height="85" rx="2" opacity="0.2"/>
  <circle cx="200" cy="155" r="5" opacity="0.4"/>
  <polygon points="200,70 210,88 190,88" fill="{BROWN}" opacity="0.5"/>
  <rect x="197" y="78" width="6" height="3" fill="{WHITE}"/>
  <line x1="140" y1="60" x2="155" y2="75" stroke-dasharray="3,3" opacity="0.4"/>
  <line x1="245" y1="60" x2="260" y2="45" stroke-dasharray="3,3" opacity="0.4"/>
  <line x1="250" y1="90" x2="265" y2="90" stroke-dasharray="3,3" opacity="0.4"/>
''', 'THE CALL'), 'ch12')

# Ch13: Family Fixer - family tree with one dark node
save_icon(icon_svg(f'''
  <circle cx="200" cy="55" r="12" opacity="0.4"/>
  <line x1="200" y1="67" x2="200" y2="90"/>
  <line x1="150" y1="90" x2="250" y2="90"/>
  <line x1="150" y1="90" x2="150" y2="110"/>
  <line x1="200" y1="90" x2="200" y2="110"/>
  <line x1="250" y1="90" x2="250" y2="110"/>
  <circle cx="150" cy="122" r="12" opacity="0.4"/>
  <circle cx="200" cy="122" r="12" fill="{BROWN}" opacity="0.7"/>
  <circle cx="250" cy="122" r="12" opacity="0.4"/>
  <line x1="200" y1="134" x2="200" y2="160"/>
  <path d="M180 170 Q200 190 220 170" opacity="0.3"/>
''', 'THE FIXER'), 'ch13')

# Ch14: Platform Squeeze - platform with arrows squeezing
save_icon(icon_svg(f'''
  <rect x="140" y="70" width="120" height="80" rx="4"/>
  <circle cx="200" cy="110" r="15" opacity="0.5"/>
  <path d="M100 90 L135 110" stroke-width="2.5"/>
  <path d="M300 90 L265 110" stroke-width="2.5"/>
  <path d="M100 130 L135 110" stroke-width="2.5"/>
  <path d="M300 130 L265 110" stroke-width="2.5"/>
  <line x1="170" y1="180" x2="230" y2="180" opacity="0.3"/>
  <path d="M170 175 L170 185" opacity="0.3"/>
  <path d="M230 175 L230 185" opacity="0.3"/>
''', 'THE PLATFORM'), 'ch14')

# Ch15: Rules That Protect Them - shield with crack
save_icon(icon_svg(f'''
  <path d="M200 40 L260 65 L260 140 Q260 190 200 210 Q140 190 140 140 L140 65 Z"/>
  <line x1="200" y1="90" x2="200" y2="160" stroke-dasharray="4,4" opacity="0.5"/>
  <path d="M190 120 L200 130 L220 100" opacity="0.6"/>
  <line x1="175" y1="75" x2="200" y2="90" opacity="0.3"/>
  <line x1="225" y1="75" x2="200" y2="90" opacity="0.3"/>
''', 'THE RULES'), 'ch15')

# Ch16: Second Bite - hook returning
save_icon(icon_svg(f'''
  <path d="M150 80 Q200 40 250 80" opacity="0.4"/>
  <path d="M250 80 L250 140"/>
  <path d="M250 140 Q250 170 220 170 Q190 170 190 140"/>
  <path d="M190 140 L190 120"/>
  <path d="M183 128 L190 120 L197 128"/>
  <circle cx="150" cy="100" r="6" fill="{BROWN}" opacity="0.3"/>
  <circle cx="190" cy="190" r="6" fill="{BROWN}" opacity="0.5"/>
''', 'THE SECOND BITE'), 'ch16')

# Ch17: Complicity - handshake with shadow
save_icon(icon_svg(f'''
  <path d="M140 110 L170 90 L200 110 L230 90 L260 110" opacity="0.6"/>
  <path d="M155 120 Q200 150 245 120" opacity="0.3"/>
  <rect x="155" y="140" width="90" height="50" rx="3" opacity="0.3"/>
  <line x1="170" y1="155" x2="230" y2="155" opacity="0.2"/>
  <line x1="170" y1="170" x2="220" y2="170" opacity="0.2"/>
  <text x="200" y="210" text-anchor="middle" font-family="Georgia" font-size="9" fill="{GRAY}">SIGNED</text>
''', 'THE SIGNATURE'), 'ch17')

# Ch18: 8 Questions - shield with question mark
save_icon(icon_svg(f'''
  <path d="M200 40 L270 70 L270 150 Q270 200 200 220 Q130 200 130 150 L130 70 Z"/>
  <text x="200" y="150" text-anchor="middle" font-family="Georgia" font-size="48" fill="{BROWN}">8</text>
''', 'THE QUESTIONS'), 'ch18')

print(f"\nGenerated {len(os.listdir(ICON_DIR))} icons")

# ─── INLINE DIAGRAMS ──────────────────────────────

print("\n=== GENERATING INLINE DIAGRAMS ===")

aspects = {}

# 1. Four-stage escalation gradient (Ch 2)
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 200">
  <rect x="10" y="130" width="100" height="50" rx="4" stroke="{BROWN}" fill="{FILL_CARD}" stroke-width="1.5"/>
  <text x="60" y="150" text-anchor="middle" font-family="Georgia" font-size="11" fill="{BROWN}">Stage 1</text>
  <text x="60" y="168" text-anchor="middle" font-family="Georgia" font-size="8" fill="{GRAY}">Normal</text>
  
  <rect x="130" y="95" width="100" height="50" rx="4" stroke="{BROWN}" fill="{FILL_LIGHT}" stroke-width="1.5"/>
  <text x="180" y="115" text-anchor="middle" font-family="Georgia" font-size="11" fill="{BROWN}">Stage 2</text>
  <text x="180" y="133" text-anchor="middle" font-family="Georgia" font-size="8" fill="{GRAY}">Tilted</text>
  
  <rect x="250" y="60" width="100" height="50" rx="4" stroke="{BROWN}" fill="{FILL_LIGHT}" stroke-width="1.5" opacity="0.8"/>
  <text x="300" y="80" text-anchor="middle" font-family="Georgia" font-size="11" fill="{BROWN}">Stage 3</text>
  <text x="300" y="98" text-anchor="middle" font-family="Georgia" font-size="8" fill="{GRAY}">Extractive</text>
  
  <rect x="370" y="25" width="100" height="50" rx="4" stroke="{BROWN}" fill="{BROWN}" stroke-width="1.5"/>
  <text x="420" y="45" text-anchor="middle" font-family="Georgia" font-size="11" fill="{WHITE}">Stage 4</text>
  <text x="420" y="63" text-anchor="middle" font-family="Georgia" font-size="8" fill="{FILL_LIGHT}">Criminal</text>
  
  <line x1="110" y1="145" x2="130" y2="120" stroke="{GRAY}" stroke-width="1" stroke-dasharray="4,3"/>
  <line x1="230" y1="110" x2="250" y2="85" stroke="{GRAY}" stroke-width="1" stroke-dasharray="4,3"/>
  <line x1="350" y1="75" x2="370" y2="50" stroke="{GRAY}" stroke-width="1" stroke-dasharray="4,3"/>
</svg>'''
aspects['escalation_gradient'] = save_diagram(svg, 'escalation_gradient', 960, 400)

# 2. Five families overview (Ch 1)
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 300">
  <text x="240" y="20" text-anchor="middle" font-family="Georgia" font-size="13" fill="{BROWN}">The Five Families</text>
  
  <rect x="10" y="40" width="200" height="44" rx="4" stroke="{BROWN}" fill="{FILL_CARD}" stroke-width="1.2"/>
  <text x="20" y="58" font-family="Georgia" font-size="10" fill="{BROWN}">Time-based</text>
  <text x="20" y="74" font-family="Georgia" font-size="8" fill="{GRAY}">Who holds the time risk?</text>
  
  <rect x="10" y="92" width="200" height="44" rx="4" stroke="{BROWN}" fill="{FILL_CARD}" stroke-width="1.2"/>
  <text x="20" y="110" font-family="Georgia" font-size="10" fill="{BROWN}">Information-based</text>
  <text x="20" y="126" font-family="Georgia" font-size="8" fill="{GRAY}">Who knows more?</text>
  
  <rect x="10" y="144" width="200" height="44" rx="4" stroke="{BROWN}" fill="{FILL_CARD}" stroke-width="1.2"/>
  <text x="20" y="162" font-family="Georgia" font-size="10" fill="{BROWN}">Power-based</text>
  <text x="20" y="178" font-family="Georgia" font-size="8" fill="{GRAY}">Who controls the exit?</text>
  
  <rect x="10" y="196" width="200" height="44" rx="4" stroke="{BROWN}" fill="{FILL_CARD}" stroke-width="1.2"/>
  <text x="20" y="214" font-family="Georgia" font-size="10" fill="{BROWN}">Trust-based</text>
  <text x="20" y="230" font-family="Georgia" font-size="8" fill="{GRAY}">Who do you believe?</text>
  
  <rect x="10" y="248" width="200" height="44" rx="4" stroke="{BROWN}" fill="{FILL_CARD}" stroke-width="1.2"/>
  <text x="20" y="266" font-family="Georgia" font-size="10" fill="{BROWN}">Structural</text>
  <text x="20" y="282" font-family="Georgia" font-size="8" fill="{GRAY}">Who bears the consequences?</text>
  
  <text x="240" y="58" font-family="Georgia" font-size="8" fill="{GRAY}">#1 Prepaid, #2 Forward, #3 Sunk Cost</text>
  <text x="240" y="110" font-family="Georgia" font-size="8" fill="{GRAY}">#4 Info Gap, #5 Phantom, #6 Theater</text>
  <text x="240" y="162" font-family="Georgia" font-size="8" fill="{GRAY}">#7 Platform, #8 Collateral, #9 Regulatory, #10 Contract</text>
  <text x="240" y="214" font-family="Georgia" font-size="8" fill="{GRAY}">#11 Authority, #12 Exclusivity, #13 MLM, #14 Emotional,</text>
  <text x="240" y="226" font-family="Georgia" font-size="8" fill="{GRAY}">#15 Credential, #16 Escrow, #17 Proxy</text>
  <text x="240" y="266" font-family="Georgia" font-size="8" fill="{GRAY}">#18 Labor, #19 Decay, #20 Recovery, #21 Complicity</text>
</svg>'''
aspects['five_families'] = save_diagram(svg, 'five_families', 960, 600)

# 3. Combo play stack example - Pig Butchering (Ch 9)
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 220">
  <text x="200" y="18" text-anchor="middle" font-family="Georgia" font-size="12" fill="{BROWN}">Combination Play 10: The Pig Butchering Stack</text>
  
  <rect x="50" y="35" width="300" height="40" rx="4" stroke="{BROWN}" fill="{BROWN}" stroke-width="1.2"/>
  <text x="200" y="60" text-anchor="middle" font-family="Georgia" font-size="10" fill="{WHITE}">Emotional Leverage (#14)</text>
  
  <rect x="80" y="85" width="240" height="40" rx="4" stroke="{BROWN}" fill="{FILL_LIGHT}" stroke-width="1.2"/>
  <text x="200" y="110" text-anchor="middle" font-family="Georgia" font-size="10" fill="{BROWN}">Exclusivity / Scarcity (#12)</text>
  
  <rect x="110" y="135" width="180" height="40" rx="4" stroke="{BROWN}" fill="{FILL_CARD}" stroke-width="1.2"/>
  <text x="200" y="160" text-anchor="middle" font-family="Georgia" font-size="10" fill="{BROWN}">Phantom Asset (#5)</text>
  
  <text x="200" y="200" text-anchor="middle" font-family="Georgia" font-size="8" fill="{GRAY}">Each layer reinforces the one above. The relationship makes you trust the group.</text>
  <text x="200" y="212" text-anchor="middle" font-family="Georgia" font-size="8" fill="{GRAY}">The group makes you trust the platform. The platform shows you numbers that are not real.</text>
</svg>'''
aspects['combo_stack'] = save_diagram(svg, 'combo_stack', 800, 440)

# 4. Detection Questions flow (Ch 18)
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 440 380">
  <text x="220" y="18" text-anchor="middle" font-family="Georgia" font-size="12" fill="{BROWN}">The 8 Detection Questions</text>
  <line x1="20" y1="28" x2="420" y2="28" stroke="{GRAY}" stroke-width="0.5"/>
'''
questions = [
    ("1", "Where is my money going?", "Time, Trust"),
    ("2", "Who knows more?", "Information"),
    ("3", "Can I leave?", "Power"),
    ("4", "Am I being rushed?", "ALL"),
    ("5", "Does my introducer profit?", "Trust"),
    ("6", "Can I monitor the proxy?", "Trust"),
    ("7", "Does the helper profit?", "Info, Power"),
    ("8", "Has quality declined?", "Structural"),
]
for i, (num, q, family) in enumerate(questions):
    y = 42 + i * 42
    fill = BROWN if num == "4" else FILL_CARD
    text_fill = WHITE if num == "4" else BROWN
    svg += f'''
  <rect x="20" y="{y}" width="30" height="30" rx="15" stroke="{BROWN}" fill="{fill}" stroke-width="1.2"/>
  <text x="35" y="{y+20}" text-anchor="middle" font-family="Georgia" font-size="12" fill="{text_fill}">{num}</text>
  <text x="65" y="{y+15}" font-family="Georgia" font-size="10" fill="{BROWN}">{q}</text>
  <text x="65" y="{y+28}" font-family="Georgia" font-size="7" fill="{GRAY}">Family: {family}</text>
'''
svg += '</svg>'
aspects['eight_questions'] = save_diagram(svg, 'eight_questions', 880, 760)

print(f"\nGenerated {len(os.listdir(DIAG_DIR))} diagrams")

# Print aspect ratio table for build script
print("\n=== ASPECT RATIOS ===")
for name, ratio in aspects.items():
    print(f"  '{name}': {ratio:.3f},")
