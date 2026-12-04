#!/usr/bin/env python3
"""Extract semantic content blocks per page/section from figma.json."""
import json, re, sys
sys.path.insert(0, '/home/claude/work')
d = json.load(open('/home/claude/data/figma.json'))

ORDER = ['01','02','03','04','05','06','07','08','09','10','11','12','13','14','15','16','17','18','19','20','21']
FILES = {'01':'index.html','02':'regulatory-strategy.html','03':'medical-device-licensing.html','04':'mdel-importer.html','05':'readiness-reviews.html','06':'cosmetics.html','07':'insights-mdel-phase-2.html','08':'book-an-assessment.html','09':'thank-you.html','10':'training.html','11':'quality-systems.html','12':'post-market.html','13':'medical-devices.html','14':'beyond-the-licence.html','15':'insights.html','16':'timelines-fees.html','17':'about.html','18':'privacy.html','19':'terms.html','20':'accessibility.html','21':'404.html'}

def txt(n):
    return ''.join(s['c'] for s in n['sg'])

def texts(n, out=None):
    if out is None: out = []
    if n['t'] == 'T': out.append(n)
    for k in n.get('k', []): texts(k, out)
    return out

def first_img(n):
    for p in n.get('f', []) or []:
        if p['k'] == 'i': return p['h']
    for k in n.get('k', []):
        h = first_img(k)
        if h: return h
    return None

def solid(n):
    s = [p for p in (n.get('f') or []) if p['k'] == 's']
    return s[-1]['c'] if s else None

def lum(c): return (0.2126*c[0]+0.7152*c[1]+0.0722*c[2])/255

def clean(s):
    # remove hard line breaks inserted by the HTML->Figma export, keep intentional ones in headings
    return re.sub(r'\s*\n\s*', ' ', s).strip()

def heading_parts(n):
    """Return list of (text, accent) from text node segments."""
    segs = n['sg']; base = segs[0]
    out = []
    for s in segs:
        f = [p for p in (s.get('f') or []) if p['k']=='s']
        c = f[-1]['c'] if f else None
        acc = bool(c) and c[:3] in ([143,197,196],[26,100,104],[42,138,143])
        out.append([s['c'], acc])
    return out

CARD_RE = re.compile(r'^(Card ·|Stp$|Timeline item|Tlc$|Callout$|Node$|Rung$|Session|Stat ·|Floating card|Chip$|Badge)')

def is_btn(n):
    nm = n.get('n','')
    return bool(re.match(r'^(Button|Link)', nm)) and not nm.startswith('Link V') and bool(n.get('f')) and bool(n.get('r'))

def is_link(n):
    nm = n.get('n','')
    return bool(re.match(r'^(Link|Button)', nm)) and not nm.startswith('Link V')

def card_of(n):
    ts = texts(n)
    items = []
    for t in ts:
        s = t['sg'][0]
        items.append({'t': txt(t), 'z': s['z'], 'w': s['fs'], 'mono': s['ff']=='Geist Mono'})
    links = []
    def fl(x):
        if is_link(x) and x is not n:
            links.append(clean(' '.join(txt(t) for t in texts(x))))
            return
        for k in x.get('k', []): fl(k)
    fl(n)
    c = {'kind': n['n'].split(' ·')[0], 'img': first_img(n), 'items': items, 'links': links, 'dark': bool(solid(n) and lum(solid(n)) < 0.25 and solid(n)[3] > .5)}
    if is_link(n): c['self_link'] = clean(' '.join(i['t'] for i in items))
    return c

