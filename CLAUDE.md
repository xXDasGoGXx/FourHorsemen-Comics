# FourHorsemen-Comics: notes for Claude (read this first)

Owner works from an iPad (see HomeCommander-Claude `CLAUDE.md`). This repo is the public website
**https://fourhorsemencomics.net** (owner's comic buying/selling business: "we buy, we sell, everyone wins").

## Status and open items (start here in a new chat; keep this section current)
Last updated 2026-12-10. New chats start with no repos attached: attach FourHorsemen-Comics (and HomeCommander-Claude
for anything on the servers), read both CLAUDE.md files, then this list.

**Live and done**
- Website v3 live, `main` = live (check `version.txt`). Restore kit in `docs/RESTORE.md` + `deploy/`.
- Google: Search Console verified (CNAME `moeglpd573sq`, keep it), sitemap submitted; Business Profile **verified
  2026-11-19** (admin@fourhorsemencomics.net Google account, service area, address hidden, hours 8-8).
- Cloudflare zone rule `Block` fixed 2026-11-19 so Googlebot reaches the website (expression in RESTORE.md).
  Non-US visitors are still blocked on purpose.
- Car magnets: 24x12 design in `marketing/`; the owner ordered 2 from VistaPrint (2026-11-15, font-free PDF).
- Hidden preview page `/originalart` (see Log 2026-11-18), sent to the owner's artist friend.
- Google review link `https://g.page/r/CTb4yj4dONqLEBM/review` (2026-12-06): "Review me on Google" button in About,
  "Leave a review" in the footer, short link `fourhorsemencomics.net/review` (`site/review.html` redirect),
  printable cards + QR in `marketing/`.
  Google hands out the same link with different endings (e.g. `...LEAE/review` on 2026-12-10); the part before the
  ending names the business, so both work. Keep `...LEBM` (it is printed on the cards); no site change needed.
- Business Profile logo (`marketing/google-profile-logo-1080.png`) and cover (`google-profile-cover-1920x1080.png`)
  uploaded by the owner 2026-12-10.
- First Google review 2026-12-10 (owner reported it; first lead from the car magnet came 2026-12-05).
- Customer requests page `/requests.html` (2026-12-10): one collector's want list (Golden Age crime/horror/aviation).
  Update it when the owner reports a book found or a new list; change the "List updated" date each time.
- Search Console: home page and learn.html both indexed ("URL is on Google", learn.html confirmed 2026-12-07);
  sitemap read Dec 4, Success. Open the console signed in as admin@ (his browser is also signed in to an older
  personal Google account, which has no access and shows "verify").

**Waiting on the owner (nothing for Claude to do until he says)**
- Business Profile: add a recovery email (his Yahoo; Google was still asking on 2026-12-06), later real phone photos
  (comics, the car with the magnet, him with a collection). No storefront photo: it is a service-area business with no
  shop, so Google's "exterior" prompt does not apply. Logo + cover uploaded 2026-12-10.
