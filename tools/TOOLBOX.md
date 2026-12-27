# Website improvement toolbox

The outside tools we use to check and improve ralibakhshi.com, what each one is
for, and whether it suits this site. The site is plain HTML and CSS built by
`build.py` from Jinja templates, with no JavaScript framework, so tools that
need React fit badly and tools that read finished HTML fit well.

Last reviewed: 27 December 2026.

## In regular use

### Hallmark (github.com/nutlope/hallmark, MIT)

A design skill from Together AI that keeps pages from looking machine-made.
Two parts matter for us:

- `sloplint`, a linter that reads the built pages and renders them at eight
  widths (320 to 1920 px), then reports problems by tier. Floor findings
  (contrast, keyboard focus, reduced motion, sideways scrolling on phones,
  invented facts) must be fixed. Reflex findings are habits that can be kept
  with a written reason. Finish findings are craft notes.
- `audit` and `redesign` modes. We only use audit and the lightest redesign
  depth, "polish", which keeps the layout and the look and fixes only what a
  gate names.

How to run it (from any session):

```bash
git clone --depth 1 https://github.com/nutlope/hallmark /home/claude/toolbox/hallmark
npm i -g puppeteer-core            # the render tier also needs Chrome
python3 build.py --domain ralibakhshi.com
python3 -m http.server 8765 --directory docs &
HALLMARK_PUPPETEER=$(npm root -g)/puppeteer-core \
node /home/claude/toolbox/hallmark/skills/hallmark/scripts/sloplint.mjs docs/css \
  --genre editorial --render \
  --url http://localhost:8765/ --url http://localhost:8765/research/ \
  --url http://localhost:8765/teaching/ --url http://localhost:8765/service/ \
  --url http://localhost:8765/404.html
```

Lint the served pages (`--url`), not the files on disk. The pages link their
stylesheet, fonts and images with addresses that start at the site root
(`/css/site.css`), which do not resolve from disk, so a disk run reports
missing fonts, a missing portrait, no focus styles and sideways scrolling that
the real site does not have.

The first lines of `static/css/site.css` carry Hallmark's check stamp. It
records that the site is a polish of the owner's own design, that the words are
the owner's (`copy: verbatim`) and that a pure white page is chosen
(`surface: absolute`, plus a waiver for gate 7b). With the stamp in place the
layout gates report as notes instead of failures.

### Unslop (github.com/heydamir/unslop, CC BY 4.0, by Damir Sokolovsky)

A skill that audits a screen against a list of AI-design tells (purple
gradients, glows, emoji labels, shouty copy, uneven spacing, tracked capital
labels) and then fixes spacing, colour, icons, copy, type, layout, details,
visuals and motion in that order. Its first step decides how much to change:
heavy slop gets the full process, light slop a polish, and a screen with no
slop gets two or three small refinements at most. Credit to the author is a
condition of the licence; it appears in the stylesheet comment and here.

How we use it: read `skills/unslop/SKILL.md` and `references/signs.md` from a
clone and walk the list against screenshots of the live pages.

## Kept for occasional use

### Hairline (github.com/lucasmarkes/hairline, MIT)

Thirty-three isometric line drawings that react to the pointer, usable from a
plain script tag and themed with CSS variables (`--hairline-plate`,
`--hairline-hi`). It is decoration, so it does not belong on the main pages,
where both Hallmark and Unslop warn against adding ornament. The one place it
could earn its keep is the 404 page, as a small moment on an otherwise empty
screen. Not used yet.

### 21st.dev MCP (21st.dev/mcp)

A server that lets a coding agent search more than 12,000 React components,
read saved design preferences and run a "Design Bug Bot" review. Search is
free; component code and the bug bot use paid allowances. The components are
React with Tailwind-style classes, so each would have to be rewritten as plain
HTML and CSS for this site. It is not in the Claude connector directory search
(December 2026), so using it would mean adding it as a custom connector. Worth
it only if we want the bug bot's second opinion.

### Astryx (astryx.atmeta.com, by Meta, open source, beta)

A design system of more than 200 accessible React components, themes and page
templates, with a command line and MCP server for agents. It needs React 19 and
StyleX, and its templates are app screens (settings, chat, checkout). Adopting
it would mean rebuilding the site as a React app for no gain, so we use it at
most as a reference for how an accessible component should behave.

## Our own tools

- `tools/gemini-image-prompt.md`: master prompt for the Writing for
  Practitioners card images (Gemini).
- `tools/make_images.py`: favicon and sharing card; colour set by `NAVY`.
- `tools/make_map.mjs`: the land outline and Equal Earth projection for the coauthor map, written to `data/map.json`. `build.py` places the cities with the same formula and checks it against a test point.
- Umami Cloud: private visitor statistics (see README).

## Findings we keep on purpose

These come back on every Hallmark run. Each is a decision, not an oversight.

| Gate | What it says | Why we keep it |
| --- | --- | --- |
| 7b | Pure white page | Reza chose IBM Carbon's White theme: #FFFFFF page under Cool Gray 100 #121619 text (December 2026) |
| 19 | En dashes in copy | They mark year and page ranges (2020–2021, 1081–1137), which is correct typography, not dashes in prose |
| 58 | Too many words on one screen; a long hero bio | An academic site is a long document; the words are Reza's |
| 44c, 78 | Short title bands on inner pages; small section headings | Compact page heads were Reza's request |
| 49b | Paper titles wrap to several lines on phones | Titles are shown in full |
| 48 (inline) | Badge colours written inline | They come from `data/research.yml`, one colour per ranking |
| 26a on `circle.hit` | "Nothing shows keyboard focus" on the map | A false positive: a focused city circle gets a 2.5 px Blue 80 ring and its card opens (checked by screenshot, 27 December 2026); the linter only looks for CSS outlines and box-shadow rings |

## Audit of 25 December 2026

Unslop's verdict: no slop. Nothing from its list of tells was on the site
(no gradients, glows, emoji, tracked capitals or hype words), so the run was
limited to small refinements.

Hallmark (polish depth) on the served pages, before and after:

- Skip link: it was parked 9,999 px to the left of the screen, which the
  linter counts as content running off a phone screen. It now waits just above
  the top edge and slides into view when the Tab key reaches it.
- `overflow-x: clip` on both `html` and `body` (was `hidden` on `body` only).
- Line breaking: headings and paper titles use `text-wrap: balance`, so a
  title no longer ends with one stranded word; paragraphs use
  `text-wrap: pretty`; author names never break across lines.
- Card titles: line height 1.3 (was 1.28).
- Map tooltip: a smaller, softer shadow under its hairline border.
- A small press state on the card arrows.
- Every colour now comes from a named token at the top of the stylesheet,
  including the map colours, so a palette change happens in one place
  (this is how the IBM Carbon palette went in on 27 December 2026).
  Screenshots before and after this step were compared pixel by pixel and
  matched.
- The icon sprite is hidden from screen readers.
- Caption under the cards lost its full stop ("Card images made with Google
  Gemini").

Result: the first run reported 77 failures, but most came from linting the
files on disk (see above) or from the decisions in the table. On the served
pages the real failures were the skip link (four pages) and the map false
positive; after the polish only the false positive remains. Hallmark's own
check confirmed that all 47 links and 40 headings were kept.
