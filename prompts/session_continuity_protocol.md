# Session Continuity Protocol
## A System for Wealth That Lasts -- Series Standard

*Prevents voice drift, seam artifacts, and content regression across multi-session writing.*
*Companion script: `analyze_voice.py` (run on any manuscript to extract voice statistics)*
*Last updated: March 2026*

---

## When this protocol applies

**Use when:** creating a handoff package, ending a writing session that will continue later, starting a new session from a handoff, or when the user says "create a handoff package for me to start a new chat."

**Skip when:** single-session tasks, quick edits, brainstorming, anything that won't continue in another chat.

**The rule:** If a handoff package is being generated for a multi-session writing project, the continuity files described below are ALWAYS included alongside the user's normal handoff content.

---

## The Relay Race Model

Every session handoff transfers three things:

- **Position:** Where in the manuscript. Chapter, section, word count, what comes next.
- **Velocity:** The voice "temperature" at handoff. Not the style guide in general, but the style guide as expressed in the last 500 words. Mode, energy level, sentence rhythm.
- **Intent:** What was about to happen. Pending decisions, watch-for notes, active continuity threads.

If any of these three is missing, the next session will produce a visible seam.

---

## Two modes of operation

### Mode A: Handoff (end of session)

When the user asks to create a handoff package or wrap up for a new chat:

1. Generate the user's normal handoff content (specs, file inventory, decisions, build pipeline, known issues)
2. Read the manuscript/content produced this session
3. Run `python3 analyze_voice.py <manuscript_path>` to get voice statistics
4. Generate session state file from template below
5. Generate voice fingerprint from analysis output + manual reading of calibration passages
6. Generate cross-reference registry by scanning for chapter refs, recurring elements, promised callbacks
7. Bundle everything together

### Mode B: Bootstrap (start of session)

When continuing from a handoff in a new chat:

1. Read the session state file (position, velocity, intent)
2. Read the voice fingerprint (sentence patterns, modes, banned/signature patterns)
3. Read the cross-reference registry
4. Run the Seam Protocol:
   - Read the last 500 words from the session state's VELOCITY section
   - Write a 200-word continuation internally (calibration exercise, NOT shown to user)
   - Self-evaluate: does it match the fingerprint? If not, identify what shifted and recalibrate
5. Proceed to content-spec for the new task, adding CONTINUITY field

---

## Continuity files to generate

### 1. Session State (`[project]_session_state.md`)

The baton. Updated at END of every writing session. Read at START of every new session.

```markdown
# Session State: [Project/Volume Title]
## Last updated: [date, session number or "bootstrapped"]

---

### POSITION
- **Manuscript status:** [COMPLETE / IN PROGRESS at Ch X]
- **Last element written:** [Chapter X, Section Y, paragraph after "Z..."]
- **Word count so far:** [cumulative manuscript word count]
- **Next planned content:** [what the outline says comes next]
- **Outline deviation:** [any structural changes vs. original plan, or "none"]

### VELOCITY
- **Current voice mode:** [name the active mode at point of handoff]
- **Energy level:** [high-urgency / measured / reflective / building-toward-climax / cooling-down / reference-mode]
- **Sentence rhythm snapshot:** [describe concretely, e.g., "short declarative, 8-15 words, occasional 30-word compound"]
- **Last 3 paragraph openers:**
  1. "[first few words]..."
  2. "[first few words]..."
  3. "[first few words]..."
- **Last 500 words:**

[Paste the final ~500 words here. NON-NEGOTIABLE. This is what the next session calibrates from. If session ended on reference/appendix content, also include last 500 words of narrative content with a pointer to its location.]

### INTENT
- **What was about to happen:** [next 1-2 content moves]
- **Pending decisions:** [anything discussed but not yet in Requirements Ledger]
- **Watch-for notes:** [warnings for next session]
- **Continuity threads:**
  - **[Thread name]:** [introduced where, referenced where, must appear where next]
  - **Promised callbacks:** [list "we will return to this" promises + delivery status]

### SESSION LOG
| # | Date | Content | Words | Notes |
|---|------|---------|-------|-------|
| 1 | ...  | ...     | ...   | ...   |
```

### 2. Voice Fingerprint (`[project]_voice_fingerprint.md`)

Testable voice characteristics extracted from the actual manuscript (bottom-up), not from the style guide (top-down).

**How to generate:** Run `python3 analyze_voice.py <manuscript.md>`. The script outputs JSON with sentence stats, paragraph opener distribution, signature pattern counts, and academic drift markers. Then manually read 3-4 representative passages from different parts of the manuscript (early, middle, late; different section types if the voice has modes). The script gives the numbers. The manual reading gives the qualitative interpretation (voice modes, what the voice is NOT, calibration passage selection). Both are required. A fingerprint based only on statistics misses mode distinctions. A fingerprint based only on reading misses measurable drift.

