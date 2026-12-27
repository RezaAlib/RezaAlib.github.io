# ralibakhshi.com

Personal academic website of Reza Alibakhshi, served by GitHub Pages from the `docs/` folder of the `main` branch.

## How the site is made

- `data/` holds all the content as plain YAML files.
  - `profile.yml`: name, position, links, the home page texts, education.
  - `research.yml`: journal articles and their ranking badges, papers in progress (described without titles), proceedings, coauthors, talks.
  - `teaching_service.yml`: courses, awards, editorial roles, reviewing.
- `templates/` holds the page layouts (Jinja2).
- `static/` holds the stylesheet, the small script for the coauthor map, fonts, images, favicons and the CV.
- `build.py` reads the data, fills the templates and writes the finished site into `docs/`.
- `tools/make_images.py` redraws the favicons and the social sharing card. It only needs to run again if the name, photo or colours change.

## Updating the site

1. Edit the relevant file in `data/` (for example, add a new article to `journal_articles` in `research.yml`).
2. Run `python3 build.py --domain ralibakhshi.com` (requires `pip install jinja2 pyyaml`).
3. Commit both the data change and the rebuilt `docs/` folder, and push to `main`. GitHub Pages publishes within a few minutes.

To replace the CV, overwrite `static/files/Reza-Alibakhshi-CV.pdf` and rebuild.

## Design notes

- Colours: IBM Carbon's White theme (Blue and Cool Gray, from the `@carbon/colors` package). White page `#FFFFFF`; Blue 80 `#002D9C` for the name, headings, years, paper titles and section frames; Blue 60 `#0F62FE` for link underlines, rules and the frame pins; Cool Gray 100 `#121619` text; Blue 10 `#EDF5FF` behind dates; Cool Gray 70 `#4D5358` secondary text; Cool Gray 20 `#DDE1E6` hairlines; Blue 30 `#A6C8FF` under journal names of papers under review; Blue 20 `#D0E2FF` for selected text. Ranking badges keep the hues Reza specified, made more vivid in OKLCH (same hue, higher chroma): FT50 `#F9B050` (originally `#F4CC9E`), ABDC `#0A4FA4` (originally `#245292`), ABS (AJG) `#2CB4C5` (originally `#7BC5D0`).
- Coauthor map: Equal Earth projection from the eastern Americas to Iran (Iran must stay in view); land Cool Gray 20 Hover `#CDD3DA`; one Blue 80 circle per city whose area grows with the number of coauthors; names in a card on hover, focus or tap, never listed under the map. The land and projection come from `tools/make_map.mjs` (written to `data/map.json`); cities are in `data/research.yml` under `places`.

- Type: Literata for reading text and headings, Schibsted Grotesk for navigation and labels, both under the SIL Open Font License and served from this site (no requests to Google Fonts).
- The old Google Sites address `/home` redirects to the home page, and `/research` keeps its address.

## Design rules (December 2026)

These hold on every page and at every screen width. Change them here and in the token block of `static/css/site.css` together.

- Sections: each section sits in a 2px Blue 80 outlined frame, with its heading as a label riding on the frame's top edge and a 16px Blue 60 square pinning the lower right corner. The frames stand one above the other, aligned on both edges, never stepped or zigzagged. The text inside a frame fills the frame's whole inner width. Inner page titles sit centred above the frames, with no band.
- Type hierarchy: page title, then section label, then year, then item title, then body text, then details. Nothing inside a section is ever larger than the section's label. Sizes: section label 24 to 28px (`--fs-label`), publication years 22px (`--fs-year`, 20px on phones), paper, card and course titles 19px (`--fs-item`), body 18px (17px on phones), details 15px.
- Opening: name 35 to 74px, position 15px, statement 18 to 21px. The portrait is a circle 15.4 to 24.2rem across (9.7rem on phones), placed right after the text, one column gap away, with its centre level with the "Assistant Professor" lines, so no empty strip opens between text and photo.
- Titles: paper titles run to the end of the line before they wrap (no balancing into two equal halves), and never end on a single word.
- Details: dates ("December 2019", "ECIS 2027", course years such as "2023–present") sit in small tags, Schibsted Grotesk 13px semibold in Blue 80 on Blue 10 `#EDF5FF` with 4px corners. Places and affiliations ("Munich, Germany") are Literata italic, 15px, Cool Gray 70. Award flags stay in bold Schibsted Grotesk.
- Lists: every item in a list is visibly separated, with a Cool Gray 20 hairline above it and space around it. No list is a stack of bare lines.
- Papers under review: the journal name is underlined with a 2px Blue 30 line set low, heavier and paler than a link's underline so it does not read as a link. Titles of unpublished papers are never shown.
- Dated lists: talks, recognition, roles and courses share one layout, a date tag on the left and the item with its detail line on the right.
- Subsections inside a frame (Journals, Conferences, Reviewer Awards) use Schibsted Grotesk 16px semibold in Blue 80. Associate Editor roles sit under a Conferences subsection; a Journals subsection will join it when there is one.

## Custom domain

The domain is registered at Squarespace. GitHub's records for an apex domain are four A records pointing to `185.199.108.153`, `185.199.109.153`, `185.199.110.153` and `185.199.111.153`, and a CNAME record for `www` pointing to `rezaalib.github.io`. Check GitHub's documentation on managing a custom domain before changing DNS, since these values can change.
