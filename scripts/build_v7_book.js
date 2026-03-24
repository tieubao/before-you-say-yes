const fs = require('fs');
const path = require('path');
const { Document, Packer, Paragraph, TextRun, Table, TableRow, TableCell, ImageRun,
        Header, Footer, AlignmentType, HeadingLevel,
        PageBreak, BorderStyle, ShadingType, WidthType,
        PageNumber, SectionType, LevelFormat } = require('docx');

// ─── DESIGN SYSTEM ─────────────────────────────────
const C = {
  primary: '451A03', secondary: '92400E', accent: 'B45309',
  body: '1C1917', muted: 'A8A29E', fill: 'F0EFED', white: 'FFFFFF',
};
const FONT = 'Georgia';
const PAGE_W = 8640, PAGE_H = 12960;
const M_TOP = 1296, M_BOT = 1296, M_IN = 1152, M_OUT = 1008;
const CONTENT_W = PAGE_W - M_IN - M_OUT; // 6480 DXA

// ─── LOAD MANUSCRIPT ──────────────────────────────
const md = fs.readFileSync(path.resolve(__dirname, '../src/before_you_say_yes.md'), 'utf8');

// ─── LOAD ICONS ───────────────────────────────────
const ICON_DIR = path.resolve(__dirname, '../assets/icons');
const icons = {};
const iconMap = {
  'Opening': 'opening',
  'Chapter 1': 'ch01', 'Chapter 2': 'ch02', 'Chapter 3': 'ch03',
  'Chapter 4': 'ch04', 'Chapter 5': 'ch05', 'Chapter 6': 'ch06',
  'Chapter 7': 'ch07', 'Chapter 8': 'ch08', 'Chapter 9': 'ch09',
  'Chapter 10': 'ch10', 'Chapter 11': 'ch11', 'Chapter 12': 'ch12',
  'Chapter 13': 'ch13', 'Chapter 14': 'ch14', 'Chapter 15': 'ch15',
  'Chapter 16': 'ch16', 'Chapter 17': 'ch17', 'Chapter 18': 'ch18',
};
for (const [key, file] of Object.entries(iconMap)) {
  const p = `${ICON_DIR}/${file}.png`;
  if (fs.existsSync(p)) icons[key] = fs.readFileSync(p);
}
console.log(`Loaded ${Object.keys(icons).length} icons`);

// ─── LOAD DIAGRAMS ────────────────────────────────
const DIAG_DIR = path.resolve(__dirname, '../assets/diagrams');
const NEW_VIS_DIR = path.resolve(__dirname, '../assets/visuals');
const diagrams = {};
// Load original diagrams
const diagramFiles = {
  'escalation_gradient': 'escalation_gradient.png',
  'five_families': 'five_families.png',
  'combo_stack': 'combo_stack.png',
  'eight_questions': 'eight_questions.png',
};
for (const [key, file] of Object.entries(diagramFiles)) {
  const p = `${DIAG_DIR}/${file}`;
  if (fs.existsSync(p)) diagrams[key] = fs.readFileSync(p);
}
// Load new visuals
for (const f of fs.readdirSync(NEW_VIS_DIR)) {
  if (f.endsWith('.png')) {
    const key = f.replace('.png', '');
    diagrams[key] = fs.readFileSync(`${NEW_VIS_DIR}/${f}`);
  }
}
console.log(`Loaded ${Object.keys(diagrams).length} diagrams`);

// Diagram triggers: H2 heading text -> diagram key
const diagramTriggers = {
  'The four stages': 'escalation_gradient',
  'The five categories': 'category_wheel',
  'The stack': 'combo_stack',
  'The questions': 'eight_questions',
  'How to use them': 'detection_flowchart',
  'The bus, the gallery, and the deposit': 'before_after',
  'The fattening': 'victim_timeline',
  'The landscape right now': 'threat_landscape',
  'The side hustle that recruited you': 'combo_inner_circle',
  'The group': 'combo_pig_butchering',
  'What connects these two scenes': 'combo_marketplace',
  'The woman who controlled a bank': 'combo_institutional',
};
const diagramAspects = {
  'escalation_gradient': 0.417,
  'category_wheel': 1.0,
  'combo_stack': 0.550,
  'eight_questions': 0.864,
  'detection_flowchart': 1.2,
  'before_after': 0.4,
  'victim_timeline': 0.333,
  'threat_landscape': 0.68,
  'combo_inner_circle': 0.514,
  'combo_pig_butchering': 0.514,
  'combo_marketplace': 0.514,
  'combo_institutional': 0.514,
  'chassis_chapter_map': 0.714,
};

