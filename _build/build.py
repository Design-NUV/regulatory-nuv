#!/usr/bin/env python3
"""Build the redesigned, responsive, animated NUVIOR Regulatory site from sem.json."""
import json, re, os, html, shutil, sys
sys.path.insert(0, '/home/claude/work')
OUT = '/home/claude/site2'
pages = json.load(open('/home/claude/data/sem.json'))

# ---------- link resolution (shared rules) ----------
ACADEMY = 'https://academy.nuvior.com/'
RULES = [
    (r'^(health canada —|canada gazette)', '#'),
    (r'^nuvior\.com', 'https://nuvior.com/'), (r'^shop\.nuvior\.com', 'https://shop.nuvior.com/'),
    (r'academy\.nuvior\.com|nuvior academy|explore training at|contact training team|browse trainings|certification path|register for training|visit nuvior academy', ACADEMY),
    (r'legal@nuvior\.com', 'mailto:legal@nuvior.com'),
    (r'book a call directly', 'thank-you.html'),
    (r'back to home|^home$', 'index.html'),
    (r'mdel phase 2|read the update|new rules|in force · dec', 'insights-mdel-phase-2.html'),
    (r'book an assessment|book an initial|talk to our team|^contact( us)?$|discuss (your mdel needs|option a|option b)|tell us about your product|ask about distribution|ask for an estimated', 'book-an-assessment.html'),
    (r'request (a|your) roadmap|regulatory strategy|start with a roadmap|canada market entry roadmap', 'regulatory-strategy.html'),
    (r'readiness review|choose a review|qms readiness|label ?& ?claims|labelling & claims|cosmetic notification check', 'readiness-reviews.html'),
    (r'quality systems?', 'quality-systems.html'), (r'post-market', 'post-market.html'),
    (r'medical device licensing', 'medical-device-licensing.html'),
    (r'mdel|importer', 'mdel-importer.html'), (r'medical devices', 'medical-devices.html'),
    (r'cosmetic', 'cosmetics.html'), (r'timelines & fees', 'timelines-fees.html'),
    (r'regulatory intelligence|all insights|explore regulatory intelligence', 'insights.html'),
    (r'beyond the licence|explore distribution|see how it works', 'beyond-the-licence.html'),
    (r'training|aptos', 'training.html'), (r'about', 'about.html'),
    (r'explore services|^services$', 'index.html#services'),
]
def href_for(label, extra=''):
    for c in (label, extra):
        s = re.sub(r'\s*[→↗]\s*$', '', (c or '').strip().lower())
        if not s: continue
        for pat, h in RULES:
            if re.search(pat, s): return h
    return '#'

E = lambda s: html.escape(s, quote=True)
def clean(s): return re.sub(r'\s*\n\s*', ' ', s or '').strip()
def arrowless(s): return re.sub(r'\s*[→↗]\s*$', '', s).strip()

def heading_html(parts):
    out = []
    for t, acc in parts:
        t = re.sub(r'\s+', ' ', t.replace('\n', ' '))
        if acc:
            lead = ' ' if t.startswith(' ') else ''; trail = ' ' if t.endswith(' ') else ''
            out.append(f'{lead}<em>{E(t.strip())}</em>{trail}')
        else:
            out.append(E(t))
    s = re.sub(r' {2,}', ' ', ''.join(out))
    return s.strip()

ARROW = '<svg class="i-arrow" viewBox="0 0 16 16" aria-hidden="true"><path d="M3 8h10M9 4l4 4-4 4"/></svg>'
EXT = '<svg class="i-arrow" viewBox="0 0 16 16" aria-hidden="true"><path d="M5 11l6-6M6 5h5v5"/></svg>'
CHECK = '<svg class="i-check" viewBox="0 0 16 16" aria-hidden="true"><path d="M3.5 8.5l3 3 6-7"/></svg>'

def button(label, primary=True, dark_ctx=False, extra=''):
    lab = arrowless(label)
    h = href_for(lab, extra)
    ext = h.startswith('http')
    cls = 'btn ' + ('btn-primary' if primary else ('btn-ghost-dark' if dark_ctx else 'btn-ghost'))
    tgt = ' target="_blank" rel="noopener"' if ext else ''
    return f'<a class="{cls}" href="{E(h)}"{tgt} data-magnetic><span class="btn-label">{E(lab)}</span>{EXT if ext else ARROW}</a>'

def tlink(label, extra=''):
    lab = arrowless(label)
    h = href_for(lab, extra)
    ext = h.startswith('http')
    tgt = ' target="_blank" rel="noopener"' if ext else ''
    return f'<a class="tlink" href="{E(h)}"{tgt}><span>{E(lab)}</span>{EXT if ext else ARROW}</a>'

# ---------- card rendering ----------
def split_card(c):
    items = [i for i in c['items'] if i['t'].strip()]
    linkset = set(arrowless(l) for l in c['links'])
    items = [i for i in items if arrowless(clean(i['t'])) not in linkset and clean(i['t']) not in ('→', '↗', '+', '–')]
    num = tag = title = None; body = []; extra = []
    for i in items:
        t = clean(i['t'])
        if num is None and (re.fullmatch(r'(0?\d{1,2}|[IVX]{1,4}|OPTION \d)', t) ):
            num = t; continue
        if tag is None and i['z'] <= 13 and title is None and not i['mono']:
            tag = t; continue
        if title is None and i['w'] in ('SemiBold', 'Bold', 'Medium') and i['z'] >= 15:
            title = t; continue
        if i['mono'] and title is None and tag is None:
            tag = t; continue
        body.append(t)
    if title is None and body:
        title = body.pop(0)
    return num, tag, title, body

