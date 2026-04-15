# animation-patterns.md — Bichig Slides

Loaded in Phase 3. Pick one transition style per deck — do not mix.
Apply the chosen pattern's CSS variables and `.slide` override into the preset block.

---

## Transition styles

### A. Fade (default — works with every preset)

Clean opacity dissolve. Suits Monograph and Field Notes.

```css
:root { --transition: opacity 0.55s ease; }
.slide { transition: var(--transition); }
/* No extra classes needed — opacity 0/1 handled by .active in viewport-base.css */
```

### B. Slide-in from right (Signal, Blueprint)

Entering slide comes from the right. Feels directional and confident.

```css
:root { --transition: opacity 0.4s ease, transform 0.4s cubic-bezier(0.22, 1, 0.36, 1); }
.slide { transition: var(--transition); transform: translateX(3vw); }
.slide.active { transform: translateX(0); }
.slide.was-active { transform: translateX(-3vw); opacity: 0; }
```

Add `was-active` class management to the `go()` function:
```js
function go(n) {
  slides[cur].classList.remove('active');
  slides[cur].classList.add('was-active');
  setTimeout(() => slides[cur].classList.remove('was-active'), 450);
  cur = ((n % slides.length) + slides.length) % slides.length;
  slides[cur].classList.add('active');
  prog.style.width = ((cur + 1) / slides.length * 100) + '%';
}
```

### C. Vertical drift (Steppe, Monograph)

Subtle upward drift on entry. Feels like turning a page.

```css
:root { --transition: opacity 0.6s ease, transform 0.6s cubic-bezier(0.16, 1, 0.3, 1); }
.slide { transition: var(--transition); transform: translateY(1.5vh); }
.slide.active { transform: translateY(0); }
```

### D. Instant cut (Blueprint — data-heavy decks)

No animation. Maximum legibility, no distraction.

```css
:root { --transition: none; }
.slide { transition: none; }
```

---

## Bar chart animation

For data slides (pattern 5 in html-template.md). Bars animate in when the slide becomes active.

```css
@keyframes bar-grow { to { transform: scaleX(1); } }

.slide .bar-fill {
  animation: bar-grow 0.9s cubic-bezier(0.22, 1, 0.36, 1) forwards;
  animation-play-state: paused;
}
.slide.active .bar-fill {
  animation-play-state: running;
}
```

Stagger multiple bars with `animation-delay`:
```css
.bar-fill:nth-child(1) { animation-delay: 0s; }
.bar-fill:nth-child(2) { animation-delay: 0.08s; }
.bar-fill:nth-child(3) { animation-delay: 0.16s; }
.bar-fill:nth-child(4) { animation-delay: 0.24s; }
.bar-fill:nth-child(5) { animation-delay: 0.32s; }
```

---

## Entrance stagger (title slide only)

Fade + rise for title elements. Apply inline `animation` on the individual elements.

```css
@keyframes rise {
  from { opacity: 0; transform: translateY(8px); }
  to   { opacity: 1; transform: translateY(0); }
}
```

```html
<!-- Mongolian title column -->
<div class="mn" style="... animation: rise 0.7s ease 0.1s both;">...</div>
<!-- Companion text -->
<div style="... animation: rise 0.7s ease 0.3s both;">...</div>
```

Only use on slide 1. No entrance animations on content slides — they slow down navigation.

---

## Reduced motion

Always wrap animations in this media query:

```css
@media (prefers-reduced-motion: reduce) {
  .slide, .bar-fill, .mn, [style*="animation"] {
    animation: none !important;
    transition: opacity 0.2s ease !important;
    transform: none !important;
  }
}
```

Place this block at the very end of the `<style>` tag, after all other rules.

---

## Which pattern per preset

| Preset | Recommended transition | Bar animation |
|--------|----------------------|---------------|
| Monograph | A (Fade) or C (Drift) | Yes, staggered |
| Signal | B (Slide-in) | Yes, staggered |
| Field Notes | A (Fade) | Optional |
| Blueprint | D (Cut) or B (Slide-in) | Yes, staggered |
| Steppe | C (Drift) | Optional |
