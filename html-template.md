# html-template.md — Bichig Slides

Loaded in Phase 3. Contains the HTML shell, slide type patterns, and data visualisation patterns.

---

## HTML shell

```html
<!DOCTYPE html>
<html lang="mn">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title><!-- deck title --></title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<style>
@import url('https://fonts.googleapis.com/css2?family=Noto+Serif+Mongolian&family=<!-- companion font -->&display=swap');

/* === paste viewport-base.css here === */

/* === preset variables === */
:root {
  --bg:        /* background */;
  --ink:       /* primary text */;
  --ink-2:     /* secondary text */;
  --ink-3:     /* muted / ui labels */;
  --accent:    /* accent color */;
  --rule:      /* divider color */;
  --font-mn:   'Noto Serif Mongolian', 'Mongolian Baiti', 'Noto Sans Mongolian', serif;
  --font-body: /* companion typeface */;
  --font-ui:   /* slide number / label typeface */;
  --mn-title:  /* e.g. 3.2rem */;
  --mn-body:   /* e.g. 1.9rem */;
  --mn-sm:     /* e.g. 1.4rem */;
  --pad:       /* slide padding, e.g. 3.5rem 4.5rem */;
  --transition: /* see animation-patterns.md */;
}

html, body { background: var(--bg); color: var(--ink); font-family: var(--font-body); }
.slide { padding: var(--pad); transition: var(--transition); }
#progress { background: var(--accent); }
.rule-v, .rule-h { background: var(--rule); }
.slide-num { font-family: var(--font-ui); color: var(--ink-3); }
.nav button { font-family: var(--font-ui); }
.companion { font-size: 0.95rem; color: var(--ink-2); font-family: var(--font-body); }
.companion .label {
  font-family: var(--font-ui);
  font-size: 0.68rem;
  letter-spacing: 0.12em;
  text-transform: uppercase;
  color: var(--ink-3);
  display: block;
  margin-bottom: 0.5rem;
}
</style>
</head>
<body>

<div id="progress" style="width: /* 100/total */%;"></div>

<div class="deck">
  <!-- slides go here -->
</div>

<div class="nav">
  <button onclick="go(cur-1)">&#8592;</button>
  <button onclick="go(cur+1)">&#8594;</button>
</div>

<script>
const slides = document.querySelectorAll('.slide');
const prog   = document.getElementById('progress');
let cur = 0;
function go(n) {
  slides[cur].classList.remove('active');
  cur = ((n % slides.length) + slides.length) % slides.length;
  slides[cur].classList.add('active');
  prog.style.width = ((cur + 1) / slides.length * 100) + '%';
}
document.addEventListener('keydown', e => {
  if (e.key === 'ArrowRight' || e.key === 'ArrowDown' || e.key === ' ') { e.preventDefault(); go(cur+1); }
  if (e.key === 'ArrowLeft'  || e.key === 'ArrowUp')                    { e.preventDefault(); go(cur-1); }
});
let _tx = 0;
document.addEventListener('touchstart', e => _tx = e.touches[0].clientX, { passive: true });
document.addEventListener('touchend',   e => { const d = e.changedTouches[0].clientX - _tx; if (Math.abs(d) > 44) go(cur + (d < 0 ? 1 : -1)); }, { passive: true });
slides[0].classList.add('active');
</script>
</body>
</html>
```

---

## Slide type patterns

### 1. Title slide

```html
<div class="slide" id="s1">
  <div style="display:flex; flex-direction:row-reverse; align-items:flex-end; gap:2.5rem; flex:1;">
    <div class="mn" style="font-size: var(--mn-title); height: 68vh;">
      <!-- Mongolian title text -->
    </div>
    <div style="writing-mode:horizontal-tb; padding-bottom:0.5rem;">
      <p style="font-family:var(--font-ui); font-size:0.7rem; letter-spacing:0.14em; text-transform:uppercase; color:var(--accent); margin-bottom:1rem;">
        <!-- Eyebrow / kicker -->
      </p>
      <p style="font-size:1.15rem; font-style:italic; color:var(--ink-2); max-width:22ch; line-height:1.5;">
        <!-- Subtitle or description -->
      </p>
      <p style="font-family:var(--font-ui); font-size:0.68rem; color:var(--ink-3); margin-top:2rem;">
        <!-- Year / author -->
      </p>
    </div>
  </div>
  <div class="slide-num">01 / <!-- total --></div>
</div>
```

### 2. Section header slide

For separating major sections. Centred layout, no companion column.

