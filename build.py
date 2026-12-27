#!/usr/bin/env python3
"""Build the static site into ./docs from ./data, ./templates and ./static.

Usage:
    python3 build.py                # build for preview and for GitHub Pages
    python3 build.py --domain www.ralibakhshi.com   # also write the CNAME file

Requires: jinja2, pyyaml.
"""
import argparse
import datetime as dt
import hashlib
import json
import math
import shutil
from pathlib import Path

import yaml
from jinja2 import Environment, FileSystemLoader, select_autoescape

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "docs"


def load(name):
    with open(ROOT / "data" / name, encoding="utf-8") as f:
        return yaml.safe_load(f)


def version_hash():
    h = hashlib.sha1()
    for p in sorted((ROOT / "static").rglob("*")):
        if p.is_file() and p.suffix in {".css", ".js"}:
            h.update(p.read_bytes())
    return h.hexdigest()[:8]


def equal_earth(lon, lat, proj):
    """Project a point the way d3-geo's geoEqualEarth does, with the settings in data/map.json."""
    a1, a2, a3, a4 = 1.340264, -0.081106, 0.000893, 0.003796
    m = math.sqrt(3) / 2
    lam = math.radians(((lon + proj["rotate"] + 180) % 360) - 180)
    phi = math.radians(lat)
    t = math.asin(m * math.sin(phi))
    t2 = t * t
    t6 = t2 * t2 * t2
    x = lam * math.cos(t) / (m * (a1 + 3 * a2 * t2 + t6 * (7 * a3 + 9 * a4 * t2)))
    y = t * (a1 + a2 * t2 + t6 * (a3 + a4 * t2))
    k, (tx, ty) = proj["scale"], proj["translate"]
    return tx + k * x, ty - k * y


def coauthor_map(r):
    """Place coauthors at their cities: one circle per city, its area growing with the number of
    coauthors there, and the names shown when a visitor points to or taps the circle."""
    m = json.loads((ROOT / "data" / "map.json").read_text(encoding="utf-8"))
    proj = m["projection"]
    cx, cy = equal_earth(*m["check"]["lonlat"], proj)
    assert abs(cx - m["check"]["xy"][0]) < 0.5 and abs(cy - m["check"]["xy"][1]) < 0.5, "map projection mismatch"

    projects = [a["authors"] for a in r["journal_articles"]] + [w["authors"] for w in r["in_progress"]]
    places = r["places"]
    groups = {}
    for c in r["coauthors"]:
        joint = sum(1 for authors in projects if c["name"] in authors)
        g = groups.setdefault(c["place"], {"id": c["place"], "people": []})
        g["people"].append({"name": c["name"], "affiliation": c["affiliation"], "short": c["short"], "joint": joint})

    out = []
    for pid, g in groups.items():
        pl = places[pid]
        x, y = equal_earth(pl["lon"], pl["lat"], proj)
        g["people"].sort(key=lambda p: (-p["joint"], p["name"].split()[-1]))
        n = len(g["people"])
        insts = []
        for p in g["people"]:
            if p["short"] not in insts:
                insts.append(p["short"])
        r_dot = 4.5 * math.sqrt(n)   # area, not width, grows with the count
        side = pl.get("label_side", "right")
        dx, dy, anchor = {"right": (r_dot + 7, 5, "start"), "left": (-(r_dot + 8), 16, "end"),
                          "above-left": (-8, -30, "end")}[side]
        out.append({"id": pid, "name": pl["name"], "x": round(x, 1), "y": round(y, 1), "r": round(r_dot, 1),
                    "count": n, "institutions": ", ".join(insts), "people": g["people"],
                    "lx": round(x + dx, 1), "ly": round(y + dy, 1), "anchor": anchor})
    out.sort(key=lambda p: (-p["count"], p["name"]))
    home = next(({"name": v["home"], "city": v["name"], "x": round(equal_earth(v["lon"], v["lat"], proj)[0], 1),
                  "y": round(equal_earth(v["lon"], v["lat"], proj)[1], 1)} for v in places.values() if v.get("home")), None)
    return {"width": m["width"], "height": m["height"], "land": m["land"], "places": out, "home": home}


