# AERELO social post rules

Hand this file to any session that makes AERELO social content (images, carousels, reels). Follow it exactly. Check every output against the checklist at the end before delivering.

**Updated 2026-12-20:** the Instagram content engine brief (`brand/content-engine.md`) is now the standing brief. Where this file disagrees with it (cadence, prices, scheduling tool, hashtags, grounds, Reel safe zone), the brief wins; those points are updated below.

## 1. Brand name and logo
- The company name is **AERELO**. Never write "Aerelo Studios" or "AERELO Studios" in copy, captions, hashtags, alt text or file names.
- Use the real AERELO logo (globe and orbit-ring mark with the gold dot, from the brand kit or website). Never replace it with typed text.
- Text and logos are rendered as real layouts (HTML/SVG), never baked into generated images.

## 2. Format and sizes
- Instagram and Facebook posts: 1080 x 1350 (4:5), margins 88px.
- Reels and TikTok: 1080 x 1920 (9:16). Keep the top 250px and bottom 400px clear of text (platform UI covers them).
- Feed posts: keep the headline inside the centre 1080 x 1080 so the profile-grid crop doesn't cut it.
- Reels: captions plus original music, no voiceover unless asked. Stack the CTA button above the logo, never side by side.

## 3. Colour and mix
- Grounds for content-engine posts: Black #000000 (product and demos), Mist #F4F9F9 (education), Teal #08808D (promo and announcements). Rotate them across the grid; gold stays the one accent on all three.
- Every post carries one real visual beyond words (real screen in a phone frame, message thread, concept site mockup, before/after, or a real Caribbean business photo).
- Palette: Night #121515, Paper #F7F5F0, Mist #F4F9F9, Gold #F5C13A (the one accent), Teal #08808D / #066B76 / #5BC0CC, Slate #A9B2B4, Ink #0C2027, Ink-2 #3E5257.
- Posts are **not only black and gold**. Mix Night and Paper grounds across the week and allow an occasional teal splash close to the existing design language.
- At most one splash of colour per post (a numeral, icon or rule). Never gold text on Paper; use teal for numerals on Paper.
- Fonts: Jost 300 for headlines, Outfit for body and the wordmark, DM Mono for small labels.

## 4. No duplicated information (most repeated mistake)
- If a carousel slide already shows a counter (for example "01 / 04" top left, or the dots top right), **do not add a numbered teal eyebrow ("01") above the heading**. Content slides carry the counter only.
- Never show the same fact twice on one slide (counter and eyebrow, heading and label saying the same thing, caption repeating the slide verbatim in a second line).
- Read every slide and look for repetition before delivering.

## 5. Labels
- **Cover slides and single posts** keep one short, specific mono label top left (for example "Homepage", "Design principle", "Copywriting", "Booking site"). It tells the reader what the post is about.
- Never use vague filler labels ("Content", "Info", "Post").
- **Closing / CTA slides have no label at all.** Never put "Next" in the top-left corner.
- Do not add decorative text only to fill empty space. If you cannot say what a piece of text is for, remove it.

## 6. Carousel structure
- Cover (topic label, headline, "Swipe" hint), content slides (counter, heading, one supporting line), closing slide (headline, button, footer).
- **One continuity device per carousel** (updated 2026-11-05). Default is the orbit line: it must connect continuously from slide to slide and never end or drop off inside a slide (y(x) = 1130 - 420u - 60 sin(pi u), u = x / (N x 1080), gold dot at local x = 900 - 130 i). Other approved styles (manifest key `style`): `cards`, `spec`, `pano`, `wireframe`, `polaroid`, `zoom`, `editorial`. Pick with `python tools/social/social.py pick-style <kind>`; do not repeat any of the last 3 posts' styles. Style notes are in `brand/carousel-formats.md`.
- The lead text sits directly under the heading; keep the ring away from all text.
- Same typography, spacing, colours and layout on every slide.