def walk(n, blocks, ctx):
    nm = n.get('n','')
    if n['t'] == 'T':
        s = n['sg'][0]; t = txt(n)
        if not t.strip(): return
        if ctx.get('tag'):
            blocks.append(['eyebrow', clean(t)]); return
        if ctx.get('h') or s['z'] >= 32:
            blocks.append(['h', ctx.get('h') or ('1' if s['z'] >= 56 else '2'), heading_parts(n)]); return
        if s['z'] >= 22 and s['fs'] in ('SemiBold','Bold','Medium'):
            blocks.append(['h', '3', heading_parts(n)]); return
        blocks.append(['p', t, s['z'], s['ff']=='Geist Mono', s['fs']]); return
    if nm.startswith('FX') or nm.startswith('Decor') or nm in ('Icon','Span','Dot') or n.get('svg'):
        return
    if nm.startswith('Page meta'): return
    own = [q for q in (n.get('f') or []) if q['k']=='i']
    if own and not ctx.get('card'):
        blocks.append(['img', own[0]['h'], [clean(txt(t)) for t in texts(n)], n['w'], n['h']]); return
    if nm == 'Form':
        fields = []
        def ff(x):
            if x.get('n','').startswith('Field ·'):
                ts = [txt(t) for t in texts(x)]
                lab = clean(' '.join(__import__('itertools').takewhile(lambda t: not any(k in t for k in ('Select','Upload','Choose','PDF','Drag')), ts))) or x['n'].split('·',1)[1].strip()
                kind = 'select' if any('Select' in t for t in ts) else ('textarea' if any(k['h']>90 and k['t']!='T' and not texts(k) for k in x.get('k',[])) else 'input')
                fields.append({'label': lab, 'kind': kind})
                return
            if x['t']=='T':
                t = txt(x).strip()
                if t: fields.append({'text': t, 'z': x['sg'][0]['z'], 'w': x['sg'][0]['fs']})
                return
            if is_btn(x):
                fields.append({'submit': clean(' '.join(txt(t) for t in texts(x)))}); return
            for k in x.get('k',[]): ff(k)
        ff(n); blocks.append(['form', fields]); return
    if nm == 'Faq' or (nm.startswith('Accordion')):
        pass
    if re.match(r'^H3 ·', nm) and ctx.get('faq'):
        return
    if nm.startswith('Stack') and ctx.get('faq'):
        ts = texts(n)
        h3s = [k for k in n.get('k',[]) if k.get('n','').startswith('H3')]
        if h3s:
            q = clean(txt(texts(h3s[0])[0]))
            a = ' '.join(clean(txt(t)) for t in ts if t not in texts(h3s[0]))
            blocks.append(['faq', q, a]); return
    if re.match(r'^Q\d', nm):
        ts = texts(n)
        blocks.append(['faq', clean(txt(ts[0])), clean(' '.join(txt(t) for t in ts[1:-1]))]); return
    if nm.startswith('Tbl'):
        rows = [[clean(txt(t)) for t in texts(r)] for r in n.get('k',[])]
        blocks.append(['table', rows]); return
    if nm == 'Rung':
        ts = texts(n); blocks.append(['rung', clean(txt(ts[0])), clean(txt(ts[1])) if len(ts)>1 else '']); return
    if nm.startswith('List item'):
        blocks.append(['li', clean(' '.join(txt(t) for t in texts(n)))]); return
    if nm.startswith('Tag') and not ctx.get('card'):
        ts = texts(n)
        if len(ts) == 1:
            blocks.append(['chip' if ctx.get('chiprow') else 'eyebrow', clean(txt(ts[0]))]); return
    if CARD_RE.match(nm) or (is_link(n) and n.get('fx') and n.get('f') and n.get('r') != 999):
        big = any(t['sg'][0]['z'] >= 30 for t in texts(n)) or any(x.get('n','').startswith('List') for x in n.get('k',[]) + [y for k in n.get('k',[]) for y in k.get('k',[])])
        if big and not nm.startswith(('Floating','Chip','Badge')):
            inner = []
            for k in n.get('k', []): walk(k, inner, dict(ctx, feature=True))
            c = solid(n)
            blocks.append(['feature', inner, bool(c and lum(c) < .25 and c[3] > .5), first_img(n) if not any(b[0]=='img' for b in inner) else None, nm if is_link(n) else '']); return
        blocks.append(['card', card_of(n)]); return
    if is_btn(n):
        blocks.append(['btn', clean(' '.join(txt(t) for t in texts(n))), nm]); return
    if is_link(n):
        lab = clean(' '.join(txt(t) for t in texts(n)))
        if lab: blocks.append(['link', lab, nm]); return
    if nm.startswith('Image') or nm.startswith('Article hero image') or nm.startswith('Image collage') or nm.startswith('Video') or nm.startswith('Hero visual'):
        h = first_img(n)
        if h:
            cap = [clean(txt(t)) for t in texts(n)]
            blocks.append(['img', h, cap, n['w'], n['h']])
            # floating cards inside images
            return
    if nm.startswith('Breadcrumb'):
        blocks.append(['crumb', [clean(txt(t)) for t in texts(n) if txt(t).strip() != '/']]); return
    nctx = dict(ctx)
    if re.match(r'^H([1-3]) ·', nm): nctx['h'] = nm[1]
    if nm == 'Faq' or nm.startswith('Accordion'): nctx['faq'] = True
    if nm == 'Row' and n.get('k') and all(k.get('n','').startswith('Tag') for k in n['k']): nctx['chiprow'] = True
    # detect "panel" mock: frame with bg + >=3 rows of 2 short texts
    rows = [k for k in n.get('k',[]) if k['t']!='T']
    if n.get('f') and n.get('r') and not ctx.get('panel'):
        def rowtexts(r):
            return [clean(txt(t)) for t in texts(r)]
        cand = []
        def collect(x, depth=0):
            if depth > 4: return
            for k in x.get('k', []):
                if k.get('n','').startswith(('Row','Stack')) and 2 <= len(texts(k)) <= 3 and not any(kk.get('n','').startswith('Row') for kk in k.get('k',[])):
                    cand.append(rowtexts(k))
                elif k['t'] != 'T':
                    collect(k, depth+1)
        collect(n)
        if len(cand) >= 3 and n['w'] < 700:
            hdr = []
            for t in texts(n):
                tt = clean(txt(t))
                if all(tt not in r for r in cand): hdr.append([tt, t['sg'][0]['z'], t['sg'][0]['ff']=='Geist Mono'])
            blocks.append(['panel', hdr[:6], cand, bool(solid(n) and lum(solid(n))<0.25)]); return
    for k in n.get('k', []): walk(k, blocks, nctx)

