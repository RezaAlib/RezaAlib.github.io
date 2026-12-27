"""Build one artifact folder per section-design idea from the built site in docs/.

Each idea folder holds a single index.html with the four pages as views (home, research,
teaching, service) switched by the URL hash, plus the site's CSS, fonts, images and scripts,
a shared idea-base.css/js (circle portrait, idea bar, hash routing) and the idea's own CSS/JS.

Usage: python3 make.py            # all ideas
       python3 make.py 3 7        # only ideas 3 and 7
"""
import html, json, re, shutil, sys
from pathlib import Path

SITE = Path(__file__).resolve().parents[2] / "docs"
HERE = Path(__file__).parent
OUT = HERE / 'out'
IDEAS = json.loads((HERE / 'ideas.json').read_text())
VIEWS = [('home', 'index.html'), ('research', 'research/index.html'),
         ('teaching', 'teaching/index.html'), ('service', 'service/index.html')]
CV = 'https://ralibakhshi.com/files/Reza-Alibakhshi-CV.pdf'


def body_of(page):
    h = (SITE / page).read_text()
    cls = re.search(r'<body class="([^"]*)"', h).group(1)
    b = h[h.index('>', h.index('<body')) + 1:h.index('</body>')]
    return cls, b


def views_html():
    seen, parts, sprite = set(), [], ''
    for name, page in VIEWS:
        cls, b = body_of(page)
        m = re.search(r'<svg xmlns="http://www.w3.org/2000/svg" style="display:none".*?</svg>', b, re.S)
        if m:
            sprite = sprite or m.group(0)
            b = b.replace(m.group(0), '')
        b = re.sub(r'<script\b.*?</script>', '', b, flags=re.S)
        # ids that clash with an earlier page get a suffix, with every reference to them
        ids = re.findall(r'\sid="([^"]+)"', b)
        for i in ids:
            if i in seen or i == 'main':
                new = f'{i}--{name}'
                b = re.sub(rf'(\sid="){re.escape(i)}"', rf'\g<1>{new}"', b)
                b = re.sub(rf'(aria-labelledby="){re.escape(i)}"', rf'\g<1>{new}"', b)
                b = re.sub(rf'(href="#){re.escape(i)}"', rf'\g<1>{new}"', b)
            else:
                seen.add(i)
        # links and files
        b = b.replace('href="/files/Reza-Alibakhshi-CV.pdf"', f'href="{CV}"')
        b = re.sub(r'href="/(research|teaching|service)/(#[^"]*)?"', r'href="#\1"', b)
        b = b.replace('href="/"', 'href="#home"')
        b = re.sub(r'(src|srcset)="/', r'\1="', b)
        b = re.sub(r'(,\s*)/img/', r'\1img/', b)
        hidden = '' if name == 'home' else ' hidden'
        parts.append(f'<div class="view {cls} v-{name}" id="v-{name}" data-view="{name}"{hidden}>\n{b}\n</div>')
    return sprite, '\n'.join(parts)


def build(idea):
    n, slug = idea['n'], idea['slug']
    d = OUT / f'{n:02d}-{slug}'
    if d.exists():
        shutil.rmtree(d)
    (d / 'css').mkdir(parents=True)
    (d / 'js').mkdir()
    shutil.copytree(SITE / 'fonts', d / 'fonts', ignore=shutil.ignore_patterns('*.txt'))
    shutil.copytree(SITE / 'img', d / 'img', ignore=shutil.ignore_patterns('og-card.png'))
    shutil.copy(SITE / 'css/site.css', d / 'css/site.css')
    shutil.copy(HERE / 'common/idea-base.css', d / 'css/idea-base.css')
    for f in ('cards.js', 'wmap.js'):
        shutil.copy(SITE / 'js' / f, d / 'js' / f)
    shutil.copy(HERE / 'common/idea-base.js', d / 'js/idea-base.js')
    css = HERE / 'ideas' / f'{n:02d}-{slug}.css'
    js = HERE / 'ideas' / f'{n:02d}-{slug}.js'
    shutil.copy(css, d / 'css/idea.css')
    has_js = js.exists()
    if has_js:
        shutil.copy(js, d / 'js/idea.js')
    sprite, views = views_html()
    title = f"Website idea {n}: {idea['name']}"
    search = (f"A preview of an academic personal website with four pages (home, research, teaching, service) "
              f"showing one design idea for separating sections: {idea['name'].lower()}. "
              f"The portrait is a circle and the palette is IBM Carbon blue and cool grey. "
              f"One of twenty alternative section designs.")
    bar = (f'<aside class="idea-bar" aria-label="About this design idea"><div class="idea-in">'
           f'<p class="idea-name"><b>Idea {n} of 20</b> {html.escape(idea["name"])}</p>'
           f'<p class="idea-desc">{html.escape(idea["desc"])}</p>'
           f'<p class="idea-src">Found in {html.escape(idea["src"])}</p>'
           f'</div></aside>')
    doc = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="claude:search" content="{html.escape(search)}">
<link rel="preload" href="fonts/literata-latin-standard-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="css/site.css">
<link rel="stylesheet" href="css/idea-base.css">
<link rel="stylesheet" href="css/idea.css">
</head>
<body class="idea idea-{slug}">
{sprite}
{bar}
{views}
<script src="js/idea-base.js"></script>
<script src="js/cards.js" defer></script>
<script src="js/wmap.js" defer></script>
{'<script src="js/idea.js" defer></script>' if has_js else ''}
</body>
</html>
"""
    (d / 'index.html').write_text(doc)
    return d


if __name__ == '__main__':
    pick = {int(a) for a in sys.argv[1:]}
    for idea in IDEAS:
        if not pick or idea['n'] in pick:
            print(build(idea))
