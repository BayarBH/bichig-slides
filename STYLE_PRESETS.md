# Style Presets — Bichig Slides

Five complete aesthetic systems. Each entry contains:
- CSS variable block (paste into `:root {}` in the deck)
- Counter rule (which page indicator to use and where)
- Recommended transition (reference animation-patterns.md)
- `preview-html` block (render this verbatim for Phase 2 style selection)

---

## 1. Monograph

**Feel**: Academic journal, cultural archive, museum catalogue
**Best for**: Research, cultural documentation, historical topics

```css
:root {
  --bg: #FAFAF8; --surface: #FFFFFF;
  --ink: #1A1A1A; --ink-2: #6B6B6B; --ink-3: #9A9A9A;
  --accent: #2A4A8C; --rule: #E0DED8;
  --font-mn: 'Noto Serif Mongolian', 'Mongolian Baiti', serif;
  --font-body: 'EB Garamond', Georgia, serif;
  --font-ui: 'DM Mono', monospace;
  --mn-title: 3rem; --mn-body: 1.9rem; --mn-sm: 1.4rem;
  --pad: 4rem 5rem;
}
```

**Counter rule**: Bottom-right only. Use `.slide-num` with `font-family: var(--font-ui)`. No top-left counter.

**Recommended transition**: A (Fade) — `opacity 0.55s ease`

**preview-html**:
```html
<div style="width:220px;height:320px;background:#FAFAF8;padding:24px 28px;display:flex;flex-direction:column;justify-content:flex-end;position:relative;border:1px solid #E0DED8;font-family:Georgia,serif;box-sizing:border-box;overflow:hidden;">
  <div style="position:absolute;top:24px;left:28px;width:6px;height:6px;border-radius:50%;background:#2A4A8C;"></div>
  <div style="position:absolute;top:0;left:0;right:0;bottom:0;display:flex;flex-direction:row-reverse;align-items:flex-end;padding:24px 28px;gap:16px;">
    <div style="font-family:'Noto Serif Mongolian',serif;writing-mode:vertical-lr;text-orientation:mixed;font-size:28px;line-height:1.8;color:#1A1A1A;height:200px;">ᠰᠢᠨ᠎ᠡ ᠦᠶ᠎ᠡ</div>
    <div style="width:1px;background:#E0DED8;align-self:stretch;"></div>
    <div style="writing-mode:horizontal-tb;max-width:80px;">
      <p style="font-size:8px;font-family:'DM Mono',monospace;letter-spacing:0.12em;color:#2A4A8C;text-transform:uppercase;margin-bottom:8px;">Monograph</p>
      <p style="font-size:10px;font-style:italic;color:#6B6B6B;line-height:1.5;">Clean, authoritative, editorial</p>
    </div>
  </div>
  <p style="position:absolute;bottom:12px;right:16px;font-family:'DM Mono',monospace;font-size:8px;color:#9A9A9A;letter-spacing:0.08em;">01 / 07</p>
</div>
```

---

## 2. Signal

**Feel**: Product pitch, startup deck, investor presentation
**Best for**: Business, strategy, product launches

```css
:root {
  --bg: #0A0A0A; --surface: #141414;
  --ink: #F0EEE8; --ink-2: #8A8880; --ink-3: #5A5858;
  --accent: #D4FF00; --rule: #2A2A2A;
  --font-mn: 'Noto Serif Mongolian', 'Mongolian Baiti', serif;
  --font-body: 'Space Grotesk', 'Helvetica Neue', sans-serif;
  --font-ui: 'Space Grotesk', sans-serif;
  --mn-title: 3.2rem; --mn-body: 2rem; --mn-sm: 1.5rem;
  --pad: 3rem 4rem;
}
```

**Counter rule**: Bottom-right only. Use `.slide-num`. Progress bar in `--accent` at bottom edge. No top-left counter.

**Recommended transition**: B (Slide-in from right)

**preview-html**:
```html
<div style="width:220px;height:320px;background:#0A0A0A;padding:24px 28px;display:flex;flex-direction:column;justify-content:flex-end;position:relative;box-sizing:border-box;overflow:hidden;">
  <div style="position:absolute;inset:0;display:flex;flex-direction:row-reverse;align-items:flex-end;padding:24px 28px;gap:16px;">
    <div style="font-family:'Noto Serif Mongolian',serif;writing-mode:vertical-lr;text-orientation:mixed;font-size:30px;line-height:1.8;color:#F0EEE8;height:210px;">ᠰᠢᠨ᠎ᠡ ᠦᠶ᠎ᠡ</div>
    <div style="writing-mode:horizontal-tb;max-width:80px;padding-bottom:4px;">
      <p style="font-size:8px;font-family:sans-serif;letter-spacing:0.14em;color:#D4FF00;text-transform:uppercase;margin-bottom:8px;">Signal</p>
      <p style="font-size:10px;color:#8A8880;line-height:1.5;font-family:sans-serif;">High-impact, dark, confident</p>
    </div>
  </div>
  <div style="position:absolute;bottom:0;left:0;right:0;height:2px;background:#D4FF00;"></div>
  <p style="position:absolute;bottom:10px;right:16px;font-family:sans-serif;font-size:8px;color:#5A5858;letter-spacing:0.08em;">01 / 07</p>
</div>
```

