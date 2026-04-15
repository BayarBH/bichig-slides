# Bichig Slides

A Claude Code skill for creating beautiful HTML presentations in traditional Mongolian script (ᠪᠢᠴᠢᠭ) — single-file output, no build tools, no dependencies.


---

## The problem it solves

Traditional Mongolian script renders incorrectly in almost every existing presentation tool. The text appears backwards, the vertical column flow breaks, or the font simply doesn't load. This skill handles all of that automatically — correct `writing-mode`, the right font stack, right-to-left column ordering — so you can focus on content.

## What this does

**Bichig Slides** generates clean, editorial HTML slide decks that render ᠪᠢᠴᠢᠭ correctly. You describe your presentation in natural language; the skill handles layout, typography, and script rendering.

- **Zero dependencies** — single HTML file, inline CSS and JS
- **Correct script rendering** — `writing-mode: vertical-lr`, proper font fallback chain, no reversed text
- **Bilingual layouts** — traditional Mongolian + English / Cyrillic / Japanese companion columns
- **5 style presets** — from dark pitch decks to warm cultural palettes
- **Anti-AI-slop** — editorial-grade typography, not generic templates

## Installation

```bash
mkdir -p ~/.claude/skills/bichig-slides/scripts

cp SKILL.md STYLE_PRESETS.md html-template.md \
   animation-patterns.md viewport-base.css \
   ~/.claude/skills/bichig-slides/

cp scripts/extract-pptx.py ~/.claude/skills/bichig-slides/scripts/
```

Or clone directly:

```bash
git clone https://github.com/YOUR_USERNAME/bichig-slides.git \
  ~/.claude/skills/bichig-slides
```

Requires [Claude Code](https://claude.ai/code).

## Usage

```
/bichig-slides

> "Make a pitch deck for my AI startup in traditional Mongolian and English"
```

The skill will:

1. Ask about your content, language mix, and context
2. Show you three style previews to choose from
3. Confirm the slide outline before generating
4. Deliver a single `.html` file — open in any browser, present immediately

### PPT conversion

```
/bichig-slides

> "Convert my presentation.pptx to traditional Mongolian"
```

Requires Python with `python-pptx`:

```bash
pip install python-pptx pillow
```

## Style presets

| Preset | Feel | Best for |
|--------|------|----------|
| **Signal** | Dark, high-contrast, confident | Business pitches, product launches |
| **Blueprint** | Navy + electric blue, data-forward | Research, technical presentations |
| **Monograph** | White ground, editorial serif | Academic, cultural documentation |
| **Field Notes** | Warm paper, sketchbook | Personal projects, informal talks |
| **Steppe** | Terracotta and sand | Cultural heritage, history |

## The rendering rule

Every `.mn` element uses:

```css
.mn {
  font-family: 'Noto Serif Mongolian', 'Mongolian Baiti', 'Noto Sans Mongolian', serif;
  writing-mode: vertical-lr;
  text-orientation: mixed;
}
```

`direction: rtl` and `unicode-bidi: bidi-override` are intentionally omitted — both reverse character order within the column, causing text to render backwards. Column order (right → left) is handled by `flex-direction: row-reverse` on the container.

## File structure

```
bichig-slides/
├── SKILL.md              ← Claude Code entry point (~120 lines)
├── STYLE_PRESETS.md      ← 5 presets with CSS variables + preview HTML
├── html-template.md      ← Slide type patterns (loaded at generation)
├── animation-patterns.md ← Transitions and motion (loaded at generation)
├── viewport-base.css     ← Responsive base CSS (inlined verbatim)
└── scripts/
    └── extract-pptx.py   ← PPT content extractor
```

The main `SKILL.md` is a concise map. Supporting files load on-demand only when needed — following the progressive disclosure pattern from [frontend-slides](https://github.com/zarazhangrui/frontend-slides).

## Requirements

- [Claude Code](https://claude.ai/code)
- For PPT conversion: Python 3.8+ with `python-pptx` and `pillow`

## Credits

Created by [@Bayar Hwasaii](https://github.com/BayarBH).


## License

MIT