def card_html(c, variant='card', dark=False, idx=0):
    kind = c['kind']
    num, tag, title, body = split_card(c)
    links = c['links']
    self_link = c.get('self_link')
    is_dark = c.get('dark') and not dark
    cls = f'card card--{variant}' + (' card--dark' if is_dark else '')
    inner = ''
    if variant == 'step':
        inner += f'<span class="step-num">{E(num or f"{idx+1:02d}")}</span>'
        if title: inner += f'<h3 class="card-title">{E(title)}</h3>'
        for b in body: inner += f'<p class="card-body">{E(b)}</p>'
        return f'<li class="{cls}" data-reveal>{inner}</li>'
    if variant == 'numlist':
        rows = []
        its = [clean(i['t']) for i in c['items'] if i['t'].strip()]
        k = 0
        while k < len(its):
            if re.fullmatch(r'\d{2}', its[k]) and k + 1 < len(its):
                rows.append((its[k], its[k+1])); k += 2
            else:
                rows.append(('', its[k])); k += 1
        lis = ''.join(f'<li><span class="nl-num">{E(a)}</span><span>{E(b)}</span></li>' for a, b in rows)
        return f'<div class="{cls}" data-reveal><ol class="numlist">{lis}</ol></div>'
    top = ''
    if num: top += f'<span class="card-num">{E(num)}</span>'
    if tag: top += f'<span class="pill">{E(tag)}</span>'
    if top: inner += f'<div class="card-top">{top}</div>'
    if c.get('img'):
        inner = f'<div class="card-media" data-parallax-img><img src="assets/img/{img_file(c["img"])}" alt="" loading="lazy"></div>' + inner
    if title: inner += f'<h3 class="card-title">{E(title)}</h3>'
    for b in body: inner += f'<p class="card-body">{E(b)}</p>'
    if self_link:
        h = href_for(title or self_link, kind)
        inner += f'<span class="card-go" aria-hidden="true">{ARROW}</span>'
        return f'<a class="{cls} card--link" href="{E(h)}" data-reveal data-tilt data-cursor="View">{inner}</a>'
    for l in links:
        inner += tlink(l, title or '')
    return f'<div class="{cls}" data-reveal data-tilt>{inner}</div>'

IMG_EXT = {'31618b': 'webp'}
def img_file(h): return f'{h}.{IMG_EXT.get(h, "jpg")}'

# ---------- flow grouping ----------
def group(blocks):
    """Group consecutive blocks of same type."""
    out = []
    for b in blocks:
        t = b[0]
        if out and out[-1][0] == t and t in ('card', 'li', 'faq', 'chip', 'btn', 'rung', 'feature'):
            out[-1][1].append(b)
        else:
            out.append([t, [b]])
    return out

def is_step(c):
    return c['kind'] in ('Timeline item', 'Stp', 'Step')

def render_cards(cards, dark=False):
    cs = [b[1] for b in cards]
    if all(is_step(c) for c in cs):
        lis = ''.join(card_html(c, 'step', dark, i) for i, c in enumerate(cs))
        return f'<div class="steps-wrap" data-steps><ol class="steps" style="--n:{len(cs)}">{lis}</ol><div class="steps-line" aria-hidden="true"><span></span></div></div>'
    if len(cs) == 1 and sum(1 for i in cs[0]['items'] if re.fullmatch(r'\d{2}', i['t'].strip())) >= 3:
        return card_html(cs[0], 'numlist', dark)
    n = len(cs)
    cols = 4 if n in (4, 8) else (3 if n in (3, 6, 5) else (2 if n == 2 else (1 if n == 1 else 3)))
    bento = ''
    items = ''.join(card_html(c, 'card', dark, i) for i, c in enumerate(cs))
    return f'<div class="grid grid--{cols}{bento}" data-stagger>{items}</div>'

def flow(blocks, dark=False, skip_heads=0, ctx=None):
    ctx = ctx or {}
    html_ = []
    for t, bs in group(blocks):
        if t == 'eyebrow':
            for b in bs: html_.append(f'<p class="eyebrow" data-reveal><span class="dot"></span><span data-scramble>{E(b[1])}</span></p>')
        elif t == 'h':
            for b in bs:
                lvl = b[1]
                if lvl == '1' and ctx.get('h1_used'): lvl = '2'
                if lvl == '1': ctx['h1_used'] = True
                tag = {'1': 'h1', '2': 'h2', '3': 'h3'}[lvl]
                cls = {'h1': 'display', 'h2': 'title', 'h3': 'subtitle'}[tag]
                L = len(clean(''.join(x[0] for x in b[2])))
                if tag == 'h1' and L > 44: cls += ' display--long'
                if tag == 'h2' and L > 60: cls += ' title--long'
                html_.append(f'<{tag} class="{cls}" data-split>{heading_html(b[2])}</{tag}>')
        elif t == 'p':
            for b in bs:
                txt, z, mono = b[1], b[2], b[3]
                if mono:
                    html_.append(f'<p class="mono-note" data-reveal>{E(clean(txt))}</p>')
                elif z >= 18:
                    html_.append(f'<p class="lead" data-reveal>{E(clean(txt))}</p>')
                else:
                    html_.append(f'<p class="body" data-reveal>{E(clean(txt))}</p>')
        elif t == 'btn':
            btns = ''.join(button(b[1], i == 0, dark, b[2]) for i, b in enumerate(bs))
            html_.append(f'<div class="actions" data-reveal>{btns}</div>')
        elif t == 'link':
            for b in bs: html_.append(f'<p data-reveal>{tlink(b[1], b[2])}</p>')
        elif t == 'card':
            html_.append(render_cards(bs, dark))
        elif t == 'li':
            lis = ''.join(f'<li>{CHECK}<span>{E(b[1])}</span></li>' for b in bs)
            html_.append(f'<ul class="checklist" data-stagger>{lis}</ul>')
        elif t == 'faq':
            html_.append(faq_html(bs))
        elif t == 'chip':
            chips = ''.join(f'<span class="chip"><span class="dot"></span>{E(b[1])}</span>' for b in bs)
            html_.append(f'<div class="marquee" data-marquee><div class="marquee-track">{chips}{chips}</div></div>')
        elif t == 'img':
            for b in bs:
                cap = [c for c in b[2] if c][:2]
                capt = f'<figcaption><span class="pill pill--glass">{E(cap[0])}</span>{("<strong>" + E(cap[1]) + "</strong>") if len(cap) > 1 else ""}</figcaption>' if cap else ''
                html_.append(f'<figure class="media" data-clip><div class="media-inner" data-parallax-img><img src="assets/img/{img_file(b[1])}" alt="{E(cap[0] if cap else "")}" loading="lazy"></div>{capt}</figure>')
        elif t == 'table':
            for b in bs: html_.append(table_html(b[1]))
        elif t == 'feature':
            fs = ''.join(feature_html(b, dark, ctx) for b in bs)
            html_.append(fs if len(bs) == 1 else f'<div class="features-grid">{fs}</div>')
        elif t == 'panel':
            for b in bs: html_.append(panel_html(b))
        elif t == 'rung':
            html_.append(rungs_html(bs))
        elif t == 'crumb':
            for b in bs:
                parts = b[1]
                lis = ''.join((f'<li><a href="{E(href_for(p) if p != "Home" else "index.html")}">{E(p)}</a></li>' if i < len(parts) - 1 else f'<li aria-current="page">{E(p)}</li>') for i, p in enumerate(parts))
                html_.append(f'<nav class="crumbs" aria-label="Breadcrumb"><ol>{lis}</ol></nav>')
        elif t == 'form':
            for b in bs: html_.append(form_html(b[1]))
    return ''.join(html_)