```html
<div class="slide" id="s-n" style="align-items:center; justify-content:center; text-align:center; flex-direction:column;">
  <p style="font-family:var(--font-ui); font-size:0.68rem; letter-spacing:0.16em; text-transform:uppercase; color:var(--ink-3); margin-bottom:1.5rem;">
    <!-- Section I / Chapter label -->
  </p>
  <div class="mn" style="font-size:2.6rem; height:44vh; margin:0 auto;">
    <!-- Mongolian section title -->
  </div>
  <p style="font-style:italic; font-size:1rem; color:var(--ink-2); margin-top:1.5rem;">
    <!-- Translation or subtitle -->
  </p>
  <div class="slide-num"><!-- n --> / <!-- total --></div>
</div>
```

### 3. Body content slide — single Mongolian column + companion

```html
<div class="slide" id="s-n" style="justify-content:center;">
  <div class="slide-body" style="padding: var(--pad);">
    <div class="mn" style="font-size: var(--mn-body); height:62vh;">
      <!-- Mongolian body text. Use ᠃ for full stops, not periods. -->
    </div>
    <div class="rule-v"></div>
    <div class="companion">
      <span class="label"><!-- Section label --></span>
      <p><!-- Supporting text or translation --></p>
    </div>
  </div>
  <div class="slide-num"><!-- n --> / <!-- total --></div>
</div>
```

### 4. Body content slide — two Mongolian columns

For longer text that needs two parallel columns.

```html
<div class="slide" id="s-n" style="justify-content:center;">
  <div class="slide-body" style="padding: var(--pad);">
    <div class="mn" style="font-size: var(--mn-body); height:62vh;">
      <!-- Second column (rendered first visually, on the right) -->
    </div>
    <div class="rule-v"></div>
    <div class="mn" style="font-size: var(--mn-body); height:62vh;">
      <!-- First column (rendered second visually, on the left) -->
    </div>
  </div>
  <div class="slide-num"><!-- n --> / <!-- total --></div>
</div>
```

Note: with `flex-direction: row-reverse`, the first element in HTML appears rightmost — which is the first column to read. Two Mongolian columns: put column 1 content first in HTML, column 2 second.

### 5. Data slide — CSS-only bar chart

No chart libraries. Bars coexist with the vertical Mongolian label column.

```html
<div class="slide" id="s-n" style="justify-content:center; padding: var(--pad);">
  <div style="display:flex; flex-direction:row-reverse; align-items:center; gap:4rem; flex:1;">

    <div style="display:flex; flex-direction:column; gap:1.4rem; flex:1;">
      <!-- One .data-row per data point -->
      <div style="display:grid; grid-template-columns: 10rem 1fr 3.5rem; align-items:center; gap:1rem;">
        <div class="mn" style="font-size: var(--mn-sm); height:2.6rem; justify-self:end;">
          <!-- Mongolian label -->
        </div>
        <div style="height:3px; background:var(--rule); border-radius:2px; overflow:hidden;">
          <div style="height:100%; width:/* % */; background:var(--accent); border-radius:2px;
               transform:scaleX(0); transform-origin:left;
               animation: bar 0.9s cubic-bezier(0.22,1,0.36,1) forwards;">
          </div>
        </div>
        <span style="font-family:var(--font-ui); font-size:0.72rem; color:var(--ink-2); text-align:right;">
          <!-- value -->
        </span>
      </div>
      <!-- repeat for each row -->
    </div>

    <div class="companion" style="max-width:18ch;">
      <span class="label"><!-- chart label --></span>
      <p><!-- explanation --></p>
    </div>

  </div>
  <div class="slide-num"><!-- n --> / <!-- total --></div>
</div>

<style>
@keyframes bar { to { transform: scaleX(1); } }
/* Trigger only when slide is active */
.slide:not(.active) .bar-fill { animation-play-state: paused; }
</style>
```

### 6. Closing slide

```html
<div class="slide" id="s-last" style="align-items:center; justify-content:center; flex-direction:column;">
  <div style="font-family:var(--font-mn); font-size:3.5rem; writing-mode:horizontal-tb;
       letter-spacing:0.2em; opacity:0.15; margin-bottom:2rem; user-select:none;">
    ᠃ ᠄ ᠃
  </div>
  <div class="mn" style="font-size: var(--mn-title); height:16vh; margin:0 auto;">
    <!-- Closing word: ᠪᠠᠶᠠᠷᠯᠠᠯ᠎ᠠ or similar -->
  </div>
  <p style="font-style:italic; font-size:0.95rem; color:var(--ink-2); margin-top:1.5rem;">
    <!-- Translation -->
  </p>
  <div class="slide-num"><!-- n --> / <!-- total --></div>
</div>
```

---

## Mongolian punctuation reference

| Mark | Unicode | Use |
|------|---------|-----|
| ᠃ | U+1803 | Full stop (sentence end) |
| ᠄ | U+1804 | Colon |
| ᠁ | U+1801 | Ellipsis |
| ᠂ | U+1802 | Comma |
| ᠇ | U+1807 | Sibe syllable boundary (use sparingly) |

Always use these instead of their Latin equivalents when inside `.mn` elements.