```markdown
# Voice Fingerprint: [Project/Volume Title]
## Extracted from manuscript analysis, [date]

---

## Sentence patterns (measured from [N] sentences)
- **Short (<=12 words):** [X]%
- **Medium (13-25 words):** [X]%
- **Long (>25 words):** [X]%
- **Average sentence length:** [X] words
- **Fragments for emphasis:** [frequency and usage]

## Paragraph openers (measured from [N] paragraphs)
- **Declarative statement:** [X]%
- **Story entry:** [X]%
- **Question:** [X]%
- **Direct address (You/Your):** [X]%

## Voice modes (if project uses multiple)

### [Mode name] ([where it appears])
- [Distinguishing characteristics]
- [Signature moves]

## Banned patterns (absolute, zero tolerance)
- [Pattern]: current count [N], must stay [target]

## Signature patterns (must appear)
| Pattern | Current count | Frequency target | Notes |
|---------|---------------|-----------------|-------|
| ... | ... | ... | ... |

## What this voice is NOT
- **Not [X]:** [what it would sound like and why it's wrong]

## Calibration passages
1. **[Location]:** [why this passage is good for voice calibration]
2. **[Location]:** [why]
3. **[Location]:** [why]
```

### 3. Cross-Reference Registry (`[project]_cross_references.json`)

Tracks every internal/external reference and recurring element.

```json
{
  "volume": "string",
  "title": "string",
  "generated": "ISO date",
  "method": "bootstrapped | accumulated",

  "internal_references": [
    {
      "id": "XREF-[VOL]-NNN",
      "type": "forward_callback | backward_reference | recurring_element",
      "source": { "chapter": "string", "context": "string" },
      "target": { "chapter": "string", "concept": "string" },
      "claim": "what the reference says",
      "verified": true,
      "notes": "optional"
    }
  ],

  "external_references": [
    {
      "id": "XREF-[VOL]-EXT-NNN",
      "type": "series_reference | external_ip | citation",
      "source": { "chapter": "string", "context": "string" },
      "target": { "volume": "string" },
      "claim": "string",
      "verified": true,
      "notes": "include limits, e.g., 'max 2 refs per RL-V7-01'"
    }
  ],

  "recurring_elements": [
    {
      "element": "name of metaphor/motif",
      "locations": ["Ch 1", "Ch 5", "Ch 18"],
      "count": 32,
      "notes": "rules about this element"
    }
  ],

  "named_cases_registry": {
    "note": "Documentary anchors. Future content must not contradict.",
    "cases": [
      { "name": "string", "mentions": 15, "primary_chapter": "Ch 3", "also_in": ["Ch 1"] }
    ]
  }
}
```

---

## Seam Protocol

The most common quality failure in multi-session writing. Run at the START of every continuing session, after reading the session state and voice fingerprint.

### Steps

1. **Read the last 500 words** from the session state's VELOCITY section. Not skim. Read carefully, paying attention to sentence length, paragraph rhythm, energy level, and word choice.
2. **Write a 200-word continuation** as if the previous session had not ended. Do NOT show this to the user. This is a calibration exercise only.
3. **Self-evaluate against the voice fingerprint:** Does the continuation match the measured sentence length distribution? Does it use the right mode (Guide/Investigator/Teacher/etc.)? Does it avoid banned patterns? Does it include signature patterns at the right frequency? If any of these fail, identify what shifted (too formal? too casual? wrong mode? lost a thread?) and recalibrate.
4. **Write the actual first paragraph of new content.** This paragraph should feel like a seamless continuation, even if a chapter break falls here.

### What the seam protocol catches

- **Academic drift** (the most common failure): Claude defaults to a more formal register when cold-starting a new session. The 200-word exercise exposes this before it reaches the user.
- **Energy reset:** Previous session was building toward a climax; new session starts at baseline instead of continuing the build.
- **Lost threads:** Previous session was carrying a metaphor or running example; new session drops it.
- **Rhythm break:** Previous session had a distinctive sentence-length pattern; new session defaults to Claude's natural ~20-word average.
- **Mode mismatch:** Previous session ended in Investigator mode; new session opens in Guide mode (or vice versa) without a structural reason for the shift.

### When to skip

Skip the seam protocol only when: (a) this is session 1 of a new volume (nothing to continue from), or (b) the new session's task is structurally separate from the previous session (e.g., previous session wrote chapters, new session builds the docx pipeline). If the task involves writing prose that readers will experience as continuous with previous prose, run the seam protocol.

---

## Cross-Reference Registry Rules

The JSON template above defines the schema. These rules define how to maintain it:

