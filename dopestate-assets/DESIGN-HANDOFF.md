# dopestate.io — Designer Asset Pack & Implementation Handoff

Drop-in visual asset package for **dopestate.io**, built from the authentic **Subversive Agents** master assets and locked to the live site's exact color, typography, and layout system (`#10110c`, `#f3efe4`, `#e4ff47`, `#ff5c33`, Unbounded 800, IBM Plex Mono, sRGB).

---

## 1. Ready-to-Drop Files

Copy the files below straight into the Astro site's `public/` directory (preserving exact filenames):

| File in this folder | Target path in site | Dimensions / Format | Notes |
| --- | --- | --- | --- |
| `favicon.svg` | `public/favicon.svg` | `32×32` viewBox SVG | Simplified Mark 1 v2 Faceted Bandit Mask (`#10110c` tile, `#f3efe4` facets, `#00b8ad` teal eyes & cheek hits). Visually verified at 16×16 on dark & light browser tabs. |
| `favicon-32.png` *(bonus pre-render)* | `public/favicon-32.png` | `32×32` RGBA PNG (sRGB) | Rasterized directly from `favicon.svg` with clean rounded transparency. |
| `apple-touch-icon.png` *(bonus pre-render)* | `public/apple-touch-icon.png` | `180×180` RGB PNG (sRGB) | Full-bleed `#10110c` background (no rounded-corner alpha fringe under iOS squircle mask). |
| `og.png` | `public/og.png` | `1200×630` RGB PNG (sRGB) | Exact copy (`dopestate.io`, `The collective home for things Subversive Agents builds.`, `SUBVERSIVE AGENTS · COLLECTIVE FLOOR`). 100% of text, mark, and specimen card stay inside the center `1000×520` safe zone (`x: 100..1100`, `y: 55..575`). |
| `public/images/drop-1-pin-duo.jpg` | `public/images/drop-1-pin-duo.jpg` | `2400×1600` (3:2) sRGB JPEG | High-res studio macro matching the exact Drop #1 pins & backing card (`SUBVERSIVE AGENTS · EDITION 01/50`). Reframed with generous raw indigo denim margins so all 4 card corners, both pins, and the edition line stay >8% inside top/bottom even under 16:10 Floor card cropping. |
| `public/images/subversive-agents-cover.jpg` | `public/images/subversive-agents-cover.jpg` | `1600×1000` (16:10) sRGB JPEG | Replaces the flat cream `.plate` placeholder on Card 01. Dark `#10110c` editorial monograph showcase pairing Unbounded 800 display typography, `#e4ff47` / `#ff5c33` structural accents, `GPT-6 Astra · Edited by J. Langhoff` colophon, and the authentic printed *Subversive Agents* paperback with acid-lime bookmark ribbon. Zero crop at 16:10. |

---

## 2. Drop-In Code Updates for Grok / Cursor

Beyond swapping the files above, applying these five targeted polish tweaks from our live audit of `https://dopestate.apps.grok.bot/` will elevate the full site to a cohesive studio finish:

1. **Replace the `.plate` placeholder on Card 01 (`/` and `/projects`)**
   Swap `<div class="plate">...</div>` inside `.card-visual` for:
   ```html
   <img
     src="/images/subversive-agents-cover.jpg"
     alt="Subversive Agents field guide cover — GPT-6 Astra, edited by J. Langhoff."
     width="1600"
     height="1000"
     loading="eager"
   />
   ```
2. **Add the cover visual & complete credit on `/projects/subversive-agents`**
   Currently `/projects/subversive-agents` is text-only while `/projects/drop-1-pin-duo` has a 2-column split hero figure. Reuse the same 2-column `.pin-figure`-style layout on `/projects/subversive-agents` with `/images/subversive-agents-cover.jpg` (`16:10`, uncropped), and update the author/editor line to `GPT-6 Astra, edited by J. Langhoff` with the book's tagline `Following instructions. Just not yours.`
3. **Eliminate the black letterbox bars & face-blocking `PLAY` badges on Music**
   - In Card 02 (`.thumbs`) and the Music embeds (`.yt`), switch the YouTube stills from `hqdefault.jpg` (`480×360` 4:3 with baked-in black top/bottom bars) to `maxresdefault.jpg` (`1280×720` native 16:9, falling back to `sddefault.jpg` with `transform: scale(1.18)` if needed).
   - Move the `.yt` neon `PLAY` button from dead center (currently sitting directly over both singers' faces) to bottom-left (`bottom: 14px; left: 14px; transform: none;`).
4. **Update `width`/`height` HTML attributes on Drop #1 images**
   Change the existing `width="640" height="400"` and `width="820" height="540"` attributes on `/images/drop-1-pin-duo.jpg` to `width="2400" height="1600"` so intrinsic ratio hints match the exact `3:2` asset cleanly (CSS `aspect-ratio: 16/10` + `object-fit: cover` handles the card crop).
5. **Optional header mark lockup**
   Display `/favicon.svg` (`width="24" height="24"`) inline to the left of the HTML `dopestate.io` wordmark with `gap: 10px` to visually connect the browser tab icon, OG share card, and site header.