def person_jsonld(p):
    data = {
        "@context": "https://schema.org",
        "@type": "Person",
        "name": p["name"],
        "givenName": p["given_name"],
        "familyName": p["family_name"],
        "jobTitle": p["position"],
        "worksFor": {"@type": "CollegeOrUniversity", "name": p["institution"],
                     "department": p["department"]},
        "alumniOf": [{"@type": "CollegeOrUniversity", "name": e["school"]} for e in p["education"]],
        "email": "mailto:" + p["email"],
        "url": p["site_url"] + "/",
        "image": p["site_url"] + "/img/reza-alibakhshi-800.jpg",
        "sameAs": [x["url"] for x in p["profiles"]],
        "knowsAbout": ["Information systems", "User-generated content", "Social media platforms",
                       "Platform economics", "Econometrics", "Causal inference"],
    }
    return json.dumps(data, ensure_ascii=False, indent=1).replace("</", "<\\/")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--domain", help="custom domain to write into docs/CNAME")
    args = ap.parse_args()

    p = load("profile.yml")
    r = load("research.yml")
    t = load("teaching_service.yml")

    if OUT.exists():
        shutil.rmtree(OUT)
    shutil.copytree(ROOT / "static", OUT)

    env = Environment(loader=FileSystemLoader(ROOT / "templates"),
                      autoescape=select_autoescape(["html"]),
                      trim_blocks=True, lstrip_blocks=True)
    env.globals.update(me=p["name"])

    nav = [
        {"label": "Research", "href": "/research/"},
        {"label": "Teaching", "href": "/teaching/"},
        {"label": "Service", "href": "/service/"},
        {"label": "CV", "href": p["cv"]},
    ]
    common = {
        "p": p, "r": r, "t": t, "nav": nav, "version": version_hash(),
        "updated": dt.date.today().strftime("%B %Y"),
    }
    short_desc = (f'{p["name"]} is an {p["position"]} at {p["institution"]} in {p["city"]}. '
                  f'He studies user-generated content, emotion dynamics and the economics of '
                  f'social media platforms.')
    pages = [
        ("index.html", "/", "index.html",
         f'{p["name"]}, {p["position"]}, {p["institution"]}', short_desc),
        ("research.html", "/research/", "research/index.html", f'Research | {p["name"]}',
         f'Journal articles, papers in progress, coauthors, proceedings and talks by {p["name"]}.'),
        ("teaching.html", "/teaching/", "teaching/index.html", f'Teaching | {p["name"]}',
         f'Courses taught by {p["name"]} at IE Business School and HEC Paris, with teaching awards.'),
        ("service.html", "/service/", "service/index.html", f'Service | {p["name"]}',
         f'Editorial roles, reviewing and program committee service of {p["name"]}.'),
        ("404.html", "/404.html", "404.html", f'Page not found | {p["name"]}', short_desc),
    ]
    extra = {"jsonld": person_jsonld(p), "wmap": coauthor_map(r)}
    for tpl, path, out, title, desc in pages:
        html = env.get_template(tpl).render(**common, **extra, path=path, page_title=title,
                                            description=desc)
        dest = OUT / out
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(html, encoding="utf-8")

    # The old Google Sites home page lived at /home; send visitors to the new one.
    (OUT / "home").mkdir(exist_ok=True)
    (OUT / "home" / "index.html").write_text(
        '<!doctype html><meta charset="utf-8"><title>Redirecting</title>'
        '<link rel="canonical" href="/"><meta http-equiv="refresh" content="0; url=/">'
        '<p><a href="/">Continue to the home page</a></p>', encoding="utf-8")

    urls = ["/", "/research/", "/teaching/", "/service/"]
    today = dt.date.today().isoformat()
    sitemap = ['<?xml version="1.0" encoding="UTF-8"?>',
               '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    sitemap += [f"  <url><loc>{p['site_url']}{u}</loc><lastmod>{today}</lastmod></url>" for u in urls]
    sitemap.append("</urlset>")
    (OUT / "sitemap.xml").write_text("\n".join(sitemap) + "\n", encoding="utf-8")
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {p['site_url']}/sitemap.xml\n",
                                    encoding="utf-8")
    (OUT / ".nojekyll").write_text("", encoding="utf-8")
    if args.domain:
        (OUT / "CNAME").write_text(args.domain + "\n", encoding="utf-8")
    print(f"Built {len(pages)} pages into {OUT}")


if __name__ == "__main__":
    main()
