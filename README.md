# NUVIOR Regulatory — HTML pages

Static HTML build of the final UI frames from the Figma file **NUVIOR Regulatory** (`Regulatory` file, node *NUVIOR Regulatory — Master*).

## Pages

| File | Figma frame | Route |
|---|---|---|
| `01-home.html` | 01 · Home | `/` |
| `02-regulatory-strategy-roadmap.html` | 02 · Regulatory Strategy & Roadmap | `/services/regulatory-strategy` |
| `03-medical-device-licensing.html` | 03 · Medical Device Licensing | `/services/medical-device-licensing` |
| `04-mdel-importer.html` | 04 · MDEL & Importer | `/services/mdel-importer` |
| `05-readiness-reviews.html` | 05 · Readiness Reviews | `/services/readiness-reviews` |
| `06-cosmetics.html` | 06 · Cosmetics | `/products/cosmetics` |
| `07-insight-mdel-phase-2.html` | 07 · Insight · MDEL Phase 2 | `/insights/mdel-phase-2` |
| `08-book-assessment.html` | 08 · Book an Assessment | `/contact/assessment` |
| `09-thank-you.html` | 09 · Thank-you | `/contact/thank-you` |
| `10-training.html` | 10 · Training | `/training` |

Wireframes, test frames (Frame 1, Frame 2), the Archive section, the Aptos case-study deck and the decision sheet are intentionally not built.

## Notes

- Layout is the 1440px desktop frame from Figma. Each page is a standalone file; Tailwind is loaded from the Tailwind Play CDN and Geist / Geist Mono from Google Fonts.
- **Images and icons:** the Figma asset URLs in the source are temporary, so the `<img>` tags point to `assets/<file>`. The `assets/` folder is not yet populated. Export those files from Figma and place them there before publishing.
- **Placeholders to verify before publication:** the source marks several items `[VERIFY]` (MDEL holder licence number, "Verify on Health Canada's listing", the "Product categories" count, the "Source needed" note). Keep them until confirmed.
- **Publish gate:** any named person, face, credential or affiliation in these pages needs written approval from Raymond Valadkhani before going live.
- Copy follows the qualified-language rule (no "guarantee", "ensure", "100%"). Do not add prescription-drug consumer claims.
- Not built: the WordPress version (future), responsive breakpoints below 1440px, and interactive behaviour (menus, forms).