---

## 3. Field Notes

**Feel**: Personal journal, travel diary, sketchbook
**Best for**: Personal projects, cultural exploration, informal talks

```css
:root {
  --bg: #F4EFE4; --surface: #EDE7D9;
  --ink: #2C2418; --ink-2: #7A6E5E; --ink-3: #A89880;
  --accent: #8B3A2A; --rule: #C8C0B0;
  --font-mn: 'Noto Serif Mongolian', 'Mongolian Baiti', serif;
  --font-body: 'Lora', Georgia, serif;
  --font-ui: 'Lora', serif;
  --mn-title: 2.8rem; --mn-body: 1.85rem; --mn-sm: 1.35rem;
  --pad: 3.5rem 4rem;
}
```

**Counter rule**: Bottom-center. Styled in `--accent` inside a small decorative frame (border: 1px solid var(--rule), padding: 2px 10px). No top-left counter.

**Recommended transition**: A (Fade)

**preview-html**:
```html
<div style="width:220px;height:320px;background:#F4EFE4;padding:20px 24px;display:flex;flex-direction:column;position:relative;box-sizing:border-box;overflow:hidden;border:1px solid #C8C0B0;">
  <div style="position:absolute;inset:14px;border:1px solid #C8C0B0;pointer-events:none;"></div>
  <div style="flex:1;display:flex;flex-direction:row-reverse;align-items:flex-end;gap:14px;padding:8px;">
    <div style="font-family:'Noto Serif Mongolian',serif;writing-mode:vertical-lr;text-orientation:mixed;font-size:26px;line-height:1.8;color:#2C2418;height:190px;">ᠰᠢᠨ᠎ᠡ ᠦᠶ᠎ᠡ</div>
    <div style="width:1px;background:#C8C0B0;align-self:stretch;opacity:0.6;"></div>
    <div style="writing-mode:horizontal-tb;max-width:72px;">
      <p style="font-size:8px;font-family:serif;letter-spacing:0.1em;color:#8B3A2A;text-transform:uppercase;margin-bottom:6px;">Field Notes</p>
      <p style="font-size:10px;font-style:italic;color:#7A6E5E;line-height:1.5;font-family:serif;">Warm, personal, sketchbook feel</p>
    </div>
  </div>
  <div style="text-align:center;margin-top:8px;">
    <span style="font-family:serif;font-size:8px;color:#8B3A2A;border:1px solid #C8C0B0;padding:1px 8px;letter-spacing:0.06em;">01 / 07</span>
  </div>
</div>
```

---

## 4. Blueprint

**Feel**: Technical documentation, data-heavy presentations
**Best for**: Business pitches, research, engineering

```css
:root {
  --bg: #0D1B2A; --surface: #122233;
  --ink: #C8D8E8; --ink-2: #7A9AB8; --ink-3: #4A6A88;
  --accent: #2196F3; --rule: #1E3448;
  --font-mn: 'Noto Serif Mongolian', 'Mongolian Baiti', serif;
  --font-body: 'IBM Plex Sans', sans-serif;
  --font-ui: 'IBM Plex Mono', monospace;
  --mn-title: 3.1rem; --mn-body: 1.9rem; --mn-sm: 1.4rem;
  --pad: 3.5rem 4.5rem;
}
```

**Counter rule**: Top-left only. Use a `.counter` element styled `font-family: var(--font-ui); font-size: 0.65rem; color: var(--accent); letter-spacing: 0.12em; opacity: 0.7; position: absolute; top: 2.2rem; left: 4.5rem;`. Do NOT also add a bottom-right `.slide-num`.

**Recommended transition**: B (Slide-in) or D (Cut)

**Grid overlay** (add to `.slide::before`):
```css
.slide::before {
  content: '';
  position: absolute; inset: 0;
  background-image:
    repeating-linear-gradient(0deg, transparent, transparent 39px, rgba(33,150,243,0.04) 40px),
    repeating-linear-gradient(90deg, transparent, transparent 39px, rgba(33,150,243,0.04) 40px);
  pointer-events: none;
}
```

