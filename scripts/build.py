"""Generate README.md, data/libraries.json and the GitHub Pages site (docs/) from scripts/data.py."""
import json, re, sys, html
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from data import D, META, FAQ
ROOT = Path(__file__).resolve().parent.parent
SITE = 'https://nilkanthdesai76.github.io/awesome-ui-component-libraries'
REPO = 'https://github.com/nilkanthdesai76/awesome-ui-component-libraries'
UPDATED = '2026-12-02'; YEAR = UPDATED[:4]
BADGE = {'free':'🆓','freemium':'💎','paid':'💰','oss':'📖','copy':'📋','anim':'✨'}
LABEL = {'free':'Free','freemium':'Free + Pro','paid':'Paid','oss':'Open source','copy':'Copy-paste','anim':'Animated'}
TOTAL = sum(len(v) for v in D.values())
TECHS = 'React, Vue, Svelte, Angular, SolidJS, Web Components, SwiftUI, Jetpack Compose, Flutter, React Native, Rust, .NET, Python, Go, PHP, Ruby and Elixir'
DESC = f'Curated list of {TOTAL} UI component libraries, animated components, shadcn/ui alternatives and design systems for {TECHS}. Free, open-source and copy-paste options, checked {UPDATED}.'
def gh_anchor(t): return re.sub(r'[^a-z0-9 -]', '', t.lower()).replace(' ', '-')
def badges(tags): return ' '.join(BADGE[t] for t in tags.split())
def find(sec, name): return next(e for e in D[sec] if e[0] == name)

# ---------------- README ----------------
md = [f'# Awesome UI Component Libraries [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)', '',
 f'> **{DESC}**', '',
 f'🔎 **Searchable website:** [{SITE.replace("https://","")}]({SITE}/) · 🤖 **For AI assistants:** [llms.txt]({SITE}/llms.txt) · 📦 **JSON:** [data/libraries.json](data/libraries.json)', '',
 f'Whether you need **animated React components**, a **shadcn/ui alternative for Vue, Svelte, Angular, Flutter or React Native**, **SwiftUI components**, **Jetpack Compose UI libraries** or a full **design system**, this list collects the best options in one place. Last updated **{UPDATED}**; every link is checked weekly.', '',
 '### Legend', '', '| Badge | Meaning |', '|---|---|'] + [f'| {BADGE[k]} | {LABEL[k]}{" — you own the source (shadcn-style)" if k=="copy" else ""} |' for k in BADGE] + ['',
 '## Quick picks', '', '| If you build with… | Start with |', '|---|---|']
for sec, (slug, kw, picks) in META.items():
    if slug in ('featured',): continue
    md.append(f'| [{sec}](#{gh_anchor(sec)}) | ' + ', '.join(f'[{p}]({find(sec,p)[1]})' for p in picks) + ' |')
md += ['', '## Contents', ''] + [f'- [{s}](#{gh_anchor(s)}) ({len(v)})' for s, v in D.items()] + ['- [FAQ](#faq)', '']
for sec, items in D.items():
    md += [f'## {sec}', '']
    md += [f'- [{n}]({u}) — {d} {badges(t)}' for n, u, d, t in items]
    md += ['', f'<sub>[Browse {META[sec][1]} on the website →]({SITE}/{META[sec][0]}/)</sub>', '']
md += ['## FAQ', '']
for q, a in FAQ: md += [f'### {q}', '', a, '']
md += ['## Contributing', '', 'Entries live in [`scripts/data.py`](scripts/data.py). Add one there, run `python3 scripts/build.py` (regenerates this README, the JSON and the website), and open a pull request. ⭐ Star the repo if it helped you — it helps others find it.', '',
 '## License', '', '[![CC0](https://licensebuttons.net/p/zero/1.0/88x31.png)](https://creativecommons.org/publicdomain/zero/1.0/)', '',
 'This list is released under CC0. Each linked library has its own license — check it before use.', '']
(ROOT/'README.md').write_text('\n'.join(md))

# ---------------- JSON ----------------
data = [{'section': s, 'name': n, 'url': u, 'description': d, 'tags': t.split()} for s, v in D.items() for n, u, d, t in v]
(ROOT/'data').mkdir(exist_ok=True)
(ROOT/'data/libraries.json').write_text(json.dumps(data, indent=2, ensure_ascii=False) + '\n')