// ─── MARKDOWN PARSER HELPERS ──────────────────────
function makeRuns(text, size, color, baseItalic) {
  const runs = [];
  // Split on bold (**...**) then italic (*...*)
  const parts = text.split(/(\*\*[^*]+\*\*)/);
  for (const p of parts) {
    if (p.startsWith('**') && p.endsWith('**')) {
      runs.push(new TextRun({ text: p.slice(2,-2), bold: true, font: FONT, size: size||22, color: color||C.body }));
    } else if (p.length > 0) {
      const ips = p.split(/(\*[^*]+\*)/g);
      for (const ip of ips) {
        if (ip.startsWith('*') && ip.endsWith('*') && ip.length > 2) {
          runs.push(new TextRun({ text: ip.slice(1,-1), italics: true, font: FONT, size: size||22, color: color||C.body }));
        } else if (ip.length > 0) {
          runs.push(new TextRun({ text: ip, font: FONT, size: size||22, color: color||C.body, italics: baseItalic||false }));
        }
      }
    }
  }
  return runs;
}

function accentBar() {
  return new Paragraph({
    spacing: { after: 400 },
    border: { bottom: { style: BorderStyle.SINGLE, size: 6, color: C.accent, space: 4 } },
    children: []
  });
}

function separator() {
  return new Paragraph({
    spacing: { before: 400, after: 400 },
    alignment: AlignmentType.CENTER,
    children: [new TextRun({ text: '\u00B7  \u00B7  \u00B7', font: FONT, size: 22, color: C.muted })]
  });
}

// ─── PARSE MANUSCRIPT ──────────────────────────────
const lines = md.split('\n');
const elements = [];
let inBlockquote = false;
let blockquoteLines = [];

function flushBlockquote() {
  if (blockquoteLines.length > 0) {
    elements.push({ type: 'quote', text: blockquoteLines.join('\n') });
    blockquoteLines = [];
  }
  inBlockquote = false;
}

