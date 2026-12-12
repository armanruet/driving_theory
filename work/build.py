from pathlib import Path
import base64, html, json, re, sys

WORK = Path(__file__).resolve().parent
ROOT = WORK.parent
sys.path.insert(0, str(WORK))
from svg_diagrams import build_svg_library

def canon(s):
    return re.sub(r'[^a-z0-9]', '', s.lower())

metadata = {}
order = []
for n, line in enumerate((WORK / 'signs.tsv').read_text().splitlines(), 1):
    line = line.strip()
    if not line or line.startswith('#'):
        continue
    parts = line.split('|')
    if len(parts) != 3:
        raise ValueError(f'Line {n}: expected code|title|meaning, got {parts}')
    code, title, meaning = parts
    metadata[canon(code)] = {'code': code, 'title': title, 'meaning': meaning}
    order.append(canon(code))

# Load both WebP crops and vector SVG supplementary panels
art = {}
for p in (WORK / 'sign-crops').glob('*-current-all.webp'):
    art[canon(p.name.split('-current-all.webp')[0])] = ('image/webp', p)
for p in (WORK / 'sign-crops').glob('*-panel.svg'):
    art[canon(p.name.split('-panel.svg')[0])] = ('image/svg+xml', p)

missing_art = [k for k in order if k not in art]
missing_meta = [k for k in art if k not in metadata]
if missing_art or missing_meta:
    print('Missing art:', missing_art)
    print('Missing metadata:', missing_meta)
    raise SystemExit('Atlas verification failed')
if len(order) != len(set(order)):
    raise SystemExit('Duplicate sign metadata')

cards = []
for key in order:
    sign = metadata[key]
    mime, image_path = art[key]
    encoded = base64.b64encode(image_path.read_bytes()).decode('ascii')
    data = f'data:{mime};base64,{encoded}'
    family = sign['code'][0].upper()
    search = ' '.join([sign['code'], sign['title'], sign['meaning']])
    cards.append(f'''<article class="sign-card" data-family="{family}" data-code="{html.escape(sign['code'], quote=True)}" data-title="{html.escape(sign['title'], quote=True)}" data-meaning="{html.escape(sign['meaning'], quote=True)}" data-search="{html.escape(search, quote=True)}">
      <button class="card-star" type="button" aria-label="Save {html.escape(sign['code'], quote=True)}" aria-pressed="false">☆</button>
      <div class="sign-art"><img src="{data}" alt="{html.escape(sign['code'] + ': ' + sign['title'], quote=True)}" width="199" height="199" loading="lazy"></div>
      <div class="sign-meta"><span class="sign-code">{html.escape(sign['code'])}</span><h3>{html.escape(sign['title'])}</h3><p>{html.escape(sign['meaning'])}</p></div><span class="reveal-hint">Tap to reveal &amp; enlarge →</span>
    </article>''')

svg_lib = build_svg_library()
content = (WORK / 'content-part1.html').read_text() + '\n' + (WORK / 'content-part2.html').read_text()
content = content.replace('{{SIGN_CARDS}}', '\n'.join(cards))

def replace_svg(match):
    key = match.group(1)
    if key not in svg_lib:
        raise SystemExit(f'Unknown SVG placeholder: {key}')
    return svg_lib[key]

content = re.sub(r'\{\{SVG:([a-z0-9\-]+)\}\}', replace_svg, content)
leftover = re.findall(r'\{\{[^}]+\}\}', content)
if leftover:
    raise SystemExit(f'Unresolved template placeholders: {leftover}')

questions = json.loads((WORK / 'questions.json').read_text())
VALID_MODULES = {'TC-Code': 8, 'TC-Signs': 8, 'TC-Priority': 8, 'PS-Code': 15, 'PS-Signs': 15}
ALLOWED_KEYS = {'id', 'm', 't', 'q', 'o', 'a', 'x', 'sign', 'svg'}
if len(questions) < 180 or len({q['id'] for q in questions}) != len(questions):
    raise SystemExit(f'Expected >=180 unique practice questions, got {len(questions)}')

mod_counts = {k: 0 for k in VALID_MODULES}
for q in questions:
    if not set(q).issubset(ALLOWED_KEYS) or not {'id','m','t','q','o','a','x'}.issubset(q):
        raise SystemExit(f'Question keys invalid: {q}')
    if q['m'] not in VALID_MODULES:
        raise SystemExit(f'Invalid module {q["m"]}: {q}')
    if len(q['o']) != 3 or q['a'] not in (0, 1, 2):
        raise SystemExit(f'Question options/answer invalid: {q}')
    if 'sign' in q:
        codes = q['sign'] if isinstance(q['sign'], list) else [q['sign']]
        for c in codes:
            if canon(c) not in metadata:
                raise SystemExit(f'Question {q["id"]} references unknown sign code: {c}')
    if 'svg' in q and q['svg'] not in svg_lib:
        raise SystemExit(f'Question {q["id"]} references unknown svg key: {q["svg"]}')
    mod_counts[q['m']] += 1

for m, needed in VALID_MODULES.items():
    if mod_counts[m] < needed:
        raise SystemExit(f'Module {m} has {mod_counts[m]} questions, needs at least {needed}')

page = (WORK / 'template.html').read_text()
page = page.replace('{{CONTENT}}', content)
page = page.replace('{{QUESTIONS}}', json.dumps(questions, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/'))
page = page.replace('{{SVG_LIB}}', json.dumps(svg_lib, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/'))
page = page.replace('{{APP_JS}}', (WORK / 'app.js').read_text())
page = page.replace('</head>', '<!-- Independent study guide. Legal and exam source links are listed in the Sources section. -->\n</head>')

out = ROOT / 'index.html'
out.write_text(page)
print(json.dumps({
    'output': str(out),
    'bytes': out.stat().st_size,
    'mb': round(out.stat().st_size / 1048576, 2),
    'signs_and_panels': len(cards),
    'svgs': len(svg_lib),
    'questions': len(questions),
    'modules': mod_counts,
}, indent=2))