def feature_html(b, dark, ctx):
    inner, fd, img_h = b[1], b[2], b[3]
    name = b[4] if len(b) > 4 else ''
    img = f'<figure class="media media--sm" data-clip><div class="media-inner" data-parallax-img><img src="assets/img/{img_file(img_h)}" alt="" loading="lazy"></div></figure>' if img_h else ''
    # collapse runs of eyebrows after the heading into a pill row
    out = []; seen_h = False
    for x in inner:
        if x[0] == 'h': seen_h = True
        if x[0] == 'eyebrow' and seen_h:
            if out and out[-1][0] == 'pills': out[-1][1].append(x[1])
            else: out.append(['pills', [x[1]]])
        else: out.append(x)
    def fl(blocks, d):
        h = ''
        for x in blocks:
            if x[0] == 'pills':
                h += '<div class="pill-row">' + ''.join(f'<span class="pill">{E(p)}</span>' for p in x[1]) + '</div>'
            else:
                h += flow([x], d, ctx=ctx)
        return h
    cls = 'feature' + (' feature--dark' if fd and not dark else '')
    bidx = next((i for i, x in enumerate(out) if x[0] == 'btn'), None)
    if bidx is not None and bidx < len(out) - 1 and any(x[0] in ('h', 'p') for x in out[bidx + 1:]):
        left, right = out[:bidx + 1], out[bidx + 1:]
        body = f'<div class="feature-split"><div>{fl(left, fd or dark)}</div><div class="doc" data-reveal>{fl(right, False)}</div></div>'
        cls += ' feature--wide'
    else:
        body = fl(out, fd or dark) + img
    if name.startswith('Link'):
        h = href_for(name.split('·', 1)[1] if '·' in name else name)
        return f'<a class="{cls} feature--link" href="{E(h)}" data-reveal data-cursor="View"><span class="card-go" aria-hidden="true">{ARROW}</span>{body}</a>'
    return f'<div class="{cls}" data-reveal>{body}</div>'

def faq_html(bs):
    items = ''
    for i, b in enumerate(bs):
        q, a = b[1], b[2]
        items += (f'<div class="acc-item{" is-open" if i == 0 else ""}" data-reveal><h3><button class="acc-q" aria-expanded="{"true" if i == 0 else "false"}">'
                  f'<span>{E(q)}</span><span class="acc-icon" aria-hidden="true"></span></button></h3>'
                  f'<div class="acc-a"><div><p>{E(a)}</p></div></div></div>')
    return f'<div class="accordion">{items}</div>'

def table_html(rows):
    head = rows[0]; body = rows[1:]
    th = ''.join(f'<th scope="col">{E(c)}</th>' for c in head)
    trs = ''
    for r in body:
        cells = ''.join((f'<th scope="row">{E(c)}</th>' if j == 0 else (f'<td><span class="pill{" pill--teal" if j == len(r) - 1 and j > 0 else ""}">{E(c)}</span></td>' if j == len(r) - 1 else f'<td>{E(c)}</td>')) for j, c in enumerate(r))
        trs += f'<tr data-reveal>{cells}</tr>'
    return f'<div class="table-wrap"><table class="table"><thead><tr>{th}</tr></thead><tbody>{trs}</tbody></table></div>'

STATUS = {'complete': 'ok', 'valid': 'ok', 'in review': 'info', 'preparing': 'warn', 'to be assessed': 'info', 'p1': 'warn', 'p2': 'info', 'p3': 'ok'}
def panel_html(b):
    hdr, rows, dk = b[1], b[2], b[3]
    hdr = [h if isinstance(h, list) else [h, 14, False] for h in hdr]
    meter_row = next((r for r in rows if r and re.fullmatch(r'\d+%', r[-1])), None)
    if meter_row: rows = [r for r in rows if r is not meter_row]
    head = ''
    if hdr:
        title = max(hdr, key=lambda h: h[1])
        mono = next((h for h in hdr if h[2]), None)
        others = [h for h in hdr if h is not title and h is not mono]
        top = (f'<span class="mono">{E(mono[0])}</span>' if mono else '') + ''.join(f'<span class="pill pill--teal">{E(h[0])}</span>' for h in others if len(h[0]) < 24)
        head = f'<div class="panel-head"><div class="panel-top">{top}</div><strong>{E(title[0])}</strong></div>'
    if meter_row:
        head += f'<div class="panel-sub"><span>{E(meter_row[0])}</span><span data-count>{E(meter_row[-1])}</span></div><div class="meter" data-meter="{meter_row[-1][:-1]}"><span></span></div>'
    rs = ''
    for r in rows:
        r = [x for x in r if x]
        if not r: continue
        lab = r[0]; val = r[-1] if len(r) > 1 else ''
        st = STATUS.get(val.lower(), 'mono')
        rs += f'<li data-row><span>{E(lab)}</span><span class="status status--{st}">{E(val)}</span></li>'
    return f'<div class="panel{" panel--dark" if dk else ""}" data-panel>{head}<ul class="panel-rows">{rs}</ul></div>'

def rungs_html(bs):
    n = len(bs)
    bars = ''.join(f'<div class="rung" style="--h:{(i + 1) / n * 100:.0f}%"><span class="rung-n">{E(b[1])}</span><span class="rung-l">{E(b[2])}</span></div>' for i, b in enumerate(bs))
    return f'<div class="rungs" data-rungs>{bars}</div>'