- Original art consignment: waiting for the friend's answer. If yes: get his photos + size, medium, year, price per
  piece and the agreed cut, then replace the preview with the real page (real PayPal buttons, still "ships from the
  artist"). If no: delete `site/originalart.html`.
- eBay posting (HomeCommander-Claude catalog v36/v37, `ebay-post` OFF, no keys): owner said "for later". Needs his
  eBay developer Production keyset + Auth'n'Auth token via `lanner/set-provider-secret.sh ebay` on fhc, then switch
  on `ebay-post`, then `ebay-account` -> write `listings/defaults.json`. Steps: HomeCommander-Claude docs/OPERATIONS.md
  "eBay listings".

**Things to remember**
- fourhorsemencomics.**com** is an unrelated store (Four Horsemen Comics and Gaming, Morgantown WV). Always ".net".
  Not fixable (they use it). As of the 2026-11-28 check from Tucson, neither the site nor the Business Profile was on
  page 1 for "comic books Tucson" or even "four horsemen comics tucson": reviews and photos are the plan.
- The admin@ mailbox password was set by the owner (2026-10-20, add-mail-domain.sh); Claude never had it. The Google
  account on admin@ has its own password (owner reset it 2026-11-19).
- Car-ad statistics (30-70k impressions, 97 % recall) are wrap-industry survey numbers, not evidence for door
  magnets; the honest measure is asking callers how they found him.
- Schwab/stock trading was discussed once and dropped at the owner's request: do not bring it back.

## How it goes live
- Everything under `site/` is the website. Static files only, no build step.
- **Publishing = merging to `main`.** On OMV, container `fourhorsemen-sync` (compose project
  `proxy-security`, file in OMV-Docker-Rebuild `compose/proxy-security/compose.yaml`) fetches `main` every
  2 minutes, copies `site/` to `releases/<commit>` and switches `current` to it; `fourhorsemen-web`
  (nginx, OMV port 8095) serves it. NPM proxies `fourhorsemencomics.net` and `www.` to 192.168.2.181:8095.
- Check what is live: `https://fourhorsemencomics.net/version.txt` = first 12 characters of the live commit.
- Roll back = revert the commit on `main`. The repo is public on purpose (OMV pulls it without keys);
  never commit secrets, customer names or addresses.

## Restore kit (owner, 2026-11-14: "in case the OMV server crashes we have a way to restore it")
- `docs/RESTORE.md`: every piece of the site and how to bring it back (containers, NPM hosts #2/#3 + cert #5,
  Cloudflare records, contact form). Update its tables and "Last checked" line when any of those change.
- `deploy/compose.yaml`: stand-alone copy of the three `fourhorsemen-*` services and their configs, verbatim from
  OMV-Docker-Rebuild `compose/proxy-security/compose.yaml` (production stays the source of truth). After changing
  production, copy the blocks here and run `python3 deploy/check-in-step.py <path to production compose.yaml>`
  (must print IN STEP).
- `marketing/`: car magnet PDF (font-free 300 dpi raster) + JPG + source, Google Business Profile logo/cover, and the business description text.

## eBay listing packages (`listings/`, 2026-11-14)
- Matthew sends photos + details; Claude writes `listings/<sku>/listing.json` + his photos (`01.jpg`...), commits to
  `main`, runs the gateway's `ebay-preview <sku> <commit>` (eBay dry run with fees), shows him, and on his OK runs
  `ebay-post` (he approves in the app). Format and rules: `listings/README.md`. Only his own photos, never stock or
  publisher images. Not part of the website (`site/` only is published).

## Content (v3, 2026-11-14)
- Pages: `index.html` (hero "I buy comics. I sell comics.", Key of the Day, what I buy, how it works, want lists and
  selling tips, why there's no price list, about Matthew + FAQ, contact form), `learn.html` (plain-English value guide:
  keys, eras, grading scale, raw vs slabbed, variants and reprints, why prices move, how to check sold prices, storage),
  `404.html`, `requests.html` (customer requests: books customers asked him to find; linked under the "What I buy"
  cards and in the footers, deliberately NOT in the top menu). `prices.html` redirects to `learn.html`, `sold.html` to
  the front page.
- Requests page rules (owner, 2026-12-10): it must never read as "all I buy". It opens with "I buy all comics"
  (Spider-Man, X-Men, Avengers...) and a "Don't see your books here? Call anyway." box. Titles, issues and condition
  wishes only: no requester names, emails or budgets, and no prices.
- Voice: first person ("I"), Matthew speaking. Only promises the owner confirmed (cash in person around Tucson,
  PayPal for shipped books, straight answer even if he passes, want lists, offers based on current sales).
- **No prices anywhere.** The owner removed the Heritage price guide on 2026-11-14 because old sale prices set false
  expectations ("a comic could've sold for $1000 a year ago but right now it's only 300"). Do not bring back price
  lists or dollar estimates per book.
- **No sold section** until the owner has real sales and asks for it (removed with `data/sold.json`). Invented sales
  are never added (owner asked 2026-10-20, Claude declined).
- `site/data/keys.json`: Key of the Day list (title, issue, cover-date year, publisher, one-line fact; no prices).
  The page shows entry (days since 1970 mod count), so it changes every day with no upkeep. Facts must be well
  established; add or fix entries there only.
- Images: the owner's own photos are welcome (put them under `site/assets/` or `site/photos/`). Never add publisher
  cover scans or other sellers' listing photos.
- Owner: Matthew Malleo, Tucson, Arizona; eBay `abandcomics` since 2011, 100% positive (checked 2026-10-20).
- Phone (owner's cell, published at his request 2026-10-20): (520) 272-3253, `tel:+15202723253`, in the header pill,
  hero, contact section and footers (and the car magnet).
- Contact form: POSTs JSON to `/api/contact` (name, email, phone, intent, books, message, hidden `website` trap,
  `t` = page-open time). OMV container `fourhorsemen-contact` (OMV-Docker-Rebuild `compose/proxy-security`) emails it
  to admin@fourhorsemencomics.net with Reply-To = the visitor. Rate limits: nginx 6/min, service 5/hour per visitor.
- Logo: the owner's artwork, cut out of its gray background: `assets/logo-hero.webp` (hero) and
  `assets/logo-header.webp` (header/footer); `assets/og-image.jpg` for link previews; `assets/logo.svg` is the favicon.
- Fonts: Inter from Google Fonts (`opsz` axis; headings use the display size). Colors are tokens in `style.css`.
- Caching: `/assets/` is cached for an hour (browsers and Cloudflare). When style.css or app.js change, bump the
  `?v=N` on their links in every HTML page (now `?v=8`).

## Log (newest first)
- 2026-12-10: Customer requests page `site/requests.html` + sitemap entry, from a collector's emailed want list (3 top books, 39 more titles). Framed so sellers with Marvel/DC keys aren't put off (owner's concern): "I buy all comics" first, "Call anyway" box, link sits under the What I buy cards and in footers, not in the top menu. CSS added; ?v=8.
- 2026-12-10: Owner uploaded the Business Profile logo and cover from `marketing/`. He has no storefront (service area, address hidden), so no exterior photo; real photos of comics/the car come later.
- 2026-12-10: FIRST Google review on the Business Profile (owner). He re-sent the review link as `g.page/r/CTb4yj4dONqLEAE/review`: same business as the site's `...LEBM` link (both answer Google's sign-in redirect the same way), so nothing changed on the site. Fixed the wrong "local results put the owner first" note.
- 2026-12-07: learn.html is indexed (URL Inspection: "URL is on Google", HTTPS OK), one day after the indexing request.
- 2026-12-06: Search Console email "Alternate page with proper canonical tag" = www, /prices.html, /sold.html pointing to the real pages (intended, no action). Page indexing: 1 indexed, 4 not indexed (403 leftover, redirect, alternate canonical, discovered-not-indexed). learn.html requested for indexing. Verification CNAME still present (checked read-cf-dns-records).
- 2026-12-06: Google reviews: owner got the review link from his profile ("Ask for reviews"): https://g.page/r/CTb4yj4dONqLEBM/review. Added a "Review me on Google" button in the About section, a "Leave a review" footer link, and `site/review.html` (meta-refresh, noindex, not in sitemap) so `/review` is a short link to say and print. `marketing/review-cards-letter-sheet.pdf` (10 business cards, 2x5 on Letter, QR + /review) and `marketing/google-review-qr.png` (QR checked by decoding). No CSS/JS change, so no ?v bump.
- 2026-11-19: Google Business Profile VERIFIED (blue check, public knowledge panel with phone, hours, website; seen by the owner 13:20). Next: upload `marketing/google-profile-*.png` as logo/cover, real photos later. Note: fourhorsemencomics.com (and shop.fourhorsemencomics.com) belongs to an unrelated store, Four Horsemen Comics and Gaming, Morgantown WV; it ranks for the name, so always print and say ".net".
- 2026-11-19: Google could not index the site (Search Console: 4 home-page URLs "Blocked due to access forbidden (403)" since Nov 6). Cause: Cloudflare custom rule `Block` = `(ip.src.country ne "US") or (cf.client.bot)`; Security Events showed Google-InspectionTool from AS15169 blocked by it. Owner changed it to `(ip.src.country ne "US") or (cf.client.bot and not http.host in {"fourhorsemencomics.net" "www.fourhorsemencomics.net"})`; live test 09:59 "URL is available to Google". Rule recorded in docs/RESTORE.md. Side effect to remember: the site is invisible outside the US (non-US block stays by the owner's earlier choice).
- 2026-11-18: Hidden preview page `site/originalart.html` (served at /originalart via nginx try_files `$uri.html`): Original Art consignment mock-up for a friend of the owner's who sells original comic art (art stays with the artist and ships direct; buyer pays Matthew's PayPal; Matthew pays the artist his share). Sample pieces are drawn placeholders, buttons only show a preview note, `noindex, nofollow`, not linked from any page, not in sitemap.xml or robots.txt. Replace with the real page (artist's own photos, real PayPal buttons) only when the owner says the artist is in.
- 2026-11-15: Google Search Console verified (Domain property, same Google account as the Business Profile) with CNAME `moeglpd573sq` -> `gv-djvbg7pp74qr7k.dv.googlehosted.com` (DNS only), added via cf-dns-create. TXT at the apex was not possible: the gateway's create refuses a second TXT at `@` (SPF lives there). Record listed in docs/RESTORE.md; do not delete it.
- 2026-11-15: Google Business Profile created by the owner under a Google account on admin@fourhorsemencomics.net (category Comic book store, service area business, address hidden, hours 8-8 daily, phone + website); video verification submitted, Google says up to 5 days. Logo/cover for it: `marketing/google-profile-*.png` (upload after verification). Still open: Google Search Console (owner sends the `google-site-verification=` TXT value, Claude adds it with cf-dns-create).
- 2026-11-15: Search basics: `sitemap.xml` + Sitemap line in robots.txt, canonical links, schema.org Store data (phone, Tucson service area, eBay link; no street address). Site was not in search results yet; Google Search Console (DNS TXT via Cloudflare) and a Google Business Profile (service area, address hidden) are the owner's next steps.
- 2026-11-14: `listings/` folder for eBay listing packages (gateway catalog v36 `ebay-preview` / `ebay-post`); `defaults.json` comes after the eBay keys are on the gateway and `ebay-account` shows the policy IDs.
- 2026-11-14: v3 live (b862bff). Restore kit added: docs/RESTORE.md, deploy/compose.yaml (+ check-in-step.py, IN STEP), marketing/ (car magnet, description); README rewritten.
- 2026-11-14: v3 redesign at the owner's request ("too much like a template... juvenile"): calmer grown-up look, first person, price guide and drawn covers removed, Key of the Day, learn.html guide. ?v=7.
- 2026-10-20: Phone number added site-wide (tap to call); CSS/JS ?v=6.
- 2026-10-20: Owner confirmed all 'Why everyone wins' promises. Deals are local first (Tucson, cash); shipping + PayPal for bigger books farther away. The PayPal address is NOT published on the site (given per deal by email).
- 2026-10-20: Payment: cash in person (Tucson) or PayPal, both directions (owner: no card machine). Shown in Step 3 and both 'Why everyone wins' lists.
- 2026-10-20: Owner card links his eBay account abandcomics (member since 2011, 100% positive, checked 2026-10-20 on ebay.com/usr/abandcomics). Re-check if the feedback changes.
- 2026-10-20: Tucson / Southern Arizona added; contact form now sends straight to admin@ (no mail app needed), CSS/JS ?v=5.
- 2026-10-20: v2: owner's logo, comic-style redesign, "we buy all comics, keys are our specialty / you never know" message, 50-book price guide from real auction results (prices.html; sold.html redirects), samples removed, contact email live.
- 2026-10-20: Site v1 built (home, sold archive, sell steps, grading guide, contact form), 50 sample sales.