1. **Every time content references another chapter or volume,** add an entry. Do not batch this to session end; add it as you write.
2. **At the end of each session,** verify any new entries against the actual source text (if available in project files). Set `verified: true` only after checking.
3. **At manuscript assembly,** run the full registry as a checklist: is every reference still accurate? Has any source been revised since the reference was written?
4. **Flag contradictions immediately.** If session 8 contradicts something session 3 stated about a case or concept, this is a P0 issue. Do not deliver without flagging.
5. **Track limits.** If a requirement limits references (e.g., "max 2 Kurosagi refs"), the registry must show the current count and the limit. Any new addition that would exceed the limit must be flagged before writing.

---

## Continuity Thread Tracker

Some content elements span multiple sessions and must be tracked explicitly. These live in the session state under INTENT > Continuity threads, but here is guidance on what to track and how:

### What to track

- **Recurring metaphors** (e.g., "the hair wash receipt" in V7, referenced across Opening, Ch 1, Ch 16, Ch 18)
- **Running examples** (e.g., the Mitsui merchant house across V1-V4)
- **Character arcs** (e.g., Kurosaki's progression in V4/V5, Huong/Minh dual narrative in V7 Ch 10)
- **Promised payoffs** (e.g., "We will return to this in Chapter 10" must actually return to it)
- **Terminology consistency** (e.g., if Ch 3 calls it "emotional leverage," Ch 10 must not call it "emotional manipulation" for the same concept)

### Format in session state

```markdown
- **[Thread name]:** Introduced [where]. Referenced [where]. Must appear in [where next]. [Rules: e.g., "Do not introduce before Ch 10" or "Max 2 references per RL-V7-01, currently at 2"]
- **Promised callback:** [Ch X] says "[quote or paraphrase]." Status: [DELIVERED in Ch Y / PENDING]
```

### The discipline

At session end, review all active threads. For each: is it still active? Was it referenced this session? Does the next session need to pick it up? Update the session state accordingly. A dropped thread is invisible until a reader notices it, which means it is invisible until it is too late to fix cheaply.

---

## Word Count Gate

For any expansion or revision task:

1. Content Spec MUST include: current word count (actual, not estimated), minimum output word count (>= current for expansion), preservation target percentage
2. Post-execution check: actual output count, diff summary (preserved vs. rewritten vs. new)
3. Bright-line rule: if task is "expand" and output is shorter than input, the task has failed. Do not deliver. If more than 40% of original sentences were rewritten (not expanded), flag it.

---

## Integration with Content Spec

When this protocol is active, the Content Spec template gains one field:

```
CONTINUITY: [Session number. Reference session state. Note seam risks,
thread pickups, or cross-references this task must handle.]
```

And ACCEPTANCE CHECK gains:

```
- [ ] Seam check: first paragraph reads as natural continuation of previous session
- [ ] Continuity threads: all active threads preserved or explicitly resolved
- [ ] Cross-references: new references added to registry and verified
- [ ] Session state: updated with current position, velocity, intent
```

---

## Handoff Package Checklist

When generating a handoff package, include ALL of the following:

### Standard handoff content
- [ ] Final specs (word count, pages, chapters, etc.)
- [ ] File inventory
- [ ] Project structure
- [ ] Requirements ledger status
- [ ] Design system summary
- [ ] Build pipeline commands
- [ ] Key decisions made
- [ ] Known issues / future work

### Continuity files (always include)
- [ ] Session state file
- [ ] Voice fingerprint (from analyze_voice.py + manual interpretation)
- [ ] Cross-reference registry
- [ ] README explaining how to use the files in the next session

### Quick check before packaging
- [ ] Voice fingerprint was generated from statistical analysis, not guessed
- [ ] Session state VELOCITY has last 500 words pasted (not summarized)
- [ ] Cross-references include all promised callbacks and delivery status
- [ ] Watch-for notes capture anything that could break in the next session

---

## Session Lifecycle Summary

```
SESSION START (from handoff)
  1. Read session state
  2. Read voice fingerprint
  3. Run Seam Protocol (200-word calibration, not shown to user)
  4. Draft Content Spec with CONTINUITY field
  5. Get user approval

SESSION EXECUTION
  6. Write content
  7. Mid-execution drift check at ~50% (voice fingerprint comparison)
  8. New requirement? Propose ledger entry
  9. New cross-reference? Add to registry

SESSION END (handoff)
  10. Self-check (spec + ledger QA)
  11. Word Count Gate (if expansion/revision)
  12. Generate full handoff package + continuity files
  13. Deliver with honest quality report
```

---

*0xABADDEED | A System for Wealth That Lasts*
*Protocol version: 1.2 | March 2026*