for (const line of lines) {
  const trimmed = line.trim();
  if (trimmed === '---') { flushBlockquote(); continue; }
  
  // Blockquote continuation
  if (/^>\s?/.test(trimmed)) {
    const qText = trimmed.replace(/^>\s?/, '');
    // If this line starts a new CHASSIS block and we already have content, flush first
    if (/^\*\*CHASSIS #/.test(qText) && blockquoteLines.length > 0) {
      flushBlockquote();
    }
    if (qText.length > 0) blockquoteLines.push(qText);
    inBlockquote = true;
    continue;
  } else if (inBlockquote && trimmed === '') {
    // Empty line: flush current blockquote, start fresh
    flushBlockquote();
    continue;
  } else {
    flushBlockquote();
  }
  
  if (trimmed === '') continue;
  
  // Title page
  if (/^# Before You Say Yes$/.test(trimmed)) continue; // handled in front matter
  if (/^## A System for Wealth/.test(trimmed)) continue; // subtitle, handled in front matter
  if (/^\*0xABADDEED\*$/.test(trimmed)) continue; // author, handled in front matter
  
  // Author's Note
  if (/^# Author's Note/.test(trimmed)) {
    elements.push({ type: 'section_title', text: "Author's Note" });
    continue;
  }
  
  // Also By
  if (/^# Also By/.test(trimmed)) {
    elements.push({ type: 'section_title', text: trimmed.replace(/^#\s*/, '') });
    continue;
  }
  
  // Opening
  if (/^# Opening:/.test(trimmed)) {
    elements.push({ type: 'chapter', text: trimmed.replace(/^#\s*/, '') });
    continue;
  }
  
  // Part dividers
  if (/^# Part [IVX]+:/.test(trimmed)) {
    elements.push({ type: 'part', text: trimmed.replace(/^#\s*/, '') });
    continue;
  }
  
  // Chapters
  if (/^# Chapter \d+:/.test(trimmed)) {
    elements.push({ type: 'chapter', text: trimmed.replace(/^#\s*/, '') });
    continue;
  }
  
  // Appendices
  if (/^# Appendix [A-D]:/.test(trimmed)) {
    elements.push({ type: 'section_title', text: trimmed.replace(/^#\s*/, '') });
    continue;
  }
  
  // H2 headings
  if (/^## /.test(trimmed)) {
    elements.push({ type: 'h2', text: trimmed.replace(/^##\s*/, '') });
    continue;
  }
  
  // H3 headings (Appendix A chassis entries)
  if (/^### /.test(trimmed)) {
    elements.push({ type: 'h3', text: trimmed.replace(/^###\s*/, '') });
    continue;
  }
  
  // Tables (markdown tables)
  if (/^\|/.test(trimmed)) {
    if (/^[\|\s\-:]+$/.test(trimmed)) continue; // separator row
    const cells = trimmed.split('|').filter(c => c.trim().length > 0).map(c => c.trim());
    elements.push({ type: 'table_row', cells });
    continue;
  }
  
  // Bold standalone lines
  if (/^\*\*[^*]+\*\*$/.test(trimmed) && trimmed.length < 300) {
    elements.push({ type: 'bold_line', text: trimmed.replace(/\*\*/g, '') });
    continue;
  }
  
  // Category header lines: ONLY match the specific 5 category headers
  // e.g. "**Time-based containers** answer the question: *Who holds the time risk?*"
  if (/^\*\*(Time-based|Information-based|Power-based|Trust-based|Structural) containers\*\*/.test(trimmed)) {
    elements.push({ type: 'category_header', text: trimmed.replace(/\*\*/g, '').replace(/\*/g, '') });
    continue;
  }
  
  // Numbered lists
  if (/^\d+\.\s/.test(trimmed)) {
    elements.push({ type: 'numbered', text: trimmed.replace(/^\d+\.\s*/, '') });
    continue;
  }
  
  // Bullet lists
  if (/^[-*]\s/.test(trimmed)) {
    elements.push({ type: 'bullet', text: trimmed.replace(/^[-*]\s*/, '') });
    continue;
  }
  
  // Body text
  if (trimmed.length > 0 && !trimmed.startsWith('#')) {
    elements.push({ type: 'body', text: trimmed });
  }
}
flushBlockquote();

// ─── GROUP TABLE ROWS ─────────────────────────────
// Consecutive table_row elements become a single table
for (let i = 0; i < elements.length; i++) {
  if (elements[i].type === 'table_row') {
    const rows = [elements[i].cells];
    let j = i + 1;
    while (j < elements.length && elements[j].type === 'table_row') {
      rows.push(elements[j].cells);
      j++;
    }
    elements.splice(i, j - i, { type: 'table', rows });
  }
}

console.log(`Parsed ${elements.length} elements`);

// ─── HEADERS & FOOTERS ────────────────────────────
const bookHeader = new Header({
  children: [new Paragraph({
    alignment: AlignmentType.CENTER,
    children: [new TextRun({ text: 'B E F O R E   Y O U   S A Y   Y E S', font: FONT, size: 16, color: C.muted, characterSpacing: 20 })]
  })]
});
const bookFooter = new Footer({
  children: [new Paragraph({
    border: { top: { style: BorderStyle.SINGLE, size: 1, color: C.muted, space: 4 } },
    alignment: AlignmentType.CENTER,
    children: [new TextRun({ children: [PageNumber.CURRENT], font: FONT, size: 18, color: C.muted })]
  })]
});
const emptyHeader = new Header({ children: [new Paragraph({ children: [] })] });
const emptyFooter = new Footer({ children: [new Paragraph({ children: [] })] });

const pageProps = {
  page: { size: { width: PAGE_W, height: PAGE_H }, margin: { top: M_TOP, bottom: M_BOT, left: M_IN, right: M_OUT } },
};

// ─── SECTION 1: FRONT MATTER ──────────────────────
const frontMatter = [];

// Half-title
frontMatter.push(
  new Paragraph({ spacing: { before: 4800 }, alignment: AlignmentType.CENTER, children: [
    new TextRun({ text: 'Before You Say Yes', font: FONT, size: 36, color: C.primary })
  ]}),
  new Paragraph({ children: [new PageBreak()] }),
);

// Title page
frontMatter.push(
  new Paragraph({ spacing: { before: 3200 }, alignment: AlignmentType.CENTER, children: [
    new TextRun({ text: 'BEFORE YOU SAY YES', font: FONT, size: 44, bold: true, color: C.primary, characterSpacing: 100 })
  ]}),
  new Paragraph({ spacing: { before: 300 }, alignment: AlignmentType.CENTER, children: [
    new TextRun({ text: '21 Structural Containers That Take Your Money', font: FONT, size: 24, italics: true, color: C.secondary })
  ]}),
  new Paragraph({ spacing: { before: 200 }, alignment: AlignmentType.CENTER, children: [
    new TextRun({ text: 'And the 8 Questions That Stop Them', font: FONT, size: 24, italics: true, color: C.secondary })
  ]}),
  new Paragraph({ spacing: { before: 600 }, alignment: AlignmentType.CENTER, children: [
    new TextRun({ text: '0xABADDEED', font: FONT, size: 22, color: C.body })
  ]}),
  new Paragraph({ spacing: { before: 1200 }, alignment: AlignmentType.CENTER, children: [
    new TextRun({ text: 'A System for Wealth That Lasts', font: FONT, size: 20, italics: true, color: C.muted })
  ]}),
  new Paragraph({ alignment: AlignmentType.CENTER, children: [
    new TextRun({ text: 'Volume 7', font: FONT, size: 20, italics: true, color: C.muted })
  ]}),
  new Paragraph({ children: [new PageBreak()] }),
);

// Copyright page
frontMatter.push(
  new Paragraph({ spacing: { before: 7200 }, children: [
    new TextRun({ text: 'Before You Say Yes: 21 Structural Containers That Take Your Money and the 8 Questions That Stop Them', font: FONT, size: 18, color: C.muted })
  ]}),
  new Paragraph({ spacing: { before: 200 }, children: [
    new TextRun({ text: 'A System for Wealth That Lasts, Volume 7', font: FONT, size: 18, color: C.muted })
  ]}),
  new Paragraph({ spacing: { before: 200 }, children: [
    new TextRun({ text: '\u00A9 2025 0xABADDEED. All rights reserved.', font: FONT, size: 18, color: C.muted })
  ]}),
  new Paragraph({ spacing: { before: 200 }, children: [
    new TextRun({ text: 'No part of this publication may be reproduced, distributed, or transmitted in any form without the prior written permission of the author.', font: FONT, size: 18, color: C.muted })
  ]}),
  new Paragraph({ spacing: { before: 200 }, children: [
    new TextRun({ text: 'This book is for educational purposes only and does not constitute legal or financial advice.', font: FONT, size: 18, color: C.muted })
  ]}),
  new Paragraph({ children: [new PageBreak()] }),
);

// Dedication page
frontMatter.push(
  new Paragraph({ spacing: { before: 4800 }, alignment: AlignmentType.CENTER, children: [
    new TextRun({ text: 'For anyone who lost money and blamed themselves.', font: FONT, size: 24, italics: true, color: C.secondary })
  ]}),
  new Paragraph({ spacing: { before: 200 }, alignment: AlignmentType.CENTER, children: [
    new TextRun({ text: 'The structure was the trap. Not you.', font: FONT, size: 24, italics: true, color: C.secondary })
  ]}),
  new Paragraph({ children: [new PageBreak()] }),
);

// ─── TABLE OF CONTENTS (manual) ───────────────────
frontMatter.push(
  new Paragraph({ spacing: { before: 2400, after: 400 }, children: [
    new TextRun({ text: 'Contents', font: FONT, size: 32, bold: true, color: C.primary })
  ]}),
  accentBar(),
);

// Build TOC entries from parsed elements
const tocEntries = elements.filter(el => 
  el.type === 'section_title' || el.type === 'chapter' || el.type === 'part'
);

for (const entry of tocEntries) {
  if (entry.type === 'part') {
    frontMatter.push(new Paragraph({
      spacing: { before: 240, after: 60 },
      children: [new TextRun({ text: entry.text, font: FONT, size: 22, bold: true, color: C.primary })]
    }));
  } else if (entry.type === 'chapter') {
    frontMatter.push(new Paragraph({
      spacing: { before: 60, after: 60 },
      children: [new TextRun({ text: entry.text, font: FONT, size: 20, color: C.body })]
    }));
  } else if (entry.type === 'section_title') {
    // Author's Note, Appendices, Also By
    const isAppendix = entry.text.startsWith('Appendix');
    frontMatter.push(new Paragraph({
      spacing: { before: 240, after: 60 },
      children: [new TextRun({ text: entry.text, font: FONT, size: isAppendix ? 20 : 22, bold: !isAppendix, color: isAppendix ? C.body : C.primary })]
    }));
  }
}

frontMatter.push(new Paragraph({ children: [new PageBreak()] }));

// ─── SECTION 2: BODY ──────────────────────────────
const body = [];

// Build numbering config for lists
const NUM_LIST_COUNT = 10; // enough for all separate numbered lists
const numberingConfig = [
  { reference: 'bullets', levels: [{ level: 0, format: LevelFormat.BULLET, text: '\u2022', alignment: AlignmentType.LEFT,
    style: { paragraph: { indent: { left: 720, hanging: 360 } } } }] },
];
for (let n = 0; n < NUM_LIST_COUNT; n++) {
  numberingConfig.push({ reference: `numbers_${n}`, levels: [{ level: 0, format: LevelFormat.DECIMAL, text: '%1.', alignment: AlignmentType.LEFT,
    style: { paragraph: { indent: { left: 720, hanging: 360 } } } }] });
}
let currentNumRef = 0;

// Build body from parsed elements
for (let i = 0; i < elements.length; i++) {
  const el = elements[i];
  
  switch (el.type) {
    case 'part': {
      // Map part names to visual keys
      const partVisMap = {
        'Part VI:': 'part_vi', 'Part V:': 'part_v', 'Part IV:': 'part_iv',
        'Part III:': 'part_iii', 'Part II:': 'part_ii', 'Part I:': 'part_i',
      };
      const partKey = Object.keys(partVisMap).find(k => el.text.startsWith(k));
      const partImg = partKey && diagrams[partVisMap[partKey]];
      
      const partChildren = [
        new Paragraph({
          spacing: { before: 4800 },
          alignment: AlignmentType.CENTER,
          pageBreakBefore: true,
          children: [new TextRun({ text: el.text, font: FONT, size: 32, bold: true, color: C.primary })]
        }),
      ];
      
      if (partImg) {
        partChildren.push(new Paragraph({
          alignment: AlignmentType.CENTER,
          spacing: { before: 400, after: 400 },
          children: [new ImageRun({ data: partImg, transformation: { width: 200, height: 100 }, type: 'png' })]
        }));
      }
      
      partChildren.push(new Paragraph({ children: [new PageBreak()] }));
      body.push(...partChildren);
      break;
    }
      
    case 'chapter': {
      // Find matching icon
      const chKey = Object.keys(iconMap).find(k => el.text.startsWith(k + ':') || el.text === k);
      const iconBuf = chKey ? icons[chKey] : null;
      
      body.push(
        new Paragraph({
          spacing: { before: 2400, after: 200 },
          heading: HeadingLevel.HEADING_1,
          pageBreakBefore: true,
          children: [new TextRun({ text: el.text, font: FONT, size: 32, bold: true, color: C.primary })]
        }),
        accentBar(),
      );
      
      // Insert icon after accent bar if available
      if (iconBuf) {
        body.push(new Paragraph({
          alignment: AlignmentType.CENTER,
          spacing: { before: 200, after: 400 },
          children: [new ImageRun({ data: iconBuf, transformation: { width: 260, height: 208 }, type: 'png' })]
        }));
      }
      break;
    }
      
    case 'section_title':
      body.push(
        new Paragraph({
          spacing: { before: 2400, after: 200 },
          heading: HeadingLevel.HEADING_1,
          pageBreakBefore: true,
          children: [new TextRun({ text: el.text, font: FONT, size: 32, bold: true, color: C.primary })]
        }),
        accentBar(),
      );
      break;
      
    case 'h2': {
      // Page break before key reference sections
      const needsPageBreak = el.text === 'The five categories' || el.text === 'The twenty-one containers'
        || el.text === 'The 21 Structural Containers' || el.text === 'The 8 Detection Questions';
      
      body.push(new Paragraph({
        spacing: { before: needsPageBreak ? 2400 : 360, after: 180 },
        heading: HeadingLevel.HEADING_2,
        pageBreakBefore: needsPageBreak,
        children: [new TextRun({ text: el.text, font: FONT, size: 26, bold: true, color: C.secondary })]
      }));
      if (needsPageBreak) body.push(accentBar());
      
      // Check for diagram trigger
      const diagKey = diagramTriggers[el.text];
      if (diagKey && diagrams[diagKey]) {
        const aspect = diagramAspects[diagKey] || 0.7;
        const dWidth = 390;
        const dHeight = Math.round(dWidth * aspect);
        body.push(new Paragraph({
          alignment: AlignmentType.CENTER,
          spacing: { before: 200, after: 300 },
          children: [new ImageRun({ data: diagrams[diagKey], transformation: { width: dWidth, height: dHeight }, type: 'png' })]
        }));
      }
      break;
    }
      
    case 'h3':
      body.push(new Paragraph({
        spacing: { before: 280, after: 140 },
        children: [new TextRun({ text: el.text, font: FONT, size: 24, bold: true, color: C.secondary })]
      }));
      break;
      
    case 'quote': {
      const qText = el.text;
      const isChassis = /\*\*CHASSIS #\d+/.test(qText);
      
      if (isChassis) {
        // Parse chassis sidebar into structured card
        const lines = qText.split('\n').filter(l => l.trim().length > 0);
        // First line: **CHASSIS #N: NAME**
        const titleLine = lines[0] || '';
        const titleMatch = titleLine.match(/\*\*(.+?)\*\*/);
        const chassisTitle = titleMatch ? titleMatch[1] : titleLine.replace(/\*\*/g, '');
        // Second line: Family: ...
        const familyLine = lines[1] || '';
        // Remaining lines: description
        const descLines = lines.slice(2);
        
        const accentBorder = { style: BorderStyle.SINGLE, size: 8, color: C.secondary };
        const thinBorder = { style: BorderStyle.SINGLE, size: 1, color: 'E0DBD3' };
        const noBorder = { style: BorderStyle.NONE, size: 0 };
        
        // Build as a single-column table (card) - ONE ROW to prevent page break splitting
        const allParas = [];
        
        // Header paragraph: chassis name in brown, bold, no background
        allParas.push(new Paragraph({
          spacing: { after: 40 },
          children: [new TextRun({ text: chassisTitle, font: FONT, size: 19, bold: true, color: C.primary })]
        }));
        
        // Family line: plain italic, no background
        if (familyLine.trim()) {
          allParas.push(new Paragraph({
            spacing: { before: 0, after: 80 },
            children: [new TextRun({ text: familyLine.replace(/\*/g, ''), font: FONT, size: 17, italics: true, color: C.secondary })]
          }));
        }
        
        // Body paragraphs
        for (const dl of descLines) {
          allParas.push(new Paragraph({
            spacing: { before: 40, after: 40 },
            children: makeRuns(dl, 19, C.body, false)
          }));
        }
        
        const cardRows = [new TableRow({
          cantSplit: true,
          children: [new TableCell({
            borders: { top: noBorder, left: accentBorder, right: noBorder, bottom: thinBorder },
            margins: { top: 80, bottom: 80, left: 200, right: 120 },
            width: { size: CONTENT_W, type: WidthType.DXA },
            children: allParas
          })]
        })];
        
        body.push(new Paragraph({ spacing: { before: 200, after: 0 }, children: [] }));
        body.push(new Table({
          width: { size: CONTENT_W, type: WidthType.DXA },
          columnWidths: [CONTENT_W],
          rows: cardRows
        }));
        body.push(new Paragraph({ spacing: { before: 0, after: 240 }, children: [] }));
        
      } else if (/WHAT THIS CHAPTER TAUGHT YOU/.test(qText)) {
        // Chapter summary box - compact, elegant, small font
        const qLines = qText.split('\n').filter(l => l.trim().length > 0);
        const thinBrd = { style: BorderStyle.SINGLE, size: 2, color: C.muted };
        
        const summaryParas = [];
        for (const ql of qLines) {
          const isTitle = /WHAT THIS CHAPTER/.test(ql);
          summaryParas.push(new Paragraph({
            spacing: { before: isTitle ? 0 : 20, after: 20 },
            children: isTitle 
              ? [new TextRun({ text: ql.replace(/\*\*/g, ''), font: FONT, size: 16, bold: true, color: C.primary, characterSpacing: 40 })]
              : makeRuns(ql, 17, C.muted, false)
          }));
        }
        
        body.push(new Paragraph({ spacing: { before: 200, after: 0 }, children: [] }));
        body.push(new Table({
          width: { size: CONTENT_W, type: WidthType.DXA },
          columnWidths: [CONTENT_W],
          rows: [new TableRow({
            cantSplit: true,
            children: [new TableCell({
              borders: { top: thinBrd, left: thinBrd, right: thinBrd, bottom: thinBrd },
              shading: { fill: 'FAFAF9', type: ShadingType.CLEAR },
              margins: { top: 80, bottom: 80, left: 160, right: 160 },
              width: { size: CONTENT_W, type: WidthType.DXA },
              children: summaryParas
            })]
          })]
        }));
        body.push(new Paragraph({ spacing: { before: 0, after: 200 }, children: [] }));
        
      } else {
        // Regular blockquote: render as a single block with left border
        // Join all lines into flowing paragraphs within one visual block
        const qLines = qText.split('\n').filter(l => l.trim().length > 0);
        for (let qi = 0; qi < qLines.length; qi++) {
          body.push(new Paragraph({
            spacing: { before: qi === 0 ? 120 : 40, after: qi === qLines.length - 1 ? 120 : 40 },
            indent: { left: 360, right: 360 },
            border: { left: { style: BorderStyle.SINGLE, size: 8, color: C.primary, space: 8 } },
            children: makeRuns(qLines[qi], 21, C.secondary, true)
          }));
        }
        body.push(new Paragraph({ spacing: { before: 0, after: 160 }, children: [] }));
      }
      break;
    }
    
    case 'bold_line': {
      // Only match the exact 5 category list headers in the 21-container reference
      const isCatHeader = /^(Time-based|Information-based|Power-based|Trust-based|Structural) \(who/.test(el.text);
      if (isCatHeader) {
        body.push(new Paragraph({
          spacing: { before: 360, after: 120 },
          shading: { fill: 'F5E6C8', type: ShadingType.CLEAR },
          border: { left: { style: BorderStyle.SINGLE, size: 12, color: C.accent, space: 6 } },
          children: [new TextRun({ text: el.text, bold: true, font: FONT, size: 21, color: C.primary })]
        }));
      } else {
        body.push(new Paragraph({
          spacing: { before: 240, after: 120 },
          children: [new TextRun({ text: el.text, bold: true, font: FONT, size: 22, color: C.body })]
        }));
      }
      break;
    }
    
    case 'category_header':
      body.push(new Paragraph({
        spacing: { before: 360, after: 120 },
        shading: { fill: 'F5E6C8', type: ShadingType.CLEAR },
        border: { left: { style: BorderStyle.SINGLE, size: 12, color: C.accent, space: 6 } },
        children: [new TextRun({ text: el.text, bold: true, font: FONT, size: 21, color: C.primary })]
      }));
      break;
      
    case 'numbered': {
      // Detect start of new numbered list
      // Look backward past category_header and bold_line to find real previous content type
      let realPrevType = '';
      for (let j = i - 1; j >= 0; j--) {
        if (elements[j].type !== 'category_header' && elements[j].type !== 'bold_line') {
          realPrevType = elements[j].type;
          break;
        }
      }
      if (realPrevType !== 'numbered') {
        currentNumRef = Math.min(currentNumRef + 1, NUM_LIST_COUNT - 1);
      }
      body.push(new Paragraph({
        numbering: { reference: `numbers_${currentNumRef}`, level: 0 },
        spacing: { before: 80, after: 80 },
        indent: { left: 360 },
        children: makeRuns(el.text)
      }));
      break;
    }
      
    case 'bullet':
      body.push(new Paragraph({
        numbering: { reference: 'bullets', level: 0 },
        spacing: { before: 60, after: 60 },
        children: makeRuns(el.text)
      }));
      break;
      
    case 'table': {
      const border = { style: BorderStyle.SINGLE, size: 1, color: C.muted };
      const borders = { top: border, bottom: border, left: border, right: border };
      const numCols = el.rows[0].length;
      
      // Calculate proportional column widths based on max content length per column
      const maxLens = Array(numCols).fill(0);
      for (const row of el.rows) {
        for (let c = 0; c < numCols && c < row.length; c++) {
          maxLens[c] = Math.max(maxLens[c], (row[c] || '').length);
        }
      }
      // Proportional widths with minimum
      const minW = numCols === 2 ? 1200 : (numCols >= 5 ? 500 : 800);
      const totalLen = maxLens.reduce((a, b) => a + Math.max(b, 3), 0);
      let colWidths = maxLens.map(l => Math.max(minW, Math.floor(CONTENT_W * Math.max(l, 3) / totalLen)));
      // If sum exceeds content width, scale down proportionally
      let sumW = colWidths.reduce((a, b) => a + b, 0);
      if (sumW > CONTENT_W) {
        const scale = CONTENT_W / sumW;
        colWidths = colWidths.map(w => Math.max(minW, Math.floor(w * scale)));
        sumW = colWidths.reduce((a, b) => a + b, 0);
      }
      // Adjust last column to absorb remainder (only if positive)
      const diff = CONTENT_W - sumW;
      if (diff > 0) colWidths[numCols - 1] += diff;
      else if (diff < 0) {
        // Shrink largest column
        const maxIdx = colWidths.indexOf(Math.max(...colWidths));
        colWidths[maxIdx] = Math.max(minW, colWidths[maxIdx] + diff);
      }
      
      const tableRows = el.rows.map((row, ri) => {
        return new TableRow({
          cantSplit: true,
          tableHeader: ri === 0,
          children: row.map((cell, ci) => new TableCell({
            borders,
            width: { size: colWidths[ci] || colWidths[0], type: WidthType.DXA },
            shading: ri === 0 ? { fill: C.fill, type: ShadingType.CLEAR } : undefined,
            margins: { top: 40, bottom: 40, left: 60, right: 60 },
            children: [new Paragraph({
              children: makeRuns(cell || '', numCols >= 5 ? 16 : 19, ri === 0 ? C.primary : C.body)
            })]
          }))
        });
      });
      
      body.push(new Table({
        width: { size: CONTENT_W, type: WidthType.DXA },
        columnWidths: colWidths,
        rows: tableRows
      }));
      body.push(new Paragraph({ spacing: { before: 0, after: 200 }, children: [] }));
      break;
    }
    
    case 'body':
      body.push(new Paragraph({
        spacing: { before: 0, after: 160 },
        children: makeRuns(el.text)
      }));
      break;
  }
}

// ─── ASSEMBLE DOCUMENT ────────────────────────────
const doc = new Document({
  styles: {
    default: {
      document: { run: { font: FONT, size: 22, color: C.body } }
    },
    paragraphStyles: [
      { id: 'Heading1', name: 'Heading 1', basedOn: 'Normal', next: 'Normal', quickFormat: true,
        run: { size: 32, bold: true, font: FONT, color: C.primary },
        paragraph: { spacing: { before: 2400, after: 200 }, outlineLevel: 0 } },
      { id: 'Heading2', name: 'Heading 2', basedOn: 'Normal', next: 'Normal', quickFormat: true,
        run: { size: 26, bold: true, font: FONT, color: C.secondary },
        paragraph: { spacing: { before: 360, after: 180 }, outlineLevel: 1 } },
    ]
  },
  numbering: { config: numberingConfig },
  sections: [
    // Section 1: Front matter (no headers/footers)
    {
      properties: {
        ...pageProps,
        titlePage: true,
        headers: { default: emptyHeader, first: emptyHeader },
        footers: { default: emptyFooter, first: emptyFooter },
      },
      children: frontMatter
    },
    // Section 2: Body (with headers/footers, starts on new page)
    {
      properties: {
        ...pageProps,
        type: SectionType.NEXT_PAGE,
        headers: { default: bookHeader },
        footers: { default: bookFooter },
      },
      children: body
    }
  ]
});

// ─── WRITE FILE ───────────────────────────────────
Packer.toBuffer(doc).then(buffer => {
  const buildDir = path.resolve(__dirname, '../build');
  if (!fs.existsSync(buildDir)) fs.mkdirSync(buildDir, { recursive: true });

  // Read version from package.json
  const pkg = JSON.parse(fs.readFileSync(path.resolve(__dirname, '../package.json'), 'utf8'));
  const version = pkg.version || '0.0.0';

  // Write latest (always overwritten)
  const latestPath = path.join(buildDir, 'before_you_say_yes.docx');
  fs.writeFileSync(latestPath, buffer);

  // Write versioned copy
  const versionedPath = path.join(buildDir, `before_you_say_yes_v${version}.docx`);
  fs.writeFileSync(versionedPath, buffer);

  console.log(`Written: ${latestPath} (${(buffer.length/1024/1024).toFixed(1)} MB)`);
  console.log(`Version: ${version} -> ${versionedPath}`);
});
