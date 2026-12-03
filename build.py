#!/usr/bin/env python3
"""Génère le site de lecture (index.html à la racine + dossier lire/) à partir de roman/.

Utilisation :
    pip install markdown
    python3 build.py

Le site obtenu est statique : il se publie tel quel avec GitHub Pages
(Settings > Pages > Deploy from a branch > main > / (root)).
Seuls roman/prelude et roman/tome* sont lus par le générateur.
"""
import html
import re
import shutil
from pathlib import Path

import markdown

ROOT = Path(__file__).parent
SRC = ROOT / "roman"
OUT = ROOT / "lire"
INDEX = ROOT / "index.html"

SITE_TITLE = "Le Socle"
SITE_SUBTITLE = "Roman de science-fiction en quatre tomes"

TOMES = [
    ("tome1", "Tome I", "L'Espoir"),
    ("tome2", "Tome II", "L'Écart"),
    ("tome3", "Tome III", "Le Point de non-retour"),
    ("tome4", "Tome IV", "Le Consentement"),
]

CSS = """
:root{--bg:#faf8f4;--fg:#1d1b18;--muted:#6f6a62;--accent:#8a3b2b;--quote-bg:#efebe3;--rule:#d8d2c6}
@media (prefers-color-scheme:dark){:root{--bg:#16181b;--fg:#e6e2da;--muted:#9a958b;--accent:#d98a73;--quote-bg:#202328;--rule:#33373d}}
*{box-sizing:border-box}
html{font-size:18px}
body{margin:0;background:var(--bg);color:var(--fg);font-family:Georgia,"Iowan Old Style","Palatino Linotype",serif;line-height:1.75}
a{color:var(--accent);text-decoration:none}
a:hover{text-decoration:underline}
main{max-width:40rem;margin:0 auto;padding:2rem 1rem 4rem}
header.site{max-width:40rem;margin:0 auto;padding:1.2rem 1rem 0;font-size:.85rem;color:var(--muted);display:flex;justify-content:space-between;gap:1rem}
h1,h2,h3{line-height:1.25;font-weight:600}
h1{font-size:2rem;margin:2rem 0 1rem;letter-spacing:.02em}
h2{font-size:1.15rem;margin:2rem 0 .5rem;color:var(--muted);text-transform:uppercase;letter-spacing:.12em;font-weight:500}
h3{font-size:1.6rem;margin:2.5rem 0 1.5rem}
p{margin:0 0 1rem}
hr{border:0;border-top:1px solid var(--rule);margin:2.2rem auto;width:30%}
blockquote{margin:1.5rem 0;padding:.9rem 1.1rem;background:var(--quote-bg);border-left:3px solid var(--accent);font-family:"SFMono-Regular",Consolas,"Liberation Mono",monospace;font-size:.82rem;line-height:1.6;overflow-x:auto}
blockquote p{margin:0 0 .6rem}
blockquote p:last-child{margin:0}
table{border-collapse:collapse;margin:.8rem 0;width:100%;font-size:.82rem}
th,td{border-bottom:1px solid var(--rule);padding:.3rem .5rem;text-align:left;vertical-align:top}
nav.pager{display:flex;justify-content:space-between;gap:1rem;margin:2.5rem 0 0;padding-top:1rem;border-top:1px solid var(--rule);font-size:.9rem}
nav.pager span.spacer{flex:1}
nav.pager a.next{text-align:right}
.cover{text-align:center;margin:3rem 0 2.5rem}
.cover h1{font-size:2.8rem;margin:0 0 .4rem;letter-spacing:.18em;text-transform:uppercase}
.cover p{color:var(--muted);font-style:italic}
.synopsis{margin:0 0 2.5rem;padding:1.2rem 1.4rem;border-left:3px solid var(--rule)}
.synopsis h2{margin-top:0}
ul.toc{list-style:none;padding:0;margin:0 0 1.5rem}
ul.toc li{padding:.35rem 0;border-bottom:1px dotted var(--rule)}
ul.toc li span.n{color:var(--muted);display:inline-block;width:2.4rem;font-size:.85rem}
.soon{color:var(--muted);font-style:italic}
footer{max-width:40rem;margin:0 auto;padding:0 1rem 3rem;color:var(--muted);font-size:.8rem}
"""