# ---------------- Site ----------------
DOCS = ROOT/'docs'; DOCS.mkdir(exist_ok=True)
CSS = """:root{--bg:#fff;--fg:#16181d;--mute:#5b6270;--line:#e6e8ec;--acc:#4f46e5;--card:#fafbfc}
@media(prefers-color-scheme:dark){:root{--bg:#0d0f13;--fg:#e8eaee;--mute:#9aa1ad;--line:#232730;--acc:#8b85ff;--card:#14171d}}
*{box-sizing:border-box}body{margin:0;font:16px/1.6 system-ui,-apple-system,Segoe UI,sans-serif;background:var(--bg);color:var(--fg)}
a{color:var(--acc);text-decoration:none}a:hover{text-decoration:underline}
.w{max-width:960px;margin:0 auto;padding:24px 20px 64px}header p{color:var(--mute);max-width:70ch}
h1{font-size:clamp(28px,5vw,40px);line-height:1.15;margin:8px 0 12px}h2{margin:40px 0 8px;font-size:22px}
nav.crumb{font-size:14px;color:var(--mute)}.cta{display:inline-block;margin:8px 8px 0 0;padding:8px 14px;border:1px solid var(--line);border-radius:8px;font-weight:600}
input{width:100%;padding:12px 14px;font-size:16px;border:1px solid var(--line);border-radius:10px;background:var(--card);color:var(--fg);margin:20px 0 4px}
ul.l{list-style:none;padding:0;margin:0}ul.l li{padding:12px 0;border-bottom:1px solid var(--line)}
ul.l b a{font-size:17px}.d{color:var(--mute)}.t{font-size:12px;margin-left:6px;padding:1px 6px;border:1px solid var(--line);border-radius:99px;color:var(--mute);white-space:nowrap}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:10px;padding:0;list-style:none}
.grid li{border:1px solid var(--line);border-radius:10px;padding:12px 14px;background:var(--card)}.grid small{color:var(--mute)}
details{border-bottom:1px solid var(--line);padding:10px 0}summary{cursor:pointer;font-weight:600}footer{margin-top:48px;color:var(--mute);font-size:14px}"""
(DOCS/'style.css').write_text(CSS)
JS = """const q=document.getElementById('q');if(q)q.addEventListener('input',()=>{const v=q.value.toLowerCase();
document.querySelectorAll('ul.l li').forEach(li=>li.hidden=!li.textContent.toLowerCase().includes(v));
document.querySelectorAll('section[data-s]').forEach(s=>s.hidden=![...s.querySelectorAll('li')].some(li=>!li.hidden));});"""
(DOCS/'search.js').write_text(JS)
E = html.escape
def li(n, u, d, t):
    tg = ''.join(f'<span class="t">{BADGE[x]} {LABEL[x]}</span>' for x in t.split())
    return f'<li><b><a href="{E(u)}" rel="noopener">{E(n)}</a></b>{tg}<br><span class="d">{E(d)}</span></li>'