**preview-html**:
```html
<div style="width:220px;height:320px;background:#0D1B2A;padding:20px 24px;display:flex;flex-direction:column;position:relative;box-sizing:border-box;overflow:hidden;">
  <div style="position:absolute;inset:0;background-image:repeating-linear-gradient(0deg,transparent,transparent 19px,rgba(33,150,243,0.05) 20px),repeating-linear-gradient(90deg,transparent,transparent 19px,rgba(33,150,243,0.05) 20px);pointer-events:none;"></div>
  <p style="font-family:monospace;font-size:8px;color:#2196F3;letter-spacing:0.12em;opacity:0.8;position:relative;">[01 / 07]</p>
  <div style="flex:1;display:flex;flex-direction:row-reverse;align-items:flex-end;gap:14px;padding-top:8px;position:relative;">
    <div style="font-family:'Noto Serif Mongolian',serif;writing-mode:vertical-lr;text-orientation:mixed;font-size:28px;line-height:1.8;color:#C8D8E8;height:200px;">ᠰᠢᠨ᠎ᠡ ᠦᠶ᠎ᠡ</div>
    <div style="width:1px;background:#2196F3;align-self:stretch;opacity:0.4;"></div>
    <div style="writing-mode:horizontal-tb;max-width:76px;">
      <p style="font-size:8px;font-family:monospace;letter-spacing:0.12em;color:#2196F3;text-transform:uppercase;margin-bottom:6px;">Blueprint</p>
      <p style="font-size:10px;color:#7A9AB8;line-height:1.5;font-family:sans-serif;font-weight:300;">Navy, technical, data-forward</p>
    </div>
  </div>
</div>
```

---

## 5. Steppe

**Feel**: Cultural heritage, traditional design, historical
**Best for**: Cultural presentations, history, ethnography

```css
:root {
  --bg: #F2E6D0; --surface: #E8D8B8;
  --ink: #2A1A08; --ink-2: #8A6848; --ink-3: #B89868;
  --accent: #B84A1A; --rule: #C8A878;
  --font-mn: 'Noto Serif Mongolian', 'Mongolian Baiti', serif;
  --font-body: 'Crimson Pro', Georgia, serif;
  --font-ui: 'Crimson Pro', serif;
  --mn-title: 3rem; --mn-body: 1.9rem; --mn-sm: 1.4rem;
  --pad: 4rem 5rem;
}
```

**Counter rule**: Bottom-center only. Style: `font-family: var(--font-ui); font-size: 0.72rem; color: var(--accent); border: 1px solid var(--rule); padding: 2px 12px; letter-spacing: 0.06em;` centered at bottom. No top-left counter.

**Recommended transition**: C (Vertical drift)

**Decorative border** (add to each `.slide`):
```css
.slide::after {
  content: '';
  position: absolute; inset: 1.2rem;
  border: 1px solid var(--rule);
  pointer-events: none;
  opacity: 0.5;
}
```

**preview-html**:
```html
<div style="width:220px;height:320px;background:#F2E6D0;padding:20px 24px;display:flex;flex-direction:column;position:relative;box-sizing:border-box;overflow:hidden;">
  <div style="position:absolute;inset:12px;border:1px solid #C8A878;pointer-events:none;opacity:0.5;"></div>
  <div style="flex:1;display:flex;flex-direction:row-reverse;align-items:flex-end;gap:14px;padding:10px;position:relative;">
    <div style="font-family:'Noto Serif Mongolian',serif;writing-mode:vertical-lr;text-orientation:mixed;font-size:28px;line-height:1.8;color:#2A1A08;height:196px;">ᠰᠢᠨ᠎ᠡ ᠦᠶ᠎ᠡ</div>
    <div style="width:1px;background:#C8A878;align-self:stretch;"></div>
    <div style="writing-mode:horizontal-tb;max-width:72px;">
      <p style="font-size:8px;font-family:serif;letter-spacing:0.1em;color:#B84A1A;text-transform:uppercase;margin-bottom:6px;">Steppe</p>
      <p style="font-size:10px;font-style:italic;color:#8A6848;line-height:1.5;font-family:serif;">Warm, cultural, terracotta</p>
    </div>
  </div>
  <div style="text-align:center;padding-bottom:4px;position:relative;">
    <span style="font-family:serif;font-size:8px;color:#B84A1A;border:1px solid #C8A878;padding:1px 10px;">01 / 07</span>
  </div>
</div>
```