## 7. Copy and claims
- **No prices (Aiden, Dec 21, 2026):** no prices in captions or on slides, not even live ones. `brand/pricing.json` has `posts_may_show_prices: false` and the validator rejects any amount. (Old rule, now off: only USD amounts that are on aerelo.dev/pricing, checked that week and listed in `brand/pricing.json` (the validator enforces this for content-engine posts). Coming-soon products (AERELO Stays, AERELO Pay, the shop's own WhatsApp number) never get prices or dates. Older posts without a `pillar` keep the no-prices rule.
- One CTA per post, and it is always a conversation, not a sale: **"Book a free call"** or **"Get a free website audit"** (link in bio). No "comment BOOK", no "save this" as the only CTA.
- No invented features, guarantees, timelines or results.
- Statistics need a named source and year that was opened and read for the post; otherwise drop the stat. These were already checked, and say "participants" for the Stanford study:
  - Backlinko, 2019: first Google result gets 27.6% of clicks, page two 0.63% (no ratio claim).
  - Google/DoubleClick, 2016: 53% of mobile visitors leave if a page takes over 3 seconds.
  - Deloitte and Google, 2020: a 0.1s faster mobile site lifted retail conversions by 8.4% (mobile retail sites).
  - Stanford Persuasive Technology Lab, 2002: 46.1% of participants judged credibility partly by design.
- Plain, direct tone. Premium, not generic. Avoid AI-looking decoration and repeated templates.

## 8. Layout checks
- Headlines must not wrap awkwardly or overflow; nothing within 84px of the edge.
- Nothing overlaps (text over ring, text over icons, text over check circles).
- Check every rendered file by looking at it, not only by code.

## 9. Production and logging
- Image generation (when used) goes through the OpenAI image API in the repo AERELO/aerelo-social-assets, preferred model gpt-image-2.6-sunburst, no silent model substitution. Never ask the user to paste an API key into chat and never read or print secret files; the user enters keys themselves in the git-ignored .env.images.
- For carousels the user discusses the content, Claude makes the whole carousel and places the artwork without asking approval for each image. The user approves the finished carousel.
- Design in the Claude Design canvas with the saved "Aerelo Studios" design system (that is the design system's name, not brand copy). Use Moda only when asked.
- Cadence: 4 feed posts a week (Mon 12:00, Wed 18:00, Thu 09:00, Sat 10:00 Jamaica time, UTC-5) plus Stories. See `brand/content-engine.md`.
- Schedule through **Zernio** (Instagram account aerelo.dev, ID 6b1855d8fc7fee4a6e9eee9b) only after Aiden approves the post: `python tools/social/social.py publish-plan <slug> --at "YYYY-MM-DD HH:MM"` builds the `posts_create` call from raw.githubusercontent.com image URLs. Metricool is no longer used for new posts. The user posts TikTok themselves.
- Hashtags: 3 to 5, including `#AERELO` exactly; `#aerostudios` and `#aerelostudios` are banned. Kept in the manifest's `hashtags`, not in the caption.
- **Every post is logged in the Notion Content Calendar**: publish date and time, platform, Instagram caption, TikTok caption, hashtags, file links, Zernio post ID, pillar, stat sources, and the 24-hour numbers the next day. New posts start as "Needs review" with a blank date unless a date is given. Statuses: Idea, Draft, Needs review, Rejected, Approved, Scheduled, Posted. Add one or two posts per call because long calls failed before.
- When an image changes after scheduling, regenerate, push to the repo (new folder), update the Zernio post and the Notion row together.

## 10. Pre-delivery checklist
- [ ] Brand name is AERELO everywhere
- [ ] Real logo used
- [ ] No prices anywhere; CTA is "Book a free call" or "Get a free website audit"
- [ ] 3-5 hashtags including #AERELO; one CTA; caption under 150 words
- [ ] One real visual; concept work labelled
- [ ] Every statistic is on the approved list with source and year
- [ ] No numbered eyebrow on carousel content slides
- [ ] No "Next" or any label on closing slides
- [ ] Cover and single labels are specific, not vague
- [ ] No duplicated information on any slide
- [ ] Orbit line continuous across all slides
- [ ] Night and Paper mix, at most one colour splash per post
- [ ] No overflow, no overlap, margins respected
- [ ] Approved by Aiden before scheduling; logged in Notion and, if scheduled, in Zernio
