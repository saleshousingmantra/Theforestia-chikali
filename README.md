# The Forestia Chikhali: website

Static site for The Forestia, Dehu-Alandi Road, Chikhali, Pune. Generated from `scripts/` (same pipeline as the other Housing Mantra project sites).

Build: `bash scripts/build_all.sh` (needs Pillow, bs4, Inter OTF fonts, and `esbuild`/`purgecss` in `$TOOLS/node_modules`). Audits: `python3 scripts/audit_seo.py`, `python3 scripts/audit_deep.py`, `python3 scripts/qa.py`.

Facts come from the developer's brochure ("Coffeetable Dec - The Forestia", not in this repo) and the developer's cost sheet. The site shows only home type, total carpet area and total value from the cost sheet (`COST` in `scripts/content.py`).

## TODO before launch (nothing is invented; these are blank on purpose)
- Possession date (neither the brochure nor the cost sheet states one).
- Confirm the 779 sq ft home type: the cost sheet labels it 3 BHK, but the brochure plan has two bedrooms (see below).
- Map pin: deliberately NOT published (the client does not want the exact location shared). Keep `GEO = None` in `scripts/content.py`; only the region and place-name geo tags are used.
- Relationship manager email: `DEFAULT_MANAGER_EMAIL` in `scripts/src/js/config.js` (name and phone are set: Sagar Hunde, 77190 69911).
- Permission to use the brochure images and logo.
- Social profiles / Google Business Profile for `sameAs`.

## Brochure inconsistencies to confirm with the developer
- The 741/744/779 sq ft 2 BHK unit plan sheet for p31 is titled "3BHK" but is a 2 BHK. The cost sheet likewise lists the 779 sq ft home as 3 BHK; the site table shows it as the cost sheet does, while the 779 sq ft plan pages follow the drawing (2 BHK).
- The dry balcony is 24.2 sq ft on every plan although its metric size differs per plan.

## Scheduled release of guides
`scripts/blog_schedule.json` (optional) can hold `{"release": {"YYYY-MM-DD": [slugs]}}`; run the build daily to publish gradually.

## Image viewer
`scripts/src/js/lightbox.js` is a reusable viewer: any element with `data-zoom="<image>"` opens it (pinch, double-tap, drag, wheel, Esc). It is loaded on the home page and every guide page and builds its own markup and CSS.

## Relative paths (works at a domain root and under a GitHub Pages sub-path)
`scripts/build_all.sh` ends with `scripts/relativize.py`, which turns root-absolute links in every built page into relative ones (`../css/style.css`). Canonical, hreflang, og: and JSON-LD URLs stay absolute on https://theforestia.com. Always rebuild with `build_all.sh`, not `build_site.py` alone, or the pages go back to root-absolute links.

## Scheduled guides
`scripts/blog_schedule.json` lists 20 guides by release date (UTC): 4 per day, 5–9 Dec 2026. The build is date-driven: `bash scripts/build_all.sh` publishes every guide whose date is today or earlier and holds back the rest (no page, hub card, sitemap entry or image until due). Guides are in `scripts/guides_more_a.py` and `guides_more_b.py`; their 500+ word sections are in `guides_more_x.py`. Dry run: `BLOG_DATE=2026-12-09 bash scripts/build_all.sh`, then rebuild without it.

## Search-targeted guides (scripts/guides_seo.py)
25 guides built from the developer's own numbers, modelled on the Ceratec pseo approach: 2 BHK and 3 BHK by area (Moshi, Talawade, Bhosari, Pimpri Chinchwad, Pune), flats under 65, 70, 80 lakh and 1 crore for Chikhali, Pimpri Chinchwad and Pune, and a flats-by-area page per area. Only home types the project sells get pages; place facts come only from the brochure location chart (otherwise a Google Maps link); prices are cost-sheet totals. Released 10 to 14 Dec 2026 (5 a day) through scripts/blog_schedule.json. A category with no live guide gets no hub page until its first guide is released.
