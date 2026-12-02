"""Generate README.md and data/libraries.json from scripts/data.py."""
import json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from data import D
ROOT = Path(__file__).resolve().parent.parent
BADGE = {'free':'🆓','freemium':'💎','paid':'💰','oss':'📖','copy':'📋','anim':'✨'}
def slug(t): return re.sub(r'[^a-z0-9 -]','',t.lower()).strip().replace(' ','-')
total = sum(len(v) for v in D.values())
out = ['# Awesome UI Component Libraries', '',
 f'A curated list of **{total} UI component libraries, animated component collections, design systems and UI resources** across every major technology: React, Vue, Svelte, Angular, Solid, Web Components, SwiftUI, Jetpack Compose, Flutter, React Native, Rust, .NET, Python, Go, PHP, Ruby, Elixir, and more.', '',
 'Started from two gems: [Hairline UI](https://hairlineui.com/) (React micro-interactions) and [SwiftPieces](https://swiftpieces.com/) (SwiftUI components). Every link was checked on 2026-12-02.', '',
 '### Legend', '',
 '| Badge | Meaning |', '|---|---|',
 '| 🆓 | Free |', '| 💎 | Free + paid Pro tier |', '| 💰 | Paid |', '| 📖 | Open source |',
 '| 📋 | Copy-paste / CLI — you own the source (shadcn-style) |', '| ✨ | Animation / motion focused |', '',
 '## Contents', '']
for sec, items in D.items():
    out.append(f'- [{sec}](#{slug(sec)}) ({len(items)})')
out.append('')
data = []
for sec, items in D.items():
    out += [f'## {sec}', '']
    for name, url, desc, tags in sorted(items, key=lambda e: 0) if False else items:
        b = ' '.join(BADGE[t] for t in tags.split())
        out.append(f'- [{name}]({url}) — {desc} {b}')
        data.append({'section': sec, 'name': name, 'url': url, 'description': desc, 'tags': tags.split()})
    out.append('')
out += ['## Contributing', '',
 'Entries live in [`scripts/data.py`](scripts/data.py). Add one there, run `python3 scripts/build.py`, and open a PR. '
 'Links are checked weekly by the [link checker workflow](.github/workflows/links.yml).', '',
 '## License', '', '[![CC0](https://licensebuttons.net/p/zero/1.0/88x31.png)](https://creativecommons.org/publicdomain/zero/1.0/)', '',
 'This list is released under CC0. Each linked library has its own license — check it before use.', '']
(ROOT/'README.md').write_text('\n'.join(out))
(ROOT/'data').mkdir(exist_ok=True)
(ROOT/'data/libraries.json').write_text(json.dumps(data, indent=2, ensure_ascii=False) + '\n')
print(total, 'entries in', len(D), 'sections')
