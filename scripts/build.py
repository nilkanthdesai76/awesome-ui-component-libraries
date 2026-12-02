"""Generate README.md, data/libraries.json and the GitHub Pages site (docs/) from scripts/data.py."""
import json, re, sys, html
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from data import D, META, FAQ
ROOT = Path(__file__).resolve().parent.parent
SITE = 'https://nilkanthdesai76.github.io/awesome-ui-component-libraries'
REPO = 'https://github.com/nilkanthdesai76/awesome-ui-component-libraries'
# Paste the content="..." values from Google Search Console / Bing Webmaster Tools here, then rebuild.
VERIFY = {'google-site-verification': '', 'msvalidate.01': ''}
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
SHORT = {'featured':'Featured','react-animated':'Animated React','shadcn-ui':'shadcn/ui','react':'React','headless':'Headless',
 'blocks':'Blocks','tailwind-css':'Tailwind & CSS','vue':'Vue','svelte':'Svelte','angular':'Angular','solidjs':'Solid',
 'web-components':'Web Components','swiftui':'SwiftUI','jetpack-compose':'Compose','flutter':'Flutter','react-native':'React Native',
 'rust':'Rust','dotnet':'.NET','python':'Python','server-rendered':'Go, PHP, Ruby, Elixir','ai-chat':'AI chat','charts':'Charts & tables',
 'editors':'Editors','retro-css':'Retro CSS','animation':'Motion engines','icons':'Icons','inspiration':'Inspiration'}
