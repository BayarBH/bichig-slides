# Bichig Slides

Create clean, editorial HTML slide decks that render traditional Mongolian script (ᠪᠢᠴᠢᠭ) correctly — single-file output, no build tools, no dependencies.

## Trigger phrases

- "Create a slide deck in traditional Mongolian / Bichig"
- "Make a presentation in ᠪᠢᠴᠢᠭ script"
- "Slides for [topic] in traditional Mongolian"
- "Convert my PPT to a Bichig presentation"

---

## Rendering rules — memorise these, load nothing

Two rules that must never be broken:

```css
.mn {
  font-family: 'Noto Serif Mongolian', 'Mongolian Baiti', 'Noto Sans Mongolian', serif;
  writing-mode: vertical-lr;   /* top-to-bottom within each column */
  text-orientation: mixed;
  letter-spacing: 0.05em;
  line-height: 1.85;
  /* NEVER add direction:rtl or unicode-bidi:bidi-override —
     both reverse character order within the column, rendering text backwards.
     Column order (right to left) is handled by flex-direction:row-reverse
     on the slide container, not here. */
}
```

```css
.slide-body {
  display: flex;
  flex-direction: row-reverse; /* rightmost column = first to read */
  align-items: flex-start;
  gap: 2.5rem;
}
```

Font loading — always the first line inside `<style>`:
```css
@import url('https://fonts.googleapis.com/css2?family=Noto+Serif+Mongolian&display=swap');
```

---

## Phase 1 — Gather content

Ask once, collect all of:

1. **Topic + slide count** — what is this about, roughly how many slides?
2. **Language mix** — Mongolian only, or bilingual (+ English / Cyrillic / Japanese)?
3. **Content** — title, body text per slide, any data to visualise?
4. **Context** — academic, business pitch, cultural/historical, personal?

If the user provides Cyrillic Mongolian, offer to render it in traditional script. Provide actual Unicode traditional Mongolian text (U+1800-U+18AF block) — never use Latin placeholders.

---

## Phase 2 — Style selection

> Load STYLE_PRESETS.md now.

Each preset in STYLE_PRESETS.md contains a `preview-html` block — a full title slide at real font sizes and layout. Render three of these side by side. Choose which three based on context (business pitch: Signal, Blueprint, Monograph; cultural: Steppe, Field Notes, Monograph). Use the preview-html exactly as written — do not abbreviate or simplify, the user needs to see actual rendering.

Ask: "Which direction feels right? You can also mix — e.g. Monograph layout with Steppe colors."

Available presets: Monograph, Signal, Field Notes, Blueprint, Steppe.

---

## Phase 3 — Generate

> First: output a slide outline and wait for confirmation.
> Then load html-template.md and animation-patterns.md.
> Copy viewport-base.css verbatim into the style block.

**Step 3a — Outline (mandatory before writing any HTML):**

Show a table:

| # | Type | Mongolian content (brief) | English companion |
|---|------|--------------------------|-------------------|
| 01 | Title | ... | ... |

Ask: "Does this structure work? Any changes?" Only proceed to 3b after the user confirms.

**Step 3b — Generate HTML:**
- Apply the chosen preset's CSS variables exactly as in STYLE_PRESETS.md
- Each preset specifies which counter element to show and where — never show both a top-left counter and a bottom-right slide-num simultaneously; follow the preset's anatomy
- Apply the preset's recommended transition from animation-patterns.md
- Slide density: 80 characters or fewer per Mongolian column; split across slides rather than shrinking below 1.6rem
- Mongolian punctuation only: ᠃ full stop, ᠄ colon, ᠁ ellipsis

---

## Phase 4 — PPT conversion (optional)

> Load scripts/extract-pptx.py if the user provides a .pptx file.

Run the script to extract text, images, and notes. Show the extracted content for user confirmation before generating slides.

---

## Phase 5 — Output

Single .html file named [topic-slug]-bichig-slides.html.

Pre-delivery checklist:
- writing-mode: vertical-lr on all .mn elements — no direction:rtl
- Noto Serif Mongolian @import present
- flex-direction: row-reverse on slide body containers
- Keyboard nav: left/right arrows + Space
- Touch swipe works
- Progress indicator present
- No external JS/CSS files (fonts via @import only)
- Contrast 4.5:1 or better for all text