def form_html(fields):
    out = ''; fid = 0; group_open = False
    for f in fields:
        if 'label' in f:
            fid += 1
            lab = f['label']; req = '*' in lab
            name = f'f{fid}'
            labtxt = E(lab.replace('*', '').strip()) + (' <span class="req" aria-hidden="true">*</span>' if req else '')
            r = ' required aria-required="true"' if req else ''
            typ = 'email' if 'email' in lab.lower() else ('tel' if 'phone' in lab.lower() else 'text')
            if f['kind'] == 'select':
                ctrl = f'<select id="{name}" name="{name}"{r}><option value="" selected disabled>Select…</option><option>Option to be confirmed</option></select>'
            elif f['kind'] == 'textarea' or 'tell us' in lab.lower():
                ctrl = f'<textarea id="{name}" name="{name}" rows="4"{r}></textarea>'
            elif 'supporting documents' in lab.lower():
                ctrl = f'<input id="{name}" name="{name}" type="file">'
            elif 'agree' in lab.lower() or 'send me' in lab.lower():
                out += f'<label class="check"><input type="checkbox" name="{name}"{r}><span>{labtxt}</span></label>'; continue
            else:
                ctrl = f'<input id="{name}" name="{name}" type="{typ}"{r} autocomplete="off">'
            full = ' field--full' if f['kind'] == 'textarea' or 'tell us' in lab.lower() or 'supporting' in lab.lower() else ''
            out += f'<div class="field{full}"><label for="{name}">{labtxt}</label>{ctrl}</div>'
        elif 'submit' in f:
            out += f'<div class="field field--full form-foot"><button class="btn btn-primary btn-wide" type="submit" data-magnetic><span class="btn-label">{E(arrowless(f["submit"]))}</span>{ARROW}</button><p class="form-msg" role="alert" hidden>Please complete the required fields.</p></div>'
        elif 'text' in f:
            t = f['text']
            if re.fullmatch(r'0\d', t): continue
            if 'Privacy Policy' in t:
                t2 = E(t).replace('Privacy Policy', '<a href="privacy.html">Privacy Policy</a>')
                out += f'<p class="field--full form-note">{t2}</p>'
            elif f.get('z', 14) >= 16 and f.get('w') in ('SemiBold', 'Medium'):
                out += f'<p class="field--full form-group">{E(t)}</p>'
            elif t.lower().startswith(('i agree', 'send me')):
                out += f'<label class="check field--full"><input type="checkbox"{" required" if "*" in t else ""}><span>{E(t)}</span></label>'
            else:
                out += f'<p class="field--full form-hint">{E(t)}</p>'
    return f'<form class="form" action="thank-you.html" method="get" novalidate data-form>{out}</form>'

# ---------- section layouts ----------
def split_head(blocks):
    """Return (head_blocks, rest) where head = leading eyebrow/h/p/crumb."""
    head = []; i = 0
    while i < len(blocks) and blocks[i][0] in ('eyebrow', 'h', 'p', 'crumb') and not (blocks[i][0] == 'p' and blocks[i][3] and head and any(h[0] == 'h' for h in head) and False):
        head.append(blocks[i]); i += 1
    return head, blocks[i:]

def section_html(s, idx, page, ctx):
    blocks = s['blocks']
    dark = s['dark']
    kinds = {b[0] for b in blocks}
    if not blocks: return ''
    sid = ''
    hname = next((clean(''.join(x[0] for x in b[2])) for b in blocks if b[0] == 'h'), '')
    if re.search(r'support across the full product', hname, re.I): sid = ' id="services"'
    if 'faq' in kinds: sid = ' id="faq"'
    if 'form' in kinds: sid = ' id="assessment"'

    # HERO
    if idx == 0:
        return hero_html(s, page, ctx)
    # CTA band
    if dark and kinds <= {'h', 'p', 'btn', 'link', 'eyebrow'}:
        return f'<section class="cta" data-dark{sid}><div class="cta-inner">{mesh()}<div class="cta-copy">{flow(blocks, True, ctx=ctx)}</div></div></section>'
    # FAQ
    if 'faq' in kinds:
        head, rest = split_head(blocks)
        faqs = [b for b in blocks if b[0] == 'faq']
        other = [b for b in rest if b[0] not in ('faq',)]
        return (f'<section class="sec"{sid}><div class="wrap faq-layout"><div class="faq-head" data-sticky>{flow(head + other, ctx=ctx)}</div>'
                f'<div>{faq_html([["faq", b[1], b[2]] for b in faqs])}</div></div></section>')
    # FORM section
    if 'form' in kinds:
        form = [b for b in blocks if b[0] == 'form']
        side = [b for b in blocks if b[0] != 'form']
        cls = 'sec sec--dark' if dark else 'sec'
        inner = f'<div class="wrap form-layout"><div class="form-side">{flow(side, dark, ctx=ctx)}</div><div class="form-card" data-reveal>{flow(form, ctx=ctx)}</div></div>'
        return f'<section class="{cls}"{sid}>' + (f'<div class="dark-shell">{mesh()}{inner}</div>' if dark else inner) + '</section>'
    head, rest = split_head(blocks)
    # split layout: checklist + image + side cards/features
    has_li = any(b[0] == 'li' for b in rest)
    has_side = [b for b in rest if b[0] in ('card', 'feature')]
    if has_li and has_side:
        left = [b for b in rest if b[0] in ('li', 'img', 'p', 'link', 'btn')]
        right = [b for b in rest if b[0] in ('card', 'feature')]
        body = (f'<div class="wrap split"><div class="split-main">{flow(head, dark, ctx=ctx)}{flow(left, dark, ctx=ctx)}</div>'
                f'<div class="split-side">{"".join(side_card(b, dark) for b in right)}</div></div>')
        return wrap_sec(body, dark, sid)
    if not head and any(b[0] == 'feature' for b in rest):
        feats = [b for b in rest if b[0] == 'feature']; imgs = [b for b in rest if b[0] == 'img']
        body = f'<div class="wrap features"><div class="features-grid{" features-grid--1" if len(feats) == 1 else ""}">{flow(feats, dark, ctx=ctx)}</div>{flow(imgs, dark, ctx=ctx)}</div>'
        return wrap_sec(body, dark, sid)
    # head layout: eyebrow+h left, lead right
    hh = [b for b in head if b[0] in ('eyebrow', 'h', 'crumb')]
    hp = [b for b in head if b[0] == 'p']
    headhtml = ''
    if hh or hp:
        headhtml = f'<header class="sec-head{" sec-head--split" if hp and hh else ""}"><div>{flow(hh, dark, ctx=ctx)}</div>' + (f'<div class="sec-head-aside">{flow(hp, dark, ctx=ctx)}</div>' if hp else '') + '</header>'
    rel = all(b[0] == 'card' and b[1]['kind'] == 'Link' for b in rest if b[0] == 'card') and any(b[0] == 'card' for b in rest) and not hp and len(hh) <= 1 and not any(b[0] == 'h' for b in head)
    cls_extra = ' sec--related' if rel else ''
    body = f'<div class="wrap">{headhtml}{flow(rest, dark, ctx=ctx)}</div>'
    return wrap_sec(body, dark, sid, cls_extra)

def side_card(b, dark):
    if b[0] == 'feature':
        return feature_html(b, dark, {})
    return card_html(b[1], 'card', dark)

def wrap_sec(body, dark, sid, extra=''):
    if dark:
        return f'<section class="sec sec--dark{extra}" data-dark{sid}><div class="dark-shell">{mesh()}{body}</div></section>'
    return f'<section class="sec{extra}"{sid}>{body}</section>'

def mesh():
    return '<div class="mesh" aria-hidden="true"><i></i><i></i><i></i></div><div class="grain" aria-hidden="true"></div>'