FILTERS = [('free','Free'),('oss','Open source'),('copy','Copy-paste'),('anim','Animated')]
CSS = """@import url('https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wdth,wght@12..96,75..100,400..800&family=Hanken+Grotesk:wght@400;500;600&display=swap');
:root{--paper:#ECEEF4;--ink:#15173A;--mute:#5A5F7D;--line:#CDD1E0;--signal:#5434F0;--mint:#0E9F7E;--raise:#F7F8FB;
--disp:'Bricolage Grotesque',system-ui,sans-serif;--body:'Hanken Grotesk',system-ui,sans-serif}
@media(prefers-color-scheme:dark){:root{--paper:#121430;--ink:#E6E8F5;--mute:#9DA2C2;--line:#2C2F55;--signal:#9C8BFF;--mint:#45D1AE;--raise:#191C3D}}
*{box-sizing:border-box}html{scroll-padding-top:96px}
body{margin:0;background:var(--paper);color:var(--ink);font:400 17px/1.55 var(--body);-webkit-font-smoothing:antialiased}
a{color:inherit}:focus-visible{outline:3px solid var(--signal);outline-offset:2px;border-radius:4px}
.w{max-width:1180px;margin:0 auto;padding:0 28px}
.top{display:flex;justify-content:space-between;align-items:center;padding:22px 0;font-weight:600}
.top a{text-decoration:none}.top nav a{margin-left:22px;color:var(--mute)}.top nav a:hover{color:var(--ink)}
.mark{font:700 19px var(--disp);letter-spacing:-.01em}
.hero{padding:56px 0 20px}
.hero h1{font:800 clamp(40px,7vw,88px)/.98 var(--disp);font-variation-settings:'wdth' 80;letter-spacing:-.025em;margin:0;max-width:13ch}
.hero p{max-width:60ch;color:var(--mute);font-size:19px;margin:22px 0 0}
.index{margin:44px 0 8px;font:700 clamp(26px,3.6vw,44px)/1.22 var(--disp);font-variation-settings:'wdth' 88;letter-spacing:-.015em}
.index a{text-decoration:none;color:var(--ink);margin-right:.32em;white-space:nowrap;border-radius:6px;transition:color .15s}
.index a sup{font:600 .38em var(--body);color:var(--mute);margin-left:.12em;vertical-align:.95em}
.index a:hover{color:var(--signal)}.index a[aria-current="true"]{color:var(--signal);text-decoration:underline;text-decoration-thickness:.08em;text-underline-offset:.12em}
.index.dim a:not([aria-current="true"]){color:color-mix(in srgb,var(--ink) 38%,transparent)}
.bar{position:sticky;top:0;z-index:5;background:color-mix(in srgb,var(--paper) 92%,transparent);backdrop-filter:blur(8px);border-bottom:1px solid var(--line);margin-top:28px}
.bar .w{display:flex;gap:10px;align-items:center;flex-wrap:wrap;padding-top:12px;padding-bottom:12px}
.bar input{flex:1 1 260px;min-width:0;font:500 17px var(--body);padding:11px 14px;border:1.5px solid var(--line);border-radius:10px;background:var(--raise);color:var(--ink)}
.bar input:focus{border-color:var(--signal);outline:none}
.chip{font:600 15px var(--body);padding:9px 14px;border-radius:999px;border:1.5px solid var(--line);background:transparent;color:var(--ink);cursor:pointer}
.chip[aria-pressed="true"]{background:var(--ink);color:var(--paper);border-color:var(--ink)}
.count{margin-left:auto;font:600 15px var(--body);color:var(--mute);white-space:nowrap}
.sec{display:grid;grid-template-columns:260px 1fr;gap:36px;padding:44px 0;border-bottom:1px solid var(--line)}
.sec>header{position:sticky;top:96px;align-self:start}
.sec h2{font:750 26px/1.1 var(--disp);font-variation-settings:'wdth' 85;margin:0 0 10px;letter-spacing:-.01em}
.sec h2 a{text-decoration:none}.sec h2 a:hover{color:var(--signal)}
.sec header p{margin:0;color:var(--mute);font-size:15px}
.rows{list-style:none;margin:0;padding:0}
.rows li{display:grid;grid-template-columns:minmax(170px,230px) 1fr;gap:4px 24px;padding:14px 0;border-top:1px solid var(--line)}
.rows li:first-child{border-top:0;padding-top:0}
.nm a{font:650 18px/1.3 var(--disp);text-decoration:none}.nm a:hover{color:var(--signal);text-decoration:underline}
.nm small{display:block;color:var(--mute);font-size:13px;margin-top:2px;overflow-wrap:anywhere}
.ds{margin:0;max-width:68ch}.tg{grid-column:2;display:flex;gap:6px;flex-wrap:wrap;margin-top:6px}
.tg span{font:600 12.5px var(--body);padding:2px 9px;border-radius:999px;background:var(--raise);border:1px solid var(--line);color:var(--mute)}
.tg .oss{color:var(--mint);border-color:color-mix(in srgb,var(--mint) 45%,transparent)}
.tg .copy{color:var(--signal);border-color:color-mix(in srgb,var(--signal) 45%,transparent)}
.empty{padding:60px 0;font-size:19px;color:var(--mute)}.empty button{font:inherit;color:var(--signal);background:none;border:0;text-decoration:underline;cursor:pointer;padding:0}
.faq{padding:56px 0}.faq h2{font:800 40px var(--disp);font-variation-settings:'wdth' 80;margin:0 0 16px}
.faq details{border-top:1px solid var(--line);padding:16px 0;max-width:780px}.faq summary{cursor:pointer;font:650 19px var(--disp)}
.faq p{color:var(--mute);margin:10px 0 0}
.crumb{font-size:15px;color:var(--mute);margin-top:30px}.crumb a{color:var(--mute)}
footer{padding:36px 0 60px;color:var(--mute);font-size:15px}footer a{color:var(--ink)}footer p{margin:4px 0}
[hidden]{display:none!important}
@media(max-width:820px){.sec{grid-template-columns:1fr;gap:16px}.sec>header{position:static}.rows li{grid-template-columns:1fr}.tg{grid-column:1}.count{margin-left:0;width:100%}}
@media(prefers-reduced-motion:reduce){*{transition:none!important}}"""
(DOCS/'style.css').write_text(CSS)
JS = """(()=>{const q=document.getElementById('q'),chips=[...document.querySelectorAll('.chip')],idx=document.querySelector('.index'),
cnt=document.getElementById('count'),empty=document.getElementById('empty'),rows=[...document.querySelectorAll('.rows li')],secs=[...document.querySelectorAll('.sec')];
if(!q)return;let only=null;
function run(){const v=q.value.trim().toLowerCase(),need=chips.filter(c=>c.getAttribute('aria-pressed')==='true').map(c=>c.dataset.f);let n=0;
rows.forEach(li=>{const t=li.dataset.t.split(' ');const ok=(!only||li.closest('.sec').id===only)&&(!v||li.textContent.toLowerCase().includes(v))&&need.every(f=>t.includes(f)||(f==='free'&&t.includes('freemium')));li.hidden=!ok;if(ok)n++;});
secs.forEach(s=>s.hidden=!s.querySelector('.rows li:not([hidden])'));cnt.textContent=n+(n===1?' library':' libraries');empty.hidden=n>0;}
q.addEventListener('input',run);chips.forEach(c=>c.addEventListener('click',()=>{c.setAttribute('aria-pressed',c.getAttribute('aria-pressed')==='true'?'false':'true');run();}));
if(idx&&idx.dataset.home){idx.querySelectorAll('a').forEach(a=>a.addEventListener('click',e=>{e.preventDefault();const id=a.dataset.s;only=only===id?null:id;
idx.querySelectorAll('a').forEach(x=>x.setAttribute('aria-current',String(x.dataset.s===only)));idx.classList.toggle('dim',!!only);run();
document.querySelector('.bar').scrollIntoView({behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth'});}));}
document.getElementById('reset')?.addEventListener('click',()=>{q.value='';only=null;chips.forEach(c=>c.setAttribute('aria-pressed','false'));
idx?.querySelectorAll('a').forEach(x=>x.setAttribute('aria-current','false'));idx?.classList.remove('dim');run();q.focus();});run();})();"""
(DOCS/'search.js').write_text(JS)
E = html.escape
from urllib.parse import urlparse
def dom(u):
    p = urlparse(u); h = p.netloc.replace('www.', '')
    return h + (p.path.rstrip('/') if h in ('github.com', 'pub.dev') else '')
