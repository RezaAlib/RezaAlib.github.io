"""Build a preview of the site as it stands in docs/, with the four pages as views and a preview bar
with the four pages as views and a preview bar. Usage: python3 preview.py OUTDIR"""
import html, shutil, sys
from pathlib import Path
import make

out = Path(sys.argv[1])
if out.exists():
    shutil.rmtree(out)
(out / 'css').mkdir(parents=True); (out / 'js').mkdir()
S = make.SITE
shutil.copytree(S / 'fonts', out / 'fonts', ignore=shutil.ignore_patterns('*.txt'))
shutil.copytree(S / 'img', out / 'img', ignore=shutil.ignore_patterns('og-card.png'))
shutil.copy(S / 'css/site.css', out / 'css/site.css')
for f in ('cards.js', 'wmap.js'):
    shutil.copy(S / 'js' / f, out / 'js' / f)
H = make.HERE / 'common'
shutil.copy(H / 'preview.css', out / 'css/preview.css')
shutil.copy(H / 'idea-base.js', out / 'js/idea-base.js')
sprite, views = make.views_html()
title = 'Website preview: outlined frames'
search = ('A preview of an academic personal website with four pages (home, research, teaching, service) in which each '
          'section sits inside a thin blue outlined frame with its heading on the top edge. Round portrait, IBM Carbon '
          'blue and cool grey palette, a world map of coauthors. Dates sit in small blue tags.')
desc = ('New wording in your academic voice for the opening statement, a shorter Research section in four paragraphs (three streams, then methods), Papers in Progress (Research page) and Background; '
        'organization names removed from Background; 2023 AOM proceedings title matched to its DOI record. Nothing here is live yet.')
bar = ('<aside class="idea-bar" aria-label="About this preview"><div class="idea-in">'
       '<p class="idea-name"><b>Preview before publishing</b> Text in your academic voice</p>'
       f'<p class="idea-desc">{html.escape(desc)}</p>'
       '</div></aside>')
doc = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="claude:search" content="{html.escape(search)}">
<link rel="preload" href="fonts/literata-latin-standard-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="css/site.css">
<link rel="stylesheet" href="css/preview.css">
</head>
<body class="preview">
{sprite}
{bar}
{views}
<script src="js/idea-base.js"></script>
<script src="js/cards.js" defer></script>
<script src="js/wmap.js" defer></script>
</body>
</html>
"""
(out / 'index.html').write_text(doc)
print(out)