TICK = '<svg viewBox="0 0 12 12" aria-hidden="true"><path d="M2.5 6.2l2.3 2.3 4.7-5"/></svg>'
def stage_html(b, chips, notes):
    hdr, rows = b[1], b[2]
    hdr = [h if isinstance(h, list) else [h, 14, False] for h in hdr]
    meter_row = next((r for r in rows if r and re.fullmatch(r'\d+%', r[-1])), None)
    rows = [[x for x in r if x] for r in rows if r is not meter_row]
    rows = [r for r in rows if r]
    title = max(hdr, key=lambda h: h[1]); mono = next((h for h in hdr if h[2]), None)
    pills = [h for h in hdr if h is not title and h is not mono and len(h[0]) < 24]
    pct = int(meter_row[-1][:-1]) if meter_row else 0
    C = 2 * 3.14159 * 26
    ring = (f'<div class="ring" data-ring="{pct}" style="--c:{C:.1f}"><svg viewBox="0 0 64 64" aria-hidden="true">'
            '<defs><linearGradient id="rg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#1a6468"/><stop offset="1" stop-color="#8fc5c4"/></linearGradient></defs>'
            f'<circle cx="32" cy="32" r="26" class="ring-bg"/><circle cx="32" cy="32" r="26" class="ring-fg"/></svg>'
            f'<b data-count>{E(meter_row[-1]) if meter_row else ""}</b></div>') if meter_row else ''
    cur = next((i for i, r in enumerate(rows) if STATUS.get(r[-1].lower()) != 'ok'), len(rows))
    lis = ''
    for i, r in enumerate(rows):
        lab = r[0]; val = r[-1] if len(r) > 1 else ''
        st = STATUS.get(val.lower(), 'mono')
        state = 'done' if i < cur else ('now' if i == cur else 'next')
        node = TICK if state == 'done' else ''
        lis += (f'<li class="ptl-{state}" data-row><span class="ptl-node">{node}</span><span class="ptl-n mono">{i + 1:02d}</span>'
                f'<span class="ptl-l">{E(lab)}</span><span class="status status--{st}">{E(val)}</span></li>')
    chip_html = ''
    for i, c in enumerate(chips[:2]):
        num, tag, ttl, body = split_card(c[1])
        lab = ttl or tag or ''; sub = ' '.join(body)
        raw = c[1]['items'][0]['t'] if c[1]['items'] else ''
        if not sub and '\n' in raw:
            lab, sub = raw.split('\n', 1)[0].strip(), clean(raw.split('\n', 1)[1])
        chip_html += f'<div class="float-chip sc-{i}" data-chip><span class="fc-dot"></span><span><strong>{E(lab)}</strong>{("<small>" + E(sub) + "</small>") if sub else ""}</span></div>'
    note = clean(notes[0][1]) if notes else ''
    foot = f'<footer class="pcard-foot mono">{E(note)}</footer>' if note else ''
    top = (f'<span class="mono">{E(mono[0])}</span>' if mono else '') + ''.join(f'<span class="pill pill--teal">{E(p[0])}</span>' for p in pills)
    return (f'<div class="hero-visual hero-stage" data-stage><div class="stage-rig" data-rig><div class="stage-shadow" aria-hidden="true"></div>'
            f'<article class="pcard" aria-label="{E(note or title[0])}"><div class="pcard-sheen" aria-hidden="true"></div>'
            f'<header class="pcard-head"><div class="pcard-top">{top}</div><div class="pcard-title"><div><strong>{E(title[0])}</strong>'
            f'<span class="pcard-sub">{E(meter_row[0]) if meter_row else ""}</span></div>{ring}</div></header>'
            f'<ol class="ptl" data-ptl style="--cur:{cur}"><span class="ptl-rail" aria-hidden="true"><span class="ptl-fill"></span><span class="ptl-packet"></span></span>{lis}</ol>'
            f'{("<footer class=\"pcard-foot mono\">" + E(note) + "</footer>") if note else ""}</article>{chip_html}</div></div>')

