# The Forestia Chikhali: website

Static site for The Forestia, Dehu-Alandi Road, Chikhali, Pune. Generated from `scripts/` (same pipeline as the other Housing Mantra project sites).

Build: `bash scripts/build_all.sh` (needs Pillow, bs4, Inter OTF fonts, and `esbuild`/`purgecss` in `$TOOLS/node_modules`). Audits: `python3 scripts/audit_seo.py`, `python3 scripts/audit_deep.py`, `python3 scripts/qa.py`.

Every fact comes from the developer's brochure ("Coffeetable Dec - The Forestia"). The brochure is NOT in this repo.

## TODO before launch (nothing is invented; these are blank on purpose)
- MahaRERA registration number (shown as "to be published once confirmed").
- Prices / cost sheet and possession date (brochure has none).
- Verified map pin: set `GEO` and `MAPQ` in `scripts/content.py`; geo meta and schema switch on automatically.
- Relationship manager name and email: `DEFAULT_MANAGER_NAME/EMAIL` in `scripts/src/js/config.js` and the form text in `build_site.py`.
- Confirm the phone number (9705091055) and permission to use the brochure images and logo.
- Social profiles / Google Business Profile for `sameAs`.

## Brochure inconsistencies to confirm with the developer
- The 741/744/779 sq ft 2 BHK unit plan sheet for p31 is titled "3BHK" but is a 2 BHK.
- The dry balcony is 24.2 sq ft on every plan although its metric size differs per plan.

## Scheduled release of guides
`scripts/blog_schedule.json` (optional) can hold `{"release": {"YYYY-MM-DD": [slugs]}}`; run the build daily to publish gradually.