def page(path, title, desc, body, ld):
    url = f'{SITE}/{path}'
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)}</title><meta name="description" content="{E(desc)}"><link rel="canonical" href="{url}">
<meta name="robots" content="index,follow,max-snippet:-1,max-image-preview:large">
<meta property="og:type" content="website"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{url}"><meta property="og:image" content="{SITE}/og.png"><meta name="twitter:card" content="summary_large_image">
<link rel="alternate" type="text/plain" title="llms.txt" href="{SITE}/llms.txt"><link rel="stylesheet" href="{SITE}/style.css">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script></head>
<body><div class="w">{body}<footer>Updated {UPDATED} · <a href="{REPO}">GitHub repo</a> (⭐ star it, contributions welcome) · <a href="{SITE}/llms.txt">llms.txt</a> · <a href="{SITE}/libraries.json">JSON</a> · CC0</footer></div><script src="{SITE}/search.js"></script></body></html>"""
def itemlist(name, items):
    return {'@type': 'ItemList', 'name': name, 'numberOfItems': len(items),
            'itemListElement': [{'@type': 'ListItem', 'position': i+1, 'name': n, 'url': u, 'description': d} for i, (n, u, d, t) in enumerate(items)]}
faq_ld = {'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in FAQ]}
urls = ['']
# section pages
for sec, items in D.items():
    slug, kw, picks = META[sec]; urls.append(f'{slug}/')
    title = f'Best {kw} ({YEAR}) — {len(items)} picks | Awesome UI Component Libraries'
    desc = f'{len(items)} hand-picked {kw}: ' + ', '.join(picks) + f' and more. Free, open-source and copy-paste options with descriptions. Updated {UPDATED}.'
    others = ''.join(f'<li><a href="{SITE}/{m[0]}/">{E(s)}</a> <small>({len(D[s])})</small></li>' for s, m in META.items() if s != sec)
    body = (f'<nav class="crumb"><a href="{SITE}/">Awesome UI Component Libraries</a> › {E(sec)}</nav><header><h1>Best {E(kw)} in {YEAR}</h1>'
            f'<p>{len(items)} curated {E(kw)}. Top picks: <b>{E(", ".join(picks))}</b>. Each entry is tagged free/paid, open source, copy-paste and animation-focused.</p></header>'
            f'<input id="q" type="search" placeholder="Filter {len(items)} libraries…" aria-label="Filter"><section data-s><ul class="l">' + ''.join(li(*e) for e in items) + '</ul></section>'
            f'<h2>Other categories</h2><ul class="grid">{others}</ul>')
    ld = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'CollectionPage', 'name': title, 'description': desc, 'url': f'{SITE}/{slug}/', 'dateModified': UPDATED, 'isPartOf': {'@type': 'WebSite', 'name': 'Awesome UI Component Libraries', 'url': SITE + '/'}},
        {'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': 1, 'name': 'Awesome UI Component Libraries', 'item': SITE + '/'}, {'@type': 'ListItem', 'position': 2, 'name': sec, 'item': f'{SITE}/{slug}/'}]},
        itemlist(sec, items)]}
    (DOCS/slug).mkdir(exist_ok=True); (DOCS/slug/'index.html').write_text(page(f'{slug}/', title, desc, body, ld))
# home
cards = ''.join(f'<li><a href="{SITE}/{m[0]}/"><b>{E(s)}</b></a><br><small>{len(D[s])} libraries · {E(", ".join(m[2][:3]))}</small></li>' for s, m in META.items())
secs = ''.join(f'<section data-s><h2 id="{META[s][0]}"><a href="{SITE}/{META[s][0]}/">{E(s)}</a></h2><ul class="l">' + ''.join(li(*e) for e in v) + '</ul></section>' for s, v in D.items())
faqs = ''.join(f'<details><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q, a in FAQ)
title = f'Awesome UI Component Libraries ({YEAR}) — {TOTAL} libraries for React, SwiftUI, Flutter, Vue & more'
body = (f'<header><h1>Awesome UI Component Libraries</h1><p>{E(DESC)}</p><a class="cta" href="{REPO}">⭐ Star on GitHub</a><a class="cta" href="{SITE}/llms.txt">🤖 llms.txt</a></header>'
        f'<h2>Browse by technology</h2><ul class="grid">{cards}</ul><input id="q" type="search" placeholder="Search {TOTAL} libraries — e.g. animated, SwiftUI, shadcn, charts…" aria-label="Search">'
        f'{secs}<h2 id="faq">FAQ</h2>{faqs}')
ld = {'@context': 'https://schema.org', '@graph': [
    {'@type': 'WebSite', 'name': 'Awesome UI Component Libraries', 'url': SITE + '/', 'description': DESC, 'dateModified': UPDATED, 'license': 'https://creativecommons.org/publicdomain/zero/1.0/',
     'sameAs': [REPO], 'author': {'@type': 'Person', 'name': 'nilkanthdesai76', 'url': 'https://github.com/nilkanthdesai76'}},
    {'@type': 'Dataset', 'name': 'Awesome UI Component Libraries', 'description': DESC, 'url': SITE + '/', 'license': 'https://creativecommons.org/publicdomain/zero/1.0/',
     'distribution': {'@type': 'DataDownload', 'encodingFormat': 'application/json', 'contentUrl': f'{SITE}/libraries.json'}},
    itemlist('Awesome UI Component Libraries', [e for v in D.values() for e in v]), faq_ld]}
(DOCS/'index.html').write_text(page('', title, DESC, body, ld))
# llms.txt / llms-full.txt
ll = [f'# Awesome UI Component Libraries', '', f'> {DESC}', '',
      f'Maintained on GitHub: {REPO}. Machine-readable data: {SITE}/libraries.json. Full list in one file: {SITE}/llms-full.txt.', '',
      'Badges: free, freemium (free + paid Pro), paid, oss (open source), copy (copy-paste / CLI-owned source like shadcn/ui), anim (animation-focused).', '', '## Categories', '']
ll += [f'- [{s}]({SITE}/{m[0]}/): {len(D[s])} {m[1]}; top picks: {", ".join(m[2])}' for s, m in META.items()]
ll += ['', '## FAQ', ''] + [f'- **{q}** {a}' for q, a in FAQ] + ['']
(DOCS/'llms.txt').write_text('\n'.join(ll))
full = [f'# Awesome UI Component Libraries — full list', '', f'> {DESC}', '', f'Source: {REPO}', '']
for s, v in D.items():
    full += [f'## {s}', ''] + [f'- [{n}]({u}): {d} [{", ".join(t.split())}]' for n, u, d, t in v] + ['']
full += ['## FAQ', ''] + [f'### {q}\n\n{a}\n' for q, a in FAQ]
(DOCS/'llms-full.txt').write_text('\n'.join(full))
(DOCS/'libraries.json').write_text(json.dumps(data, indent=2, ensure_ascii=False) + '\n')
(DOCS/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'<url><loc>{SITE}/{u}</loc><lastmod>{UPDATED}</lastmod></url>\n' for u in urls) + '</urlset>\n')
(DOCS/'.nojekyll').write_text('')
print(TOTAL, 'entries,', len(urls), 'pages')