def hero_html(s, page, ctx):
    blocks = s['blocks']
    copy = []; visual = []; strip = []
    for b in blocks:
        if b[0] in ('panel', 'rung', 'img'):
            visual.append(b)
        elif b[0] == 'card' and b[1]['kind'] in ('Chip', 'Floating card', 'Badge', 'Callout', 'Node'):
            visual.append(b)
        elif b[0] == 'card':
            strip.append(b)
        elif b[0] == 'p' and b[3] and b[2] <= 12 and any(v[0] in ('panel', 'img', 'rung') for v in visual):
            visual.append(b)
        else:
            copy.append(b)
    # trust strip: p blocks after the buttons become tiles
    bi = max([i for i, b in enumerate(copy) if b[0] == 'btn'] or [-1])
    if bi >= 0 and page['num'] not in ('07', '16'):
        tail = copy[bi + 1:]
        if len(tail) >= 4 and all(b[0] == 'p' for b in tail):
            copy = copy[:bi + 1]
            tiles = []
            for b in tail:
                if b[4] in ('SemiBold', 'Bold', 'Medium') or not tiles or len(tiles[-1]) == 2:
                    tiles.append([clean(b[1])])
                else:
                    tiles[-1].append(clean(b[1]))
            strip = [['card', {'kind': 'Tile', 'img': None, 'links': [], 'dark': False, 'items': [{'t': t[0], 'z': 16, 'w': 'SemiBold', 'mono': False}] + ([{'t': t[1], 'z': 14, 'w': 'Regular', 'mono': False}] if len(t) > 1 else [])}] for t in tiles]
    # article-style hero (07/16): trailing p pairs become a meta timeline
    meta = ''
    if page['num'] in ('07', '16'):
        firsth = next((i for i, b in enumerate(copy) if b[0] == 'h'), -1)
        after = copy[firsth + 1:]
        lead = next((b for b in after if b[0] == 'p'), None)
        li = after.index(lead) if lead else -1
        pairs = [b for b in after[li + 1:] if b[0] in ('p', 'h')]
        copy = copy[:firsth + 1] + ([lead] if lead else []) + [b for b in after[li + 1:] if b[0] not in ('p', 'h')]
        val = lambda b: b[1] if b[0] == 'p' else clean(''.join(x[0] for x in b[2]))
        rows = [[val(pairs[i]), val(pairs[i + 1])] for i in range(0, len(pairs) - 1, 2)]
        if rows:
            visual = [['panel', [], rows, True]] + visual
    vis = ''
    chips = [b for b in visual if b[0] == 'card' and b[1]['kind'] in ('Chip', 'Floating card', 'Badge')]
    callouts = [b for b in visual if b[0] == 'card' and b[1]['kind'] == 'Callout']
    nodes = [b for b in visual if b[0] == 'card' and b[1]['kind'] == 'Node']
    imgs = [b for b in visual if b[0] == 'img']
    panels = [b for b in visual if b[0] == 'panel']
    rungs = [b for b in visual if b[0] == 'rung']
    notes = [b for b in visual if b[0] == 'p']
    if panels or rungs or imgs or nodes or callouts:
        inner = ''
        if panels: inner += panel_html(panels[0])
        if rungs: inner += f'<div class="panel panel--dark panel--rungs" data-panel>{rungs_html(rungs)}</div>'
        if imgs and not panels:
            inner += f'<div class="hero-img" data-parallax><img src="assets/img/{img_file(imgs[0][1])}" alt="" fetchpriority="high"></div>'
        if nodes:
            ns = ''.join(f'<li data-row><span class="mono">{E(split_card(n[1])[1] or split_card(n[1])[0] or "")}</span><strong>{E(split_card(n[1])[2] or "")}</strong></li>' for n in nodes)
            inner += f'<ol class="flow-nodes" data-panel>{ns}</ol>'
        for i, c in enumerate(chips + callouts):
            num, tag, title, body = split_card(c[1])
            lab = title or tag or ''
            sub = ' '.join(body)
            raw = c[1]['items'][0]['t'] if c[1]['items'] else ''
            if not sub and '\n' in raw:
                lab, sub = raw.split('\n', 1)[0].strip(), clean(raw.split('\n', 1)[1])
            if c[1]['kind'] == 'Callout':
                lab, sub = (tag or title or ''), (title if tag else ' '.join(body))
            inner += f'<div class="float-chip fc-{i}" data-float><span class="fc-dot"></span><span><strong>{E(lab)}</strong>{("<small>" + E(sub) + "</small>") if sub else ""}</span></div>'
        for n in notes: inner += f'<p class="mono-note hero-note">{E(clean(n[1]))}</p>'
        if page['num'] == '01' and panels:
            vis = stage_html(panels[0], chips, notes)
        else:
            vis = f'<div class="hero-visual">{inner}</div>'
    strip_html = ''
    if strip:
        cs = [b[1] for b in strip]
        if all(c['kind'] in ('Stp',) for c in cs):
            strip_html = f'<div class="hero-strip">{render_cards(strip, True)}</div>'
        else:
            strip_html = f'<div class="hero-strip">{render_cards(strip, True)}</div>'
    copy_html = flow(copy, True, ctx=ctx)
    flowc = '<canvas class="hero-flow" data-flow aria-hidden="true"></canvas>' if 'data-stage' in vis else ''
    cls = ' hero--solo' if not vis else (' hero--path' if flowc else '')
    return (f'<section class="hero{cls}" data-dark><div class="hero-shell">{mesh()}{flowc}<div class="wrap hero-grid">'
            f'<div class="hero-copy">{copy_html}</div>{vis}</div>{("<div class=wrap>" + strip_html + "</div>") if strip_html else ""}'
            f'<div class="scroll-cue" aria-hidden="true"><span></span></div></div></section>')

# ---------- special pages ----------
def article_body(s, page, ctx):
    """Article / legal body: sticky TOC + prose built from blocks."""
    blocks = s['blocks']
    heads = [clean(''.join(x[0] for x in b[2])) for b in blocks if b[0] == 'h' and b[1] in ('2',)]
    if not heads:
        heads = [clean(''.join(x[0] for x in b[2])) for b in blocks if b[0] == 'h']
    toc_labels = set(heads)
    content = []; aside = []
    i = 0
    # sidebar CTA = trailing h + p + btn + link group after prose; detect by "Related service" link etc.
    for b in blocks:
        if b[0] in ('link', 'btn') and arrowless(clean(b[1])) in toc_labels: continue
        if b[0] == 'p' and clean(b[1]) in ('On this page',): continue
        if b[0] == 'p' and clean(b[1]) in toc_labels: continue
        content.append(b)
    # move CTA (last heading with button) to aside
    # contact box (p 'Contact' + link) goes to the end of the prose
    contact = []
    for j, b in enumerate(content):
        if b[0] == 'p' and clean(b[1]) == 'Contact' and j + 1 < len(content) and content[j + 1][0] == 'link':
            contact = [b, content[j + 1]]; content = content[:j] + content[j + 2:]; break
    htext = lambda b: clean(''.join(x[0] for x in b[2]))
    toc_idx = [i for i, b in enumerate(content) if b[0] == 'h' and htext(b) in toc_labels]
    last_toc = max(toc_idx) if toc_idx else -1
    cand = [i for i, b in enumerate(content) if i > last_toc and b[0] == 'h' and htext(b) not in toc_labels]
    cut = cand[0] if cand else None
    if cut is not None:
        aside = content[cut:]; content = content[:cut]
        aside = [(['btn', b[1], b[2]] if b[0] == 'link' and not clean(b[1]).startswith('Related service') else b) for b in aside]
    content += contact
    aside = [(['link', clean(b[1]).replace('Related service', '').strip(), b[2]] if b[0] == 'btn' and clean(b[1]).startswith('Related service') else b) for b in aside]
    rel = [b for b in aside if b[0] == 'link']
    aside = [b for b in aside if b[0] != 'link'] + rel
    def slug(t): return re.sub(r'[^a-z0-9]+', '-', t.lower()).strip('-')
    out = ''
    for t, bs in group(content):
        if t == 'h':
            for b in bs:
                ht = clean(''.join(x[0] for x in b[2]))
                if ht in toc_labels:
                    out += f'<h2 id="{slug(ht)}" class="prose-h" data-split>{heading_html(b[2])}</h2>'
                else:
                    out += f'<h3 class="prose-h3">{heading_html(b[2])}</h3>'
        elif t == 'eyebrow':
            for b in bs: out += f'<span class="pill">{E(b[1])}</span>'
        elif t == 'p' and len(bs) == 1 and clean(bs[0][1]) == 'Contact':
            out += '<h3 class="prose-h3">Contact</h3>'
        elif t == 'link':
            for b in bs:
                lab = clean(b[1])
                parts = [p.strip() for p in re.split(r'\s*↗\s*', lab) if p.strip()]
                if lab.startswith('legal@nuvior.com'):
                    out += '<ul class="contact-list"><li><a href="mailto:legal@nuvior.com">legal@nuvior.com</a></li><li><a href="tel:+14162241818,1001">416-224-1818 Ext. 1001</a></li><li>Toronto, Ontario (Head Office)</li></ul>'
                elif len(parts) > 1 or lab.startswith(('Health Canada', 'Canada Gazette')):
                    out += '<ul class="sources">' + ''.join(f'<li><a href="#" data-todo="source-url">{E(p)}{EXT}</a></li>' for p in parts) + '</ul>'
                else:
                    out += f'<p>{tlink(lab)}</p>'
        else:
            out += flow(bs, ctx=ctx)
    # glance cards: wrap consecutive eyebrow+h3+p groups? keep simple
    toc = ''.join(f'<li><a href="#{slug(h)}">{E(h)}</a></li>' for h in heads)
    asidehtml = f'<div class="aside-cta" data-reveal>{flow(aside, True, ctx=ctx)}</div>' if aside else ''
    return (f'<section class="sec sec--article"><div class="wrap article"><nav class="toc" aria-label="On this page" data-toc><p class="mono">On this page</p><ol>{toc}</ol></nav>'
            f'<div class="prose">{out}</div><aside class="article-aside">{asidehtml}</aside></div></section>')

