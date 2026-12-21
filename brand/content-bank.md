# Content bank: hooks, formats, captions and post ideas

Companion to `brand/content-engine.md`. Use it at the "create" step: pick an idea, pick a hook pattern, pick a format, write.
The rule underneath all of it: **show real work** (Bookings screens, concept sites, the CMS) instead of a generic tip card.

Research notes (Dec 2026, vendor blogs, numbers unverified so never quote them in posts): Instagram weighs saves and sends heavily;
carousels get re-shown to people who swiped past slide 1, so slide 2 is a second hook; posts that earn saves are checklists,
mistakes, step-by-steps, teardowns and before/after; slide 1 text stays under ~10 words.

## Hook patterns (slide 1 and the caption's first line)
Use one per post. Rotate; never two of the same pattern in a row. `*stars*` mark the accent word in studio headlines.

| Pattern | Shape | AERELO example |
|---|---|---|
| Specific number | "[N] [things] in [time]" | "Book a fade in *4 taps.*" |
| Cost of doing nothing | "You're losing [X] every time [Y]" | "Every 'how much?' DM is a booking you *haven't* got yet." |
| Teardown | "I redesigned / looked at [X]. Here's what changed." | "A salon homepage, *taken apart.*" |
| Wrong vs right | "Stop [habit]. Do [this]." | "Stop sending your price list as a *photo.*" |
| This or that | "[A] or [B]? Swipe." | "DM to book, or *book online?*" |
| Behind the screen | "What [owner] sees at [moment]" | "Monday 8 a.m. in the *back office.*" |
| Insider list | "[N] things your customers check before they [act]" | "5 things people check *before* they book." |
| Question they're asking | Their exact words | "'Do I really need a website if I have Instagram?'" |
| Myth | "'[myth]' isn't true. Here's why." | "'Websites are expensive.' Here's what US$450 *gets.*" (price only from pricing.json) |
| Build in public | "We built [thing]. Here's [detail]." | "We built *7 sites* nobody asked for. Here's why." |

Slide 2 re-hooks: the stakes, a real scene (`chat`), or the first screen. Never "Let's dive in".