def read_title(md_text, fallback):
    """Titre d'une page : premier '###', sinon premier '#'."""
    for pat in (r"^###\s+(.+)$", r"^#\s+(.+)$"):
        m = re.search(pat, md_text, re.M)
        if m:
            return m.group(1).strip()
    return fallback


def page(title, body, prev=None, nxt=None, depth_home="index.html", top_pager=True):
    def link(item, cls):
        if not item:
            return '<span class="spacer"></span>'
        href, label = item
        arrow = ("← " if cls == "prev" else "") + html.escape(label) + (" →" if cls == "next" else "")
        return f'<a class="{cls}" href="{href}">{arrow}</a>'

    pager = f'<nav class="pager">{link(prev, "prev")}{link(nxt, "next")}</nav>'
    return f"""<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)} — {SITE_TITLE}</title>
<style>{CSS}</style>
</head>
<body>
<header class="site"><a href="{depth_home}">{SITE_TITLE}</a><span>{SITE_SUBTITLE}</span></header>
<main>
{pager if (top_pager and (prev or nxt)) else ""}
{body}
{pager if (prev or nxt) else ""}
</main>
<footer>Œuvre de fiction en cours d'écriture. Tous droits réservés.</footer>
</body>
</html>
"""


def collect():
    """Liste ordonnée des pages : (slug, titre, chemin source, groupe)."""
    pages = []
    prelude = SRC / "prelude" / "prelude.md"
    if prelude.exists():
        pages.append(("prelude", "Prélude", prelude, None))
    for folder, label, name in TOMES:
        d = SRC / folder
        if not d.exists():
            continue
        for f in sorted(d.glob("ch*.md")):
            num = re.search(r"ch(\d+)", f.stem).group(1)
            pages.append((f"{folder}-ch{num}", None, f, folder))
    return pages


def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir()
    (ROOT / ".nojekyll").write_text("")

    md = markdown.Markdown(extensions=["tables", "nl2br"], output_format="html5")
    pages = collect()

    # Titres
    titled = []
    for slug, title, path, group in pages:
        text = path.read_text(encoding="utf-8")
        titled.append((slug, title or read_title(text, slug), path, group, text))

    # Pages
    for i, (slug, title, path, group, text) in enumerate(titled):
        prev = (f"{titled[i-1][0]}.html", titled[i-1][1]) if i > 0 else None
        nxt = (f"{titled[i+1][0]}.html", titled[i+1][1]) if i + 1 < len(titled) else None
        md.reset()
        body = md.convert(text)
        (OUT / f"{slug}.html").write_text(page(title, body, prev, nxt, depth_home="../index.html"), encoding="utf-8")

    # Sommaire
    toc = ['<div class="cover"><h1>Le Socle</h1><p>Roman de science-fiction en quatre tomes</p></div>']
    syn = ROOT / "notes" / "synopsis.md"
    if syn.exists():
        md.reset()
        toc.append('<div class="synopsis">' + md.convert(syn.read_text(encoding="utf-8")) + '</div>')
    if titled and titled[0][0] == "prelude":
        toc.append('<ul class="toc"><li><a href="lire/prelude.html">Prélude</a></li></ul>')
    for folder, label, name in TOMES:
        items = [t for t in titled if t[3] == folder]
        toc.append(f"<h2>{label} — {html.escape(name)}</h2>")
        if not items:
            toc.append('<p class="soon">À venir.</p>')
            continue
        toc.append('<ul class="toc">')
        for slug, title, _, _, _ in items:
            m = re.match(r"Chapitre\s+(\d+)\s+—\s+(.+)", title)
            if m:
                toc.append(f'<li><span class="n">{m.group(1)}</span><a href="lire/{slug}.html">{html.escape(m.group(2))}</a></li>')
            else:
                toc.append(f'<li><a href="lire/{slug}.html">{html.escape(title)}</a></li>')
        toc.append("</ul>")
    first = titled[0][0] if titled else None
    nxt = (f"lire/{first}.html", "Commencer la lecture") if first else None
    INDEX.write_text(page(SITE_TITLE, "\n".join(toc), None, nxt, top_pager=False), encoding="utf-8")
    print(f"{len(titled)} pages générées dans {OUT} et {INDEX}")


if __name__ == "__main__":
    main()