def calendar_html(s):
    ps = [clean(b[1]) for b in s['blocks'] if b[0] == 'p']
    head_b = [b for b in s['blocks'] if b[0] in ('eyebrow', 'h')]
    month = next((p for p in ps if re.fullmatch(r'[A-Z][a-z]+ \d{4}', p)), 'October 2026')
    days = [p for p in ps if re.fullmatch(r'\d{1,2}', p)]
    slots = [p for p in ps if re.fullmatch(r'\d{1,2}:\d{2} [ap]m', p)]
    label = next((p for p in ps if 'Eastern Time' in p), '')
    lead = next((p for p in ps if len(p) > 40), '')
    wk = ''.join(f'<span>{d}</span>' for d in ['MON', 'TUE', 'WED', 'THU', 'FRI'])
    ds = ''.join(f'<button type="button" class="day{" is-sel" if d == "7" else ""}" data-day="{d}">{d}</button>' for d in days)
    ss = ''.join(f'<button type="button" class="slot{" is-sel" if i == 1 else ""}">{E(t)}</button>' for i, t in enumerate(slots))
    return (f'<section class="sec"><div class="wrap cal-layout"><div>{flow(head_b)}<p class="lead" data-reveal>{E(lead)}</p></div>'
            f'<div class="cal" data-cal data-month="{E(month)}" data-reveal><div class="cal-month"><div class="cal-top"><strong>{E(month)}</strong><span class="mono">30-min call</span></div><div class="cal-wk">{wk}</div><div class="cal-days">{ds}</div></div>'
            f'<div class="cal-slots"><strong class="cal-label">{E(label)}</strong>{ss}</div></div></div><div class="toast" role="status" hidden></div></section>')

# ---------- page shell ----------
NAV = [('Services', 'services'), ('Product Types', 'products'), ('Resources', 'resources'), ('Training', None), ('About', None)]
MENUS = {
    'services': [('regulatory-strategy.html', 'Regulatory Strategy & Roadmap', 'A Canada Market Entry Roadmap for one product.'),
                 ('medical-device-licensing.html', 'Medical Device Licensing', 'MDL applications for Class II–IV devices.'),
                 ('mdel-importer.html', 'MDEL & Importer', 'Canadian establishment licensing and importer options.'),
                 ('quality-systems.html', 'Quality Systems', 'ISO 13485 and MDSAP readiness.'),
                 ('readiness-reviews.html', 'Readiness Reviews', 'Find the gaps before the regulator does.'),
                 ('post-market.html', 'Post-Market Compliance', 'Renewals, reporting and recall readiness.')],
    'products': [('medical-devices.html', 'Medical Devices', 'Class I–IV pathway, MDL and MDEL requirements.'),
                 ('cosmetics.html', 'Cosmetics', 'Ingredients, labelling, claims and Cosmetic Notification.')],
    'resources': [('insights.html', 'Regulatory Intelligence', 'Practical updates on Canadian requirements.'),
                  ('insights-mdel-phase-2.html', 'MDEL Phase 2 is now in force', 'What importers and distributors need to know.'),
                  ('timelines-fees.html', 'Timelines & Fees', 'Where to find current Health Canada information.'),
                  ('beyond-the-licence.html', 'Beyond the licence', 'Distribution and education discussions.')],
}
_SVG = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', 'img', 'nuvior-logo.svg')).read()
LOGO = ('<svg class="brand-logo" viewBox="0 0 112 24" fill="currentColor" role="img" aria-label="NUVIOR">'
        + re.sub(r'\s+', ' ', ''.join(re.findall(r'<path[^>]*/>', _SVG, re.S)).replace(' fill="black"', '')) + '</svg>')

def header_html(cur):
    items = ''
    for label, key in NAV:
        if key:
            menu = ''.join(f'<li><a href="{h}"><strong>{E(t)}</strong><span>{E(d)}</span></a></li>' for h, t, d in MENUS[key])
            active = ' is-current' if any(h == cur for h, _, _ in MENUS[key]) else ''
            items += (f'<li class="nav-item has-menu{active}"><button class="nav-link" aria-expanded="false" aria-controls="m-{key}">{label}<svg viewBox="0 0 10 10" aria-hidden="true"><path d="M2 3.5L5 6.5L8 3.5"/></svg></button>'
                      f'<div class="mega" id="m-{key}"><ul class="mega-list{" mega-list--2" if len(MENUS[key]) > 3 else ""}">{menu}</ul></div></li>')
        else:
            h = 'training.html' if label == 'Training' else 'about.html'
            items += f'<li class="nav-item{" is-current" if h == cur else ""}"><a class="nav-link" href="{h}">{label}</a></li>'
    mob = ''
    for key in ('services', 'products', 'resources'):
        mob += f'<p class="mono">{dict((k, l) for l, k in NAV if k)[key]}</p>' + ''.join(f'<a href="{h}">{E(t)}</a>' for h, t, _ in MENUS[key])
    mob += '<p class="mono">Company</p><a href="training.html">Training</a><a href="about.html">About</a><a href="book-an-assessment.html">Contact</a>'
    return (f'<header class="site-header" data-header><div class="header-inner"><a class="brand" href="index.html" aria-label="NUVIOR Regulatory home"><span class="brand-name">{LOGO}</span><span class="brand-sub">Regulatory</span></a>'
            f'<nav class="nav" aria-label="Primary"><ul>{items}</ul></nav>'
            f'<a class="btn btn-dark btn-sm header-cta" href="book-an-assessment.html" data-magnetic><span class="btn-label">Book an Assessment</span>{ARROW}</a>'
            f'<button class="burger" aria-label="Open menu" aria-expanded="false" aria-controls="mobile-menu"><span></span><span></span></button></div></header>'
            f'<div class="mobile-menu" id="mobile-menu" hidden><div class="mobile-menu-inner">{mob}<a class="btn btn-primary" href="book-an-assessment.html"><span class="btn-label">Book an Assessment</span>{ARROW}</a></div></div>')