def li(n, u, d, t):
    tg = ''.join(f'<span class="{x}">{LABEL[x]}</span>' for x in t.split())
    return f'<li data-t="{t}"><div class="nm"><a href="{E(u)}" rel="noopener">{E(n)}</a><small>{E(dom(u))}</small></div><p class="ds">{E(d)}</p><div class="tg">{tg}</div></li>'
def section(sec, items, link=True):
    slug, kw, picks = META[sec]
    h = f'<a href="{SITE}/{slug}/">{E(SHORT[slug])}</a>' if link else E(SHORT[slug])
    return (f'<section class="sec" id="{slug}"><header><h2>{h}</h2><p>{len(items)} libraries. Start with {E(", ".join(picks[:-1]) + " or " + picks[-1] if len(picks)>1 else picks[0])}.</p></header>'
            f'<ul class="rows">' + ''.join(li(*e) for e in items) + '</ul></section>')
def toolbar(n):
    ch = ''.join(f'<button class="chip" type="button" data-f="{k}" aria-pressed="false">{v}</button>' for k, v in FILTERS)
    return (f'<div class="bar"><div class="w"><input id="q" type="search" placeholder="Search by name or what it does" aria-label="Search libraries">{ch}'
            f'<span class="count" id="count" aria-live="polite">{n} libraries</span></div></div>')
EMPTY = '<p class="empty" id="empty" hidden>Nothing matches those filters. <button id="reset" type="button">Clear search and filters</button></p>'
def tech_index(home, current=None):
    a = ''.join(f'<a href="{SITE}/{m[0]}/" data-s="{m[0]}" aria-current="{str(m[0]==current).lower()}">{E(SHORT[m[0]])}<sup>{len(D[s])}</sup></a> ' for s, m in META.items())
    return f'<nav class="index{" dim" if current else ""}" aria-label="Browse by technology"{" data-home=\"1\"" if home else ""}>{a}</nav>'
