# Siteloft preview kit

This folder holds everything a run needs to build a preview site. It has no index.html, so it never shows as a page.
The repo is public: keep account names, keys, home addresses and private notes out of this folder.

- `sitekit.py`: the `page()` template every preview uses (adds the demo bar, nav, map, footer, phone buttons).
- `builds/`: one build script per preview. `builds/_photos.py` copies bank photos. Copy the newest one that fits as a starting point.
  Run from this folder: `python3 builds/<slug>.py <out_dir> <repo_root>` (repo_root is the clone, which holds `bank/`).
- Photo bank: `../bank/<type>/<id>.jpg` (1536x1024), listed in `../bank/manifest.json` ({id, type, kind: hero|detail|place, desc, file}).
  Never delete bank photos. New photos are made on the owner's computer, not in the cloud.

## Lead type -> bank type
barber/barbershop -> barber; hair studio/salon -> salon; nail salon -> nails; bakery/custom cakes/home bakery -> bakery;
henna artist/bridal henna -> henna; landscaping/lawn -> landscaping; mobile mechanic/auto repair -> mechanic;
mobile dog grooming/pet groomer -> pet-grooming; handyman/cleaning/home improvement -> home-improvement; movers -> movers;
bridal alterations/boutique/tailor -> tailoring. No match: build a photo-free design (SVG art, like builds/hennabysravs.py).

## Photos
- Used/unused lives in the dashboard collection `photos`, one doc per bank id: {type, kind, desc, file, used, usedBy, usedOn}.
  Add a doc (used:false) for any manifest id that has none.
- Take only used:false photos of the right type: a hero-kind photo first, then detail/place. Up to 3 per lead
  (2 when the type has 6 or fewer left). Mark them used (with ifVersion) BEFORE publishing, so two runs never take the same photo.
- Low bank: a type with fewer than 3 unused photos needs the owner's computer to make more.

## Building one preview
1. Facts only from the business itself: its own site, Booksy, Thumbtack, GigSalad, The Knot, Square, Vagaro and similar pages,
   starting with the lead's `profiles` links. Facebook and Nextdoor can't be read from the cloud.
   If none can be read, build a light preview from the lead's own fields only (name, type, town or area, email):
   no services list, menu, prices, hours, years, reviews or claims. Word interactive parts as the customer's request
   ("tell us what you need"), never as a list of what the business offers. Say so in the build script's docstring.
2. New look every time (fonts, colours, layout) plus one interactive thing that fits the trade, usually a small planner that
   opens an email to the business's own address (mailto). Home businesses: town only. The demo bar stays (page() adds it).
3. Photos go to `<slug>/img/a.jpg, b.jpg, c.jpg` (builds/_photos.py does this).
4. Check: python3 runs clean, the last inline `<script>` passes `node --check`, nothing reads NaN or undefined.
5. Publish: copy `<out_dir>/<slug>/` to the repo root, commit, `git -c push.negotiate=true push origin HEAD:main`.
   Save the build script to `_kit/builds/<slug>.py` in the same commit. Live at https://siteloft.github.io/<slug>/ after a minute or two.
   The cloud can't fetch siteloft.github.io with curl; check it with WebFetch.
6. Never change another site's folder, the root index.html, or shots/.