FOOT_COLS = [('Services', [('Regulatory Strategy', 'regulatory-strategy.html'), ('Medical Device Licensing', 'medical-device-licensing.html'), ('MDEL & Importer', 'mdel-importer.html'), ('Quality Systems', 'quality-systems.html'), ('Readiness Reviews', 'readiness-reviews.html'), ('Labelling & Claims', 'readiness-reviews.html'), ('Post-Market', 'post-market.html')]),
             ('Product Types', [('Medical Devices', 'medical-devices.html'), ('Cosmetics', 'cosmetics.html')]),
             ('Resources', [('Regulatory Intelligence', 'insights.html'), ('Guides', '#'), ('Timelines & Fees', 'timelines-fees.html'), ('FAQ', 'index.html#faq'), ('Training', 'training.html')]),
             ('Company', [('About', 'about.html'), ('Case Studies', '#'), ('Contact', 'book-an-assessment.html')])]
def footer_html():
    cols = ''.join(f'<div class="f-col"><p class="mono">{t}</p><ul>' + ''.join(f'<li><a href="{h}"{" data-todo" if h == "#" else ""}>{E(l)}</a></li>' for l, h in links) + '</ul></div>' for t, links in FOOT_COLS)
    return (f'<footer class="site-footer"><div class="wrap"><div class="f-top"><div class="f-brand"><a class="brand brand--light" href="index.html"><span class="brand-name">{LOGO}</span><span class="brand-sub">Regulatory</span></a>'
            f'<p>Regulatory strategy, licensing and market access for Canada.</p><ul class="f-contact"><li>Toronto, Ontario (Head Office)</li><li><a href="mailto:legal@nuvior.com">legal@nuvior.com</a></li><li><a href="tel:+14162241818,1001">416-224-1818 Ext. 1001</a></li></ul></div>{cols}</div>'
            f'<p class="f-disclaimer">Information on this site is general in nature and is not legal or regulatory advice. Requirements change — confirm with Health Canada or book an assessment.</p>'
            f'<div class="f-bottom"><p>© 2026 NUVIOR Medical Innovation</p><ul class="f-legal"><li><a href="privacy.html">Privacy</a></li><li><a href="terms.html">Terms</a></li><li><a href="accessibility.html">Accessibility</a></li></ul>'
            f'<ul class="f-ext"><li><a href="https://nuvior.com/" target="_blank" rel="noopener">nuvior.com ↗</a></li><li><a href="https://shop.nuvior.com/" target="_blank" rel="noopener">shop.nuvior.com ↗</a></li><li><a href="{ACADEMY}" target="_blank" rel="noopener">academy.nuvior.com ↗</a></li></ul></div></div>'
            f'<div class="f-word" aria-hidden="true" data-footer-word>NUVIOR Regulatory</div></footer>')

TITLES = {'01': 'Regulatory & market access for Canada', '02': 'Regulatory Strategy & Canada Market Entry Roadmap', '03': 'Medical Device Licensing', '04': 'MDEL & Canadian Importer', '05': 'Readiness Reviews', '06': 'Cosmetics', '07': 'MDEL Phase 2 is now in force', '08': 'Book an Assessment', '09': 'Thank you', '10': 'Aptos training', '11': 'Quality Systems', '12': 'Post-Market Compliance', '13': 'Medical Devices', '14': 'Beyond the licence', '15': 'Regulatory Intelligence', '16': 'Timelines & Fees', '17': 'About', '18': 'Privacy Policy', '19': 'Terms of Use', '20': 'Accessibility', '21': 'Page not found'}

def page_html(p):
    ctx = {}
    secs = p['sections']; num = p['num']
    body = ''
    if num in ('07', '16', '18', '19', '20'):
        hero = secs[0]
        body += hero_html(hero, p, ctx)
        rest = [s for s in secs[1:] if s['blocks']]
        for s in rest:
            if all(b[0] == 'img' for b in s['blocks']):
                body += f'<section class="sec sec--tight"><div class="wrap">{flow(s["blocks"], ctx=ctx)}</div></section>'
            else:
                body += article_body(s, p, ctx)
    elif num == '08':
        crumbs = [b for s in secs for b in s['blocks'] if b[0] == 'crumb']
        main = [s for s in secs if any(b[0] == 'form' for b in s['blocks'])][0]
        blocks = crumbs + main['blocks']
        body += f'<section class="sec sec--form-page"><div class="wrap form-layout form-layout--page"><div class="form-side form-side--dark" data-dark>{mesh()}<div class="form-side-inner">{flow([b for b in blocks if b[0] != "form"], True, ctx=ctx)}</div></div><div class="form-card" data-reveal>{flow([b for b in blocks if b[0] == "form"], ctx=ctx)}</div></div></section>'
    else:
        for i, s in enumerate(secs):
            if num == '09' and i == 1:
                body += calendar_html(s); continue
            body += section_html(s, i, p, ctx)
    flowjs = '\n<script src="assets/js/flow.js" defer></script>' if 'data-flow' in body else ''
    desc = 'NUVIOR Regulatory supports medical device and cosmetic manufacturers with regulatory strategy, licensing, quality systems and post-market compliance.'
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<meta name="description" content="{E(desc)}">
<meta name="theme-color" content="#1d1c1a">
<title>{E(TITLES[num])} · NUVIOR Regulatory</title>
<link rel="stylesheet" href="assets/css/main.css">
<script>document.documentElement.classList.add('js')</script>
</head>
<body data-page="{num}">
<a class="skip" href="#main">Skip to content</a>
<div class="loader" aria-hidden="true"><div class="loader-mark">{LOGO}</div></div>
{header_html(p["file"])}
<main id="main">
{body}
</main>
{footer_html()}
<div class="cursor" aria-hidden="true"><span class="cursor-dot"></span><span class="cursor-ring"><em></em></span></div>
<script src="assets/js/vendor/lenis.min.js" defer></script>
<script src="assets/js/vendor/gsap.min.js" defer></script>
<script src="assets/js/vendor/ScrollTrigger.min.js" defer></script>
<script src="assets/js/vendor/SplitText.min.js" defer></script>
<script src="assets/js/main.js" defer></script>{flowjs}
<script src="assets/js/smart.js" defer></script>
</body>
</html>
'''

# ---------- write ----------
if os.path.exists(OUT):
    for f in os.listdir(OUT):
        if f.endswith('.html'): os.remove(os.path.join(OUT, f))
os.makedirs(OUT, exist_ok=True)
for p in pages:
    open(os.path.join(OUT, p['file']), 'w').write(page_html(p))
print('built', len(pages))