def page(path, title, desc, body, ld):
    url = f'{SITE}/{path}'
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)}</title><meta name="description" content="{E(desc)}"><link rel="canonical" href="{url}">
<meta name="robots" content="index,follow,max-snippet:-1,max-image-preview:large">{''.join(f'<meta name="{k}" content="{E(v)}">' for k, v in VERIFY.items() if v)}<meta name="theme-color" content="#ECEEF4">
<meta property="og:type" content="website"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{url}"><meta property="og:image" content="{SITE}/og.png"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'><rect width='32' height='32' rx='8' fill='%2315173A'/><rect x='7' y='9' width='18' height='4' rx='2' fill='%239C8BFF'/><rect x='7' y='16' width='12' height='4' rx='2' fill='%23ECEEF4'/></svg>">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="alternate" type="text/plain" title="llms.txt" href="{SITE}/llms.txt"><link rel="stylesheet" href="{SITE}/style.css">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script></head>
<body><div class="w"><div class="top"><a class="mark" href="{SITE}/">Awesome UI Component Libraries</a><nav><a href="{REPO}">GitHub</a><a href="{SITE}/llms.txt">llms.txt</a></nav></div></div>
{body}
<footer><div class="w"><p>Every link was checked on {UPDATED} and is re-checked weekly. The list is free to reuse under CC0.</p>
<p>Missing a library? <a href="{REPO}">Add it on GitHub</a>, or star the repo so more people find it. Data for tools and agents: <a href="{SITE}/libraries.json">libraries.json</a>, <a href="{SITE}/llms-full.txt">llms-full.txt</a>.</p></div></footer>
<script src="{SITE}/search.js"></script></body></html>"""
def itemlist(name, items):
    return {'@type': 'ItemList', 'name': name, 'numberOfItems': len(items),
            'itemListElement': [{'@type': 'ListItem', 'position': i+1, 'name': n, 'url': u, 'description': d} for i, (n, u, d, t) in enumerate(items)]}
faq_ld = {'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in FAQ]}
urls = ['']
for sec, items in D.items():
    slug, kw, picks = META[sec]; urls.append(f'{slug}/')
    title = f'Best {kw} ({YEAR}): {len(items)} picks | Awesome UI Component Libraries'
    desc = f'{len(items)} hand-picked {kw}: ' + ', '.join(picks) + f' and more. Free, open-source and copy-paste options with descriptions. Updated {UPDATED}.'
    body = (f'<main><div class="w"><p class="crumb"><a href="{SITE}/">All libraries</a> / {E(SHORT[slug])}</p>'
            f'<div class="hero" style="padding-top:20px"><h1>Best {E(kw)} in {YEAR}</h1><p>{len(items)} picks, each tagged by price, license, and whether you copy the source or install a package. If you only try one, start with {E(picks[0])}.</p></div>'
            f'{tech_index(False, slug)}</div>{toolbar(len(items))}<div class="w">{section(sec, items, link=False)}{EMPTY}</div></main>')
    ld = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'CollectionPage', 'name': title, 'description': desc, 'url': f'{SITE}/{slug}/', 'dateModified': UPDATED, 'isPartOf': {'@type': 'WebSite', 'name': 'Awesome UI Component Libraries', 'url': SITE + '/'}},
        {'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': 1, 'name': 'Awesome UI Component Libraries', 'item': SITE + '/'}, {'@type': 'ListItem', 'position': 2, 'name': sec, 'item': f'{SITE}/{slug}/'}]},
        itemlist(sec, items)]}
    (DOCS/slug).mkdir(exist_ok=True); (DOCS/slug/'index.html').write_text(page(f'{slug}/', title, desc, body, ld))
faqs = ''.join(f'<details><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q, a in FAQ)
title = f'Awesome UI Component Libraries ({YEAR}): {TOTAL} libraries for React, SwiftUI, Flutter, Vue and more'
body = (f'<main><div class="w"><div class="hero"><h1>{TOTAL} UI component libraries, sorted by what you build with</h1>'
        f'<p>Animated React components, shadcn/ui ports for every framework, SwiftUI and Compose kits, design systems and more. Pick your stack below, then narrow it down.</p></div>'
        f'{tech_index(True)}</div>{toolbar(TOTAL)}<div class="w">' + ''.join(section(s, v) for s, v in D.items()) + EMPTY +
        f'<div class="faq"><h2>Questions people ask</h2>{faqs}</div></div></main>')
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
