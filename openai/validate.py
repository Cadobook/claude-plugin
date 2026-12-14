#!/usr/bin/env python3
"""Checks an unpacked plugin folder against OpenAI's documented package rules
(developers.openai.com/plugins/deploy/submission-errors, build/plugins#oauth-configuration-reference).
ponytail: hand-copied rules, not OpenAI's validator; add new ones as the portal reports them."""
import json, re, struct, sys
from pathlib import Path

root = Path(sys.argv[1]); errs = []
def err(m): errs.append(m)
https = lambda u: isinstance(u, str) and re.match(r'^https://[^@#\s]+$', u) and len(u) <= 2048
oneline = lambda s, n: isinstance(s, str) and s.strip() and '\n' not in s and len(s) <= n

m = json.loads((root / '.codex-plugin/plugin.json').read_text())
if not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9_-]{0,63}', m.get('name', '')): err('name')
if not re.fullmatch(r'\d+\.\d+\.\d+([-+][\w.-]+)?', m.get('version', '')): err('version')
if not (m.get('description') and len(m['description']) <= 1024): err('description')
if not m.get('author', {}).get('name'): err('author.name')
for k in ('homepage',): 
    if k in m and not https(m[k]): err(k)
if 'url' in m.get('author', {}) and not https(m['author']['url']): err('author.url')
if m.get('skills') != './skills/': err('skills must be "./skills/"')
if m.get('mcpServers') != './.mcp.json': err('mcpServers must be "./.mcp.json"')

i = m.get('interface', {})
for k, n in (('displayName', 30), ('shortDescription', 30), ('developerName', 80)):  # submission limits
    if not oneline(i.get(k), n): err(f'interface.{k} (<= {n} chars)')
if not (i.get('longDescription') and len(i['longDescription']) <= 4000): err('interface.longDescription')
cats = {'Productivity','Creativity','Developer Tools','Business & Operations','Data & Analytics','Communication',
        'Education & Research','Security','Finance','Healthcare','Travel','Entertainment','Other'}
if 'category' in i and i['category'] not in cats: err('interface.category')
caps = i.get('capabilities', [])
if not (isinstance(caps, list) and len(caps) <= 20 and all(oneline(c, 120) for c in caps)): err('interface.capabilities')
for k in ('websiteURL', 'privacyPolicyURL', 'termsOfServiceURL', 'supportURL'):
    if not https(i.get(k)): err(f'interface.{k}')
dp = i.get('defaultPrompt', [])
dp = [dp] if isinstance(dp, str) else dp
if not (len(dp) <= 3 and all(oneline(p, 128) for p in dp)): err('interface.defaultPrompt')

def lum(h):
    c = [int(h[j:j+2], 16) / 255 for j in (1, 3, 5)]
    c = [x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]
for k in ('brandColor', 'brandColorDark'):
    if k in i:
        c = i[k]
        if not re.fullmatch(r'#[0-9A-Fa-f]{6}', c): err(k); continue
        r = lambda a, b: (max(a, b) + .05) / (min(a, b) + .05)
        if max(r(lum(c), 1), r(lum(c), lum('#212121'))) < 2: err(f'{k} contrast')

for k in ('logo', 'composerIcon'):
    p = i.get(k, '')
    f = root / p
    if not (p.startswith('./') and '..' not in p and f.is_file()): err(f'interface.{k} path'); continue
    b = f.read_bytes()
    if len(b) > 5 * 2**20: err(f'{k} > 5 MiB')
    if p.endswith('.png'):
        if b[:8] != b'\x89PNG\r\n\x1a\n': err(f'{k} not a PNG'); continue
        w, h = struct.unpack('>II', b[16:24])
        if w != h or not 48 <= w <= 4096: err(f'{k} must be square 48-4096, got {w}x{h}')

rv = m.get('extensions', {}).get('com.openai', {}).get('review', {})
tc = rv.get('test_cases', {})
pos, neg = tc.get('positive', []), tc.get('negative', [])
if len(pos) < 5 or len(neg) < 3: err('need 5 positive and 3 negative test cases')
for n, c in enumerate(pos):
    for k in ('description', 'prompt', 'tools_triggered', 'expected_behavior'):
        if not (isinstance(c.get(k), str) and c[k].strip()): err(f'positive[{n}].{k} must be a string')
for n, c in enumerate(neg):
    for k in ('description', 'prompt'):
        if not (isinstance(c.get(k), str) and c[k].strip()): err(f'negative[{n}].{k} must be a string')

names = set()
skills = [d for d in (root / 'skills').iterdir() if d.is_dir()]
if not skills: err('no skills')
for d in skills:
    if d.name.startswith('.'): err(f'hidden skill dir {d.name}')
    t = (d / 'SKILL.md').read_text() if (d / 'SKILL.md').is_file() else ''
    fm = re.match(r'^---\n(.*?)\n---\n(.*)', t, re.S)
    if not fm: err(f'{d.name}: no front matter'); continue
    meta = dict(re.findall(r'^(\w+):\s*(.+)$', fm[1], re.M))
    nm, desc = meta.get('name', '').strip(), meta.get('description', '').strip()
    if not nm or nm in names or len(f"{m['name']}:{nm}") > 64: err(f'{d.name}: name')
    names.add(nm)
    if not desc or len(desc) > 1024: err(f'{d.name}: description')
    if not fm[2].strip(): err(f'{d.name}: empty body')

mcp = json.loads((root / '.mcp.json').read_text())
for sn, s in mcp.get('mcpServers', {}).items():
    if not https(s.get('url')): err(f'{sn}.url')
    a = s.get('extensions', {}).get('com.openai', {}).get('auth', {})
    allowed = {'type','authorizationUrl','tokenUrl','registrationUrl','client','authorizationServerBase','resource',
               'baseScopes','defaultScopes','oidcEnabled','oidcConfigurationUrl','oidcUserinfoEndpoint','oidcScopesSupported'}
    for k in set(a) - allowed: err(f'{sn}.auth.{k} not allowed')
    if a.get('type') not in ('oauth', 'mixed'): err(f'{sn}.auth.type')
    for k in ('authorizationUrl', 'tokenUrl'):
        if not https(a.get(k)): err(f'{sn}.auth.{k}')
    for k in ('registrationUrl','authorizationServerBase','resource','oidcConfigurationUrl','oidcUserinfoEndpoint'):
        if k in a and not https(a[k]): err(f'{sn}.auth.{k}')
    c = a.get('client', {})
    if c.get('mode') == 'dcr':
        if set(c) != {'mode'}: err(f'{sn}.auth.client must hold only mode for dcr')
        if not a.get('registrationUrl'): err(f'{sn}.auth.registrationUrl required for dcr')
    elif c.get('mode') == 'cimd':
        if set(c) != {'mode'}: err(f'{sn}.auth.client must hold only mode for cimd')
    elif c.get('mode') == 'provided':
        if not c.get('clientId'): err(f'{sn}.auth.client.clientId')
    else: err(f'{sn}.auth.client.mode')
    for k in ('baseScopes', 'defaultScopes', 'oidcScopesSupported'):
        if k in a and not all(isinstance(x, str) and x.strip() for x in a[k]): err(f'{sn}.auth.{k}')
    if 'oidcEnabled' in a and not isinstance(a['oidcEnabled'], bool): err(f'{sn}.auth.oidcEnabled')

print('\n'.join(errs) or f'ok: {len(skills)} skills')
sys.exit(1 if errs else 0)
