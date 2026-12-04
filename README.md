# regulatory-nuv — NUVIOR Regulatory website (HTML)

Static, responsive HTML build of the final UI frames in the Figma file **Regulatory** (page *NUVIOR Regulatory — Master*).

Repository: https://github.com/Design-NUV/regulatory-nuv (private)

## Pages

| File | Figma frame | Planned route |
|---|---|---|
| `index.html` | 01 · Home | `/` |
| `regulatory-strategy.html` | 02 · Regulatory Strategy & Roadmap | `/services/regulatory-strategy` |
| `medical-device-licensing.html` | 03 · Medical Device Licensing | `/services/medical-device-licensing` |
| `mdel-importer.html` | 04 · MDEL & Importer | `/services/mdel-importer` |
| `readiness-reviews.html` | 05 · Readiness Reviews | `/services/readiness-reviews` |
| `cosmetics.html` | 06 · Cosmetics | `/products/cosmetics` |
| `insight-mdel-phase-2.html` | 07 · Insight · MDEL Phase 2 | `/insights/mdel-phase-2` |
| `book-assessment.html` | 08 · Book an Assessment | `/contact/assessment` |
| `thank-you.html` | 09 · Thank-you | `/contact/thank-you` |
| `training.html` | 10 · Training | `/training` |

Not built on purpose: wireframes, the test frames (Frame 1, Frame 2), the Archive, the Aptos deck and the Decision Sheet. Menu items for pages that don't exist yet (Quality Systems, Post-Market, Medical Devices, Timelines & Fees, Glossary) are shown as "coming soon".

## Structure

```
css/site.css          shared design system (Palette F tokens, type, panels, cards, forms, header, footer…)
css/pages/*.css       page-only styles
js/site.js            header (hides while reading down), menus, reveal, calm motion, form validation
js/vendor/            GSAP 3.15 + ScrollTrigger + SplitText (headline lines, photo and step reveals)
src/partials/         header.html, footer.html (shared on every page)
src/pages/*.html      page bodies — edit these, not the root .html files
assets/               images and icons exported from Figma (photos as .jpg)
build.py              assembles src/ into the root .html files
```

## Editing and building

1. Edit a page body in `src/pages/<name>.html` (or the header/footer in `src/partials/`).
2. Run `python3 build.py` from this folder. It rewrites the root `.html` files.
3. Preview with any static server, for example `python3 -m http.server 8790`, then open http://localhost:8790/.

Each page body starts with a meta line, for example:

```html
<!--meta {"title": "…", "description": "…", "nav": "services", "css": "pages/home.css"} -->
```

`nav` highlights the matching main-menu item (`services`, `products`, `resources`, `training` or empty).

## Motion

Calm on purpose: headlines rise line by line, photos open from a soft inset, process lines draw in, the home banner card settles in with its readiness bar, and the header slides away while reading down. Every effect plays once; nothing tilts, leans or stretches with the scroll. Visitors with *reduce motion* switched on get a still page.

## Before publishing

- **Editorial flags:** yellow pills (`VERIFY`, `CONFIRM`, `SOURCE NEEDED`, `UPDATE COUNT`) mark facts that still need confirmation — e.g. the MDEL licence number, product-category count, practitioner count and Health Canada service standards. Resolve each one before going live.
- **Publish gate:** every name, face, credential and affiliation on these pages needs written approval from Raymond Valadkhani before the site goes live.
- **Compliance:** keep the qualified language (no "will", "guaranteed", "permanent", "cures"). Don't pair a prescription-drug name with a consumer benefit claim. Any before/after image must carry "Individual results may vary".
- **Forms** validate in the browser and then go to `thank-you.html`. They are not yet connected to HubSpot or legal@nuvior.com.
- **French (FR)** is planned for phase 2; the FR toggle is a placeholder.
- A future WordPress version can reuse `css/site.css` and the partials as its theme base.