pages = []
for pg in d['pages']:
    num = pg['name'][:2]
    root = pg['tree']
    secs = []
    for s in root.get('k', []):
        nm = s.get('n','')
        if nm in ('Header','Footer wrapper','Footer') or nm.startswith('Page meta'): continue
        blocks = []
        walk(s, blocks, {})
        dark = False
        def finddark(x, depth=0):
            c = solid(x)
            if c and lum(c) < .25 and c[3] > .9 and x['w'] >= 1000: return True
            if depth < 2:
                return any(finddark(k, depth+1) for k in x.get('k', []))
            return False
        secs.append({'name': nm, 'dark': finddark(s), 'blocks': blocks})
    pages.append({'num': num, 'file': FILES[num], 'name': pg['name'], 'sections': secs})
json.dump(pages, open('/home/claude/data/sem.json','w'), ensure_ascii=False, indent=0)

# compact outline
for p in pages:
    print('##', p['num'], p['file'])
    for s in p['sections']:
        kinds = {}
        for b in s['blocks']: kinds[b[0]] = kinds.get(b[0], 0) + 1
        h = next((''.join(x[0] for x in b[2]) for b in s['blocks'] if b[0]=='h'), '')
        print('  ', ('D ' if s['dark'] else '  ') + s['name'][:28].ljust(28), ' '.join(f'{k}{v}' for k,v in kinds.items()), '|', clean(h)[:50])
