# NUVIOR Regulatory — website (redesign, internal draft)

Static, responsive site: 21 pages, no build step. Open `index.html` directly or serve the folder from any web server.
All copy is taken word-for-word from the approved Figma frames (Frame 1 and Frame 2).

## Stack
- Semantic HTML + one design-system stylesheet (`assets/css/main.css`)
- Small raw-WebGL particle layer for the home-page hero (`assets/js/flow.js`, no library)
- GSAP 3 + ScrollTrigger + SplitText (free licence) and Lenis smooth scroll (MIT), self-hosted in `assets/js/vendor/`
- Geist / Geist Mono variable fonts (SIL OFL), embedded in the stylesheet
- Responsive: desktop, tablet and mobile (full-screen mobile menu)

## 3D hero (home page)
- "Canada pathway" card is real HTML text with CSS 3D depth: layers sit at different depths, the card tilts with the mouse, a light sheen follows the angle, and it leans back as you scroll
- Readiness ring fills, the timeline draws to the current step and a light pulse travels along it; rows lift on hover
- Behind it, `assets/js/flow.js` (~6 KB, raw WebGL) draws particle streams that converge on the card and exit toward the top-right; it pauses when off-screen and is masked away from the headline
- Phones and tablets get a gentler tilt; "reduce motion" shows a static card with no animation; without WebGL the hero simply has no particles
- The "Illustrative example — not a client file" note stays visible at every screen size

## Adaptive behaviour (`assets/js/smart.js`)
The site reads how the visitor moves and responds. Everything is progressive enhancement; no content depends on it.
- **Scroll speed:** content leans with fast scrolling and settles when you stop; entrance animations finish about 3.5× faster so fast scrollers never wait; the progress bar glows; a section pill appears ("03 / 11 · section name") and opens a jump list. Press `g` to open the jump list from the keyboard.
- **Pointer speed:** home-page particles part around the cursor, and a quick sweep leaves a brighter wake; the hero card springs and overshoots slightly on a flick; the cursor stretches along its path and presses on click; three clicks on something that isn't clickable show a small ripple.
- **Pauses:** after 6 s without input at the top of the home page, the pathway card walks through its own steps until you move again.
- **Intent:** internal pages are prefetched when you hover (65 ms), touch or tab to a link, so navigation feels instant.
- **Reading:** on articles and policies, a "minutes left" counter follows your position; steady reading-pace scrolling dims the surrounding chrome and the paragraphs away from your eye line; returning readers get "Continue reading" (position saved in localStorage on that device only, page progress only).
- **Forms:** each required field confirms with a check once it's valid; errors show as soon as you leave a field; repeated submit attempts move you to the first missing field, give it a nudge and announce how many fields are left (screen-reader live region).
- **Device & input:** keyboard users get stronger focus rings and no custom cursor; touch users get press feedback; on a struggling device (measured frame rate) or with Data Saver on, the heavy visuals are lightened automatically. Add `?full` to the URL to disable automatic lightening for testing.
- **Reduce motion:** the jump list, reading counter, resume prompt, prefetching and form help stay; leaning, stretching and particle reactions are off.

## Motion & interaction
- Brand intro on first visit; cross-page View Transitions (Chrome / Edge / Safari 18+)
- Lenis inertial smooth scroll; header hides on scroll down and switches to a dark glass style over dark sections
- Mega-menus with descriptions; scroll progress bar; back-to-top ring that fills with progress
- Headlines reveal line by line (masked SplitText); eyebrow labels "decode" in
- Staggered card / list reveals; image clip-path reveals with parallax; hero mock-up rows, readiness meter and device-class bars animate in
- Animated mesh-gradient backgrounds with film grain; cursor spotlight on dark sections
- Custom cursor (grows on links, shows "View"/"Open" on cards); magnetic buttons; 3D tilt + spotlight cards
- Step timelines draw their progress line on scroll; framework marquee speeds up with scroll velocity
- Accordion FAQs, scroll-spy "On this page", clickable booking calendar, inline form validation
- Respects "reduce motion": all motion is switched off and content shows immediately

## Still to do before launch
- Forms are front end only (submit to `thank-you.html`); connect to the real handler and supply select-option lists
- Unlinked: footer "Guides" and "Case Studies"; Health Canada source citations (official URLs to be verified and added)
- Every page has `noindex`; remove only after approval
- Training images are non-identifiable stand-ins pending approved imagery
- Privacy / Terms / Accessibility text is a draft for legal review
- Publication gate: written approval from Raymond Valadkhani for all names, faces, credentials and affiliations