## The grid (what the profile looks like, not just the post)
Aiden, Dec 21: the grid must not look like one template repeated. Every first slide is one of three tile kinds:
- **image**: `photo`, a full-bleed real photo or a real site screen edge to edge, with almost no text (concept sites, Aiden's own photos).
- **screen**: a product screen in a device (`screen-cover`, `flow`, `browser`, `annotate`, `phone`, `split`).
- **type**: words as the image (`poster`, `quote`, `bignum`, `cover`/`single`, `versus`, `checklist`).
Grounds come from the social palette in `brand/content-engine.md` (brand grounds about half, `sun` at most 1 in 9).
Rules: neighbours (side by side or stacked) differ in kind and in ground; aim for about a third of each kind; image tiles carry
no headline (the caption's first line is the hook). Check with `social.py grid <newest> ... <oldest>` before scheduling a week; it
renders the 3:4 tiles the profile shows and flags rhythm clashes. Real photos (Aiden's desk, builds on a laptop, Kingston streets,
shops we've built for, with permission) are the best image tiles; ask him for them. AI artwork per `brand/art-direction.md` can fill
image tiles too (generated on his computer).

## Format menu (layout → when to use it)
Set `"style": "studio"` for the new look (top bar, gold progress rail, no orbit). Layouts work in both styles unless noted.

| Layout | Best for | Needs |
|---|---|---|
| `screen-cover` | Cover that shows the product at once | `headline`, an asset, `device` (phone/browser) |
| `flow` | Step-by-step on 2–4 phones (booking flow, setup) | `title`, `screens`, `steps` |
| `annotate` | Pointing at what matters on one screen (≤4 pins) | `title`, an asset, `pins` [{x,y,text}] in % |
| `split` | Before/after, DM vs booking page, two first lines | `title`, `left`/`right` with `label` + `text` or `asset` |
| `versus` | Poll-style "A or B" to drive comments | `title`, `left`, `right`, `prompt` |
| `browser` | A desktop screen (dashboard, concept site) | `title`, an asset, `url` |
| `bignum` | One number from the product or a sourced stat | `number`, `caption`, `source` if a stat |
| `quote` | A customer's typical words (not a fake testimonial) | `quote`, `by` as a type ("every Friday DM"), never a name |
| `chat` | The DM scene that shows the problem | see README |
| `phone` | One real screenshot in a frame | `existing` asset |
| `checklist` | Save-this summary, second-last slide | see README |
| `photo` | Image-led grid tile: a real photo or a site screen full-bleed | an asset, `badge?`, `scrim_color: light` on light images |
| `poster` | Type-led grid tile: 2–6 huge words | `headline`, `kicker?`, `footer?` |

## Real screens we have (`brand/captures/`)
- **`bookings/`** – captured from the Bookings app running locally with the three demo shops and seeded **sample** data:
  Fade Factory Barbers (Half Way Tree), Lush Locks Hair & Nails (New Kingston), Blue Mahoe Day Spa (Ocho Rios).
  Phone booking flow (`phone-fade-factory-1..5`, dark variants), desktop dashboard (calendar, insights, earnings, clients,
  waitlist, branding, WhatsApp) and the phone dashboard. **Any slide using dashboard or desktop screens needs a badge containing
  "demo"** (e.g. "Demo shop · sample data"); `validate` enforces it. Demo prices on these screens are J$ and are demo data, not AERELO prices.
- **`concepts/<site>/`** – crown-cove, driftwood, lumen-gear, pimento-coal, solace-sea, sunharbour, tenth-parish: desktop hero and
  features, phone hero/section/feature. **Any slide using them needs a badge or label containing "concept"**, and the manifest sets
  `"concept": true`.
- To refresh or add screens: run Bookings locally with seeded demo data (see `tools/social/README.md`, "Capturing real screens").
  Never edit a screenshot to show something the product doesn't do.

## Caption formulas
Under 150 words, no hashtags in the caption, one CTA.
1. **Hook → proof → CTA:** restate the hook · 2–3 lines on what the slides show · one line of local search words · CTA.
2. **Problem → turn → offer:** the DM/no-show/price-photo pain · "Here's what changes" · what AERELO does (live products only) · CTA.
3. **Question post:** restate the question · our short answer · "Tell us yours in the comments" (drives comments for `versus`).
4. **Build in public:** what we built · one decision and why · "Concept project, designed by AERELO. Not client work." if concept.

CTAs that earn a signal: "Save this for when you redo your site" (save) · "Send this to the barber who still books by DM" (send) ·
"Comment BOOK and we'll send the demo" (comment, Aiden answers) · "Link in bio: aerelo.dev" (click).

## Post ideas (pick, then check the Notion calendar for repeats)
Bookings (live)
1. Book a fade in 4 taps – show, `flow` + `annotate` · *drafted: `content/book-a-fade-in-4-taps`*
2. Monday 8 a.m. in the back office – show, `browser` + `annotate` · *drafted: `content/back-office-monday`*
3. The waitlist that fills a cancellation for you – show, `annotate` on `desktop-fade-factory-waitlist`
4. Reminders on WhatsApp, not phone calls – teach, `chat` + `annotate` on `desktop-fade-factory-whatsapp`
5. Your booking page, in your colours – show, `split` of `phone-fade-factory-1` vs `phone-lush-locks-1` + `annotate` branding screen
6. Barber, salon, spa: one system, three shops – prove, `flow` of the three `*-1-services` phones
7. What the insights page tells you on a slow week – teach, `annotate` on `desktop-*-insights` (no invented numbers; it's sample data)
8. Light or dark booking page? – `versus` with `-3-times` vs `-3-times-dark`
9. "Do I need an app?" – teach, answer: a booking link in bio works, `phone` of the booking page
Websites and concept sites (concept builds are labelled)
10. A salon homepage, taken apart – prove, `annotate` · *drafted: `content/salon-site-teardown`*
11. 7 concept builds, 7 trades – prove, `flow` · *drafted: `content/seven-concept-builds`*
12. Same business, two first lines – teach, `split` on a concept hero
13. What a villa site needs that a restaurant site doesn't – teach, `split` driftwood/sunharbour vs pimento-coal
14. Phone first: the hero at 390 px – teach, `flow` of three `m-hero` captures
15. "Websites are expensive" – offer, `bignum` with a price from `pricing.json` only + what it includes from aerelo.dev
Teach (no product screen needed)
16. DM to book or book online? – teach, `versus` + `checklist` · *drafted: `content/dm-to-book-or-book-online`*
17. Your DMs are doing your website's job – teach, `chat` · *drafted: `content/dms-doing-your-websites-job`*
18. 5 things people check before they book – teach, `checklist`, then `annotate` on a booking page
19. Stop sending your price list as a photo – teach, `split` (blurry photo vs services list screen)
Stays (coming soon: no dates, no prices, no feature promises)
20. "Something for villas and guest houses is on the way" – teaser, single image with AI art (see below), caption says "coming soon"

### Stays teaser: art prompts (run on Aiden's computer; cloud workspace can't reach OpenAI)
Follow `brand/art-direction.md`: one subject, named empty space, no faces, hands, screens or text, one gold accent.
- *cover*: "A quiet Caribbean guest-house veranda at dawn, two empty wooden chairs and a small table facing the sea, shot from the
  side, deep teal shadows and mist-blue sky, the upper 40% of the frame left as calm open sky for a headline, one small brass key
  on the table catching gold light."
- *detail* (optional): "Close crop of a whitewashed louvred door half open onto a sunlit tiled floor, soft morning light, teal
  and stone palette, left third of the frame plain wall for text, a single gold door handle as the accent."
