"""Builds the market section of the site from _build/market_content.py.

Run from the repo root:  python3 _build/market_pages.py

What it does (safe to run repeatedly):
  1. Writes one page per new menu topic (ca-*, us-*, intl-*) and the three market hubs.
  2. Rebuilds the primary navigation, the mobile menu and the footer "Markets" column on every page.
  3. Points the former Services pages at their market (breadcrumbs) and adds the MDSAP section to Quality Systems.
  4. Adds the "Where are you selling?" chooser to the home page.
The market overview pages are searchable directories of every page in that market.
The shared page shell (head, header, footer, scripts) is taken from cosmetics.html.
"""
import glob, os, re, sys
from html import escape

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, '_build'))
os.chdir(ROOT)
from market_content import MARKETS, all_topics, by_slug  # noqa: E402

SLUGS = by_slug()

# ----------------------------------------------------------------------------------------------- icons & flags
def _ic(d):
    return ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" '
            f'stroke-linejoin="round" aria-hidden="true">{d}</svg>')

ICONS = {
    'device': _ic('<path d="M3 12h4l2-5 4 10 2-5h6"/>'),
    'leaf': _ic('<path d="M5 19c0-8 5-13 14-14-1 9-6 14-14 14z"/><path d="M5 19l7-7"/>'),
    'food': _ic('<path d="M4 11h16a8 8 0 0 1-16 0z"/><path d="M9 7c0-1.5 1-2 1-3.5M13 7c0-1.5 1-2 1-3.5"/>'),
    'pill': _ic('<rect x="3" y="8.5" width="18" height="7" rx="3.5" transform="rotate(-35 12 12)"/><path d="M9.5 8.5l5 7"/>'),
    'drop': _ic('<path d="M12 3.5s6 6.2 6 10.5a6 6 0 0 1-12 0c0-4.3 6-10.5 6-10.5z"/>'),
    'spray': _ic('<rect x="7" y="9" width="8" height="12" rx="2"/><path d="M9 9V6h4v3M13 6h3M18 4.5v.01M20 7v.01M18 9.5v.01"/>'),
    'compass': _ic('<circle cx="12" cy="12" r="8.5"/><path d="M15.5 8.5l-2 5-5 2 2-5z"/>'),
    'doc': _ic('<path d="M7 3h7l4 4v14H7z"/><path d="M14 3v4h4M10 12h5M10 16h5"/>'),
    'building': _ic('<path d="M4 21V8l8-5 8 5v13"/><path d="M9 21v-6h6v6M4 21h16"/>'),
    'flask': _ic('<path d="M10 3v6l-5 9a2 2 0 0 0 1.8 3h10.4a2 2 0 0 0 1.8-3l-5-9V3M9 3h6M7.5 15h9"/>'),
    'cycle': _ic('<path d="M20 12a8 8 0 0 1-14 5.3M4 12a8 8 0 0 1 14-5.3"/><path d="M18 3v4h-4M6 21v-4h4"/>'),
    'tag': _ic('<path d="M3 12V4h8l10 10-8 8z"/><circle cx="7.5" cy="8.5" r="1.2"/>'),
    'badge': _ic('<circle cx="12" cy="9" r="4"/><path d="M5 21c1-4 4-6 7-6s6 2 7 6"/>'),
    'list': _ic('<rect x="4" y="3" width="16" height="18" rx="2"/><path d="M8 8h8M8 12h8M8 16h5"/>'),
    'barcode': _ic('<path d="M4 5v14M7 5v14M10 5v14M14 5v14M17 5v14M20 5v14"/>'),
    'box': _ic('<path d="M3 7.5L12 3l9 4.5v9L12 21l-9-4.5z"/><path d="M3 7.5l9 4.5 9-4.5M12 12v9"/>'),
    'check': _ic('<path d="M7 3h7l4 4v14H7z"/><path d="M9.5 14l2 2 4-4.5"/>'),
    'star': _ic('<path d="M12 3.5l2.6 5.3 5.9.9-4.3 4.1 1 5.8L12 16.9l-5.2 2.7 1-5.8L3.5 9.7l5.9-.9z"/>'),
    'chat': _ic('<path d="M4 5h16v11H9l-5 4z"/><path d="M8 9h8M8 12h5"/>'),
    'layers': _ic('<path d="M12 3l9 5-9 5-9-5z"/><path d="M3 13l9 5 9-5"/>'),
    'capsule': _ic('<rect x="8" y="2.5" width="8" height="19" rx="4"/><path d="M8 12h8"/>'),
    'sparkle': _ic('<path d="M12 3v4M12 17v4M3 12h4M17 12h4M6 6l2.5 2.5M15.5 15.5L18 18M6 18l2.5-2.5M15.5 8.5L18 6"/>'),
    'shield': _ic('<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M8.5 12l2.5 2.5 4.5-5"/>'),
    'globe': _ic('<circle cx="12" cy="12" r="8.5"/><path d="M3.5 12h17M12 3.5c2.5 2.5 3.5 5.5 3.5 8.5s-1 6-3.5 8.5c-2.5-2.5-3.5-5.5-3.5-8.5s1-6 3.5-8.5z"/>'),
    'flag': _ic('<path d="M5 21V4M5 4h12l-2 4 2 4H5"/>'),
    'route': _ic('<circle cx="6" cy="18" r="2"/><circle cx="18" cy="6" r="2"/><path d="M8 18h6a3 3 0 0 0 0-6h-4a3 3 0 0 1 0-6h6"/>'),
}

MAPLE = ('m4890 4430-45-863a95 95 0 0 1 111-98l859 151-116-320a65 65 0 0 1 20-73l941-762-212-99a65 65 0 0 1-34-79l186-572-542 115'
         'a65 65 0 0 1-73-38l-105-247-423 454a65 65 0 0 1-111-57l204-1052-327 189a65 65 0 0 1-91-27l-332-652-332 652a65 65 0 0 1-91 27'
         'l-327-189 204 1052a65 65 0 0 1-111 57l-423-454-105 247a65 65 0 0 1-73 38l-542-115 186 572a65 65 0 0 1-34 79l-212 99 941 762'
         'a65 65 0 0 1 20 73l-116 320 859-151a95 95 0 0 1 111 98l-45 863z')

def _us_flag():
    stripes = ''.join(f'<rect y="{i * 300}" width="7410" height="300" fill="#B31942"/>' for i in range(0, 13, 2))
    stars = ''
    for r in range(9):
        y = 210 * (r + 1)
        xs = [247 * (2 * k + 1) for k in range(6)] if r % 2 == 0 else [494 * (k + 1) for k in range(5)]
        stars += ''.join(f'<circle cx="{x}" cy="{y}" r="78"/>' for x in xs)
    return ('<svg class="flag-svg" viewBox="0 0 7410 3900" preserveAspectRatio="none" aria-hidden="true">'
            f'<rect width="7410" height="3900" fill="#fff"/>{stripes}<rect width="2964" height="2100" fill="#0A3161"/><g fill="#fff">{stars}</g></svg>')

FLAG_SVG = {
    'ca': ('<svg class="flag-svg" viewBox="0 0 9600 4800" aria-hidden="true"><rect width="9600" height="4800" fill="#D52B1E"/>'
           f'<rect x="2400" width="4800" height="4800" fill="#fff"/><path fill="#D52B1E" d="{MAPLE}"/></svg>'),
    'us': _us_flag(),
    'intl': ('<svg class="flag-svg" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="12" fill="#1a6468"/>'
             '<g fill="none" stroke="#fff" stroke-width="1.3"><circle cx="12" cy="12" r="7"/><path d="M5 12h14M12 5c2 2 3 4.5 3 7s-1 5-3 7c-2-2-3-4.5-3-7s1-5 3-7z"/></g></svg>'),
}

STAR = 'M50 4l13.5 27.4 30.2 4.4-21.9 21.3 5.2 30.1L50 73.1 22.9 87.2l5.2-30.1L6.3 35.8l30.2-4.4z'
# large faded marks for the menu cards and market heroes
WATERMARK = {
    'ca': f'<svg viewBox="2900 300 3800 4200" aria-hidden="true"><path fill="currentColor" d="{MAPLE}"/></svg>',
    'us': f'<svg viewBox="0 0 100 92" aria-hidden="true"><path fill="currentColor" d="{STAR}"/></svg>',
    'intl': ('<svg viewBox="0 0 100 100" aria-hidden="true"><g fill="none" stroke="currentColor" stroke-width="1.4"><circle cx="50" cy="50" r="46"/>'
             '<ellipse cx="50" cy="50" rx="20" ry="46"/><ellipse cx="50" cy="50" rx="36" ry="46"/><path d="M4 50h92M10 28h80M10 72h80"/></g></svg>'),
}

def wm(key, cls):
    return f'<span class="{cls}" aria-hidden="true">{WATERMARK[key]}</span>'

def flag(key, cls=''):
    return f'<span class="flag flag--{key}{(" " + cls) if cls else ""}">{FLAG_SVG[key]}</span>'

CHEV = '<svg viewBox="0 0 10 10" aria-hidden="true"><path d="M2 3.5L5 6.5L8 3.5"/></svg>'
ARROW = '<svg class="i-arrow" viewBox="0 0 16 16" aria-hidden="true"><path d="M3 8h10M9 4l4 4-4 4"/></svg>'

def btn(cls, href, label):
    return f'<a class="btn {cls}" href="{href}"><span class="btn-label">{label}</span>{ARROW}</a>'

def e(s):
    return escape(s, quote=False)

# ----------------------------------------------------------------------------------------------- navigation
def mega(key):
    m = MARKETS[key]
    title, desc = m['feature']
    cols, n = '', 0
    for gname, topics in m['groups']:
        lis = ''
        for t in topics:
            lis += (f'<li style="--i:{n}"><a href="{t["slug"]}"><span class="mk-ic">{ICONS[t["icon"]]}</span>'
                    f'<span class="mk-t"><b>{e(t["nav"])}</b><small>{e(t["blurb"])}</small></span></a></li>')
            n += 1
        cols += f'<div class="mk-col"><p class="mk-h">{e(gname)}</p><ul>{lis}</ul></div>'
    feature = (f'<a class="mk-feature" href="{m["hub"]}">{wm(key, "mk-wm")}<span class="mk-flagrow">{flag(key, "flag--lg")}<span class="mk-code">{m["code"]}</span></span>'
               f'<span class="mk-agency">{e(m["regulator"])}</span><strong>{e(title)}</strong><span class="mk-desc">{e(desc)}</span>'
               f'<span class="mk-go">{e(m["name"])} overview<i aria-hidden="true">→</i></span></a>')
    return (f'<li class="nav-item has-menu has-mega"><button class="nav-link" aria-expanded="false" aria-controls="m-{key}">{m["menu"]}{CHEV}</button>'
            f'<div class="mega mega--market" id="m-{key}"><div class="mk-panel mk-panel--{len(m["groups"])}">{feature}{cols}</div></div></li>')

RESOURCES = ('<li class="nav-item has-menu"><button class="nav-link" aria-expanded="false" aria-controls="m-resources">Resources' + CHEV + '</button><div class="mega" id="m-resources"><ul class="mega-list mega-list--2">'
             '<li><a href="insights-mdel-phase-2.html"><strong>MDEL Phase 2 is now in force</strong><span>What importers and distributors need to know.</span></a></li>'
             '<li><a href="timelines-fees.html"><strong>Timelines &amp; Fees</strong><span>Where to find current Health Canada information.</span></a></li>'
             '<li><a href="beyond-the-licence.html"><strong>Beyond the licence</strong><span>Distribution and education discussions.</span></a></li>'
             '<li><a href="training.html"><strong>Training</strong><span>Practitioner education through NUVIOR Academy.</span></a></li></ul></div></li>')
ABOUT = '<li class="nav-item"><a class="nav-link" href="about.html">About</a></li>'

RESOURCE_PAGES = {'insights-mdel-phase-2.html', 'timelines-fees.html', 'beyond-the-licence.html', 'training.html'}
ORDER = ['ca', 'us', 'intl']

def market_of(page):
    for key in ORDER:
        if page == MARKETS[key]['hub']:
            return key
    hit = SLUGS.get(page)
    return hit[0] if hit else None

def nav_for(page):
    items = [mega(k) for k in ORDER] + [RESOURCES, ABOUT]
    if page in RESOURCE_PAGES: cur = 3
    elif page == 'about.html': cur = 4
    else:
        mk = market_of(page)
        cur = ORDER.index(mk) if mk else None
    if cur is not None:
        items[cur] = items[cur].replace('<li class="nav-item', '<li class="nav-item is-current', 1)
    return '<nav class="nav" aria-label="Primary"><ul>' + ''.join(items) + '</ul></nav>'

def mobile_menu():
    out = '<div class="mobile-menu-inner"><p class="mono">Markets</p>'
    out += ''.join(f'<a href="{MARKETS[k]["hub"]}">{MARKETS[k]["name"]}</a>' for k in ORDER)
    out += '<p class="mono">Canada · products</p>' + ''.join(f'<a href="{t["slug"]}">{e(t["nav"])}</a>' for t in MARKETS['ca']['groups'][0][1])
    out += '<p class="mono">Canada · licences</p>' + ''.join(f'<a href="{t["slug"]}">{e(t["nav"])}</a>' for t in MARKETS['ca']['groups'][1][1])
    us_pick = ['us-fda-agent.html', 'us-registration-listing.html', 'us-510k.html', 'us-dietary-supplements.html', 'us-cosmetics-mocra.html']
    out += '<p class="mono">United States</p>' + ''.join(f'<a href="{s}">{e(SLUGS[s][1]["nav"])}</a>' for s in us_pick)
    out += ('<p class="mono">Resources</p><a href="insights-mdel-phase-2.html">MDEL Phase 2 update</a><a href="timelines-fees.html">Timelines &amp; Fees</a><a href="beyond-the-licence.html">Beyond the licence</a><a href="training.html">Training</a>'
            '<p class="mono">Company</p><a href="about.html">About</a><a href="book-an-assessment.html">Contact</a>')
    return out

FOOT_MARKETS = ('<div class="f-col"><p class="mono">Markets</p><ul>' + ''.join(f'<li><a href="{MARKETS[k]["hub"]}">{MARKETS[k]["name"]}</a></li>' for k in ORDER)
                + '<li><a href="ca-natural-health-products.html">Natural Health Products</a></li><li><a href="ca-food.html">Food</a></li></ul></div>')

# ----------------------------------------------------------------------------------------------- page parts
def link_card(slug, here_key):
    key, t = SLUGS[slug]
    other = flag(key, 'flag--sm') if key != here_key else ''
    return (f'<a class="mp-link" href="{slug}"><span class="mp-link-ic">{ICONS[t["icon"]]}</span>'
            f'<span class="mp-link-t"><b>{e(t["nav"])}{other}</b><small>{e(t["blurb"])}</small></span><span class="mp-link-go" aria-hidden="true">→</span></a>')

def badge(key):
    m = MARKETS[key]
    return f'<p class="mp-badge">{flag(key)}<span class="mp-badge-name">{e(m["name"])}</span><span class="mp-badge-reg">{e(m["regulator"])}</span></p>'

def crumbs(items):
    lis = ''.join(f'<li><a href="{h}">{e(n)}</a></li>' for h, n in items[:-1]) + f'<li aria-current="page">{e(items[-1][1])}</li>'
    return f'<nav class="crumbs" aria-label="Breadcrumb"><ol>{lis}</ol></nav>'

NOTE = ('<p class="mp-note">General information, not legal or regulatory advice. Requirements change, so confirm the current position '
        'with the regulator or book an assessment for your product.</p>')

def cta(title, text):
    return (f'<div class="mp-cta" data-dark><div class="mp-cta-copy"><h2>{e(title)}</h2><p>{e(text)}</p></div>'
            f'<div class="actions">{btn("btn-primary", "book-an-assessment.html", "Book an Assessment")}{btn("btn-ghost-dark", "regulatory-strategy.html", "Request a Roadmap")}</div></div>')

def topic_main(key, t):
    m = MARKETS[key]
    facts = ''.join(f'<div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>' for a, b in t['facts'])
    hero = (f'<section class="mp-hero" data-dark>{wm(key, "mp-wm")}<div class="wrap">{crumbs([("index.html", "Home"), (m["hub"], m["name"]), ("", t["nav"])])}'
            f'<div class="mp-hero-grid"><div class="mp-hero-copy">{badge(key)}<h1 class="mp-h1">{e(t["h1"])}</h1><p class="mp-lead">{e(t["lead"])}</p>'
            f'<div class="actions">{btn("btn-primary", "book-an-assessment.html", "Book an Assessment")}{btn("btn-ghost-dark", "#services", "How we help")}</div></div>'
            f'<dl class="mp-facts">{facts}</dl></div></div></section>')
    reqs = ''.join(f'<li><b>{e(a)}</b><span>{e(b)}</span></li>' for a, b in t['reqs'])
    svcs = ''.join(f'<article class="mp-svc"><h3>{e(a)}</h3><p>{e(b)}</p></article>' for a, b in t['services'])
    faq = ''.join(
        f'<div class="acc-item{" is-open" if i == 0 else ""}"><h3><button class="acc-q" aria-expanded="{"true" if i == 0 else "false"}"><span>{e(q)}</span>'
        f'<span class="acc-icon" aria-hidden="true"></span></button></h3><div class="acc-a"><div><p>{e(a)}</p></div></div></div>'
        for i, (q, a) in enumerate(t['faq']))
    rel = ''.join(link_card(s, key) for s in t['related'])
    return (hero
            + f'<section class="mp-sec" id="requirements"><div class="wrap mp-split"><header class="mp-head"><p class="mp-kicker">Requirements</p><h2 class="mp-h2">What has to be in place</h2></header><ol class="mp-reqs">{reqs}</ol></div></section>'
            + f'<section class="mp-sec mp-sec--alt" id="services"><div class="wrap"><header class="mp-head"><p class="mp-kicker">Services</p><h2 class="mp-h2">How we help</h2></header><div class="mp-svcs" data-stagger>{svcs}</div></div></section>'
            + f'<section class="mp-sec" id="faq"><div class="wrap mp-split"><header class="mp-head"><p class="mp-kicker">FAQ</p><h2 class="mp-h2">Common questions</h2></header><div class="accordion">{faq}</div></div></section>'
            + f'<section class="mp-sec mp-end"><div class="wrap"><header class="mp-head mp-head--row"><h2 class="mp-h2">Related</h2><a class="tlink" href="{m["hub"]}"><span>All {e(m["name"])} pages</span></a></header>'
            + f'<div class="mp-links">{rel}</div>{cta("Talk to us about your product", "Tell us what it is, where it is made and where you want to sell. We will discuss scope and next steps.")}{NOTE}</div></section>')

CHIP = {'What are you bringing into Canada?': 'Product categories'}
SEARCH_IC = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5"/></svg>'

def directory(key):
    m = MARKETS[key]
    rows, chips, total = '', '', 0
    for gi, (gname, topics) in enumerate(m['groups']):
        label = CHIP.get(gname, gname)
        chips += f'<button type="button" class="mp-chip" data-dir-f="g{gi}" aria-pressed="false">{e(label)} <span>{len(topics)}</span></button>'
        for t in topics:
            total += 1
            desc = t.get('lead') or t.get('desc', '')
            tags = t.get('tags') or [x[0] for x in t.get('services', [])[:3]]
            words = [t['nav'], t['blurb'], desc] + tags + [x[0] for x in t.get('reqs', [])] + [x[0] + ' ' + x[1] for x in t.get('services', [])] + [q for q, _ in t.get('faq', [])]
            k = escape(' '.join(words).lower())
            tag_html = ''.join(f'<em>{e(x)}</em>' for x in tags)
            rows += (f'<li data-dir-item data-g="g{gi}" data-k="{k}"><a class="mp-row" href="{t["slug"]}"><span class="mp-link-ic">{ICONS[t["icon"]]}</span>'
                     f'<span class="mp-row-t"><b>{e(t["nav"])}</b><span>{e(desc)}</span><span class="mp-row-tags">{tag_html}</span></span>'
                     f'<span class="mp-row-cat">{e(label)}</span><span class="mp-link-go" aria-hidden="true">→</span></a></li>')
    chips = f'<button type="button" class="mp-chip is-on" data-dir-f="all" aria-pressed="true">All <span>{total}</span></button>' + chips
    return (f'<div class="mp-dir" data-directory><div class="mp-dir-bar"><label class="mp-search">{SEARCH_IC}'
            f'<input type="search" data-dir-q placeholder="Search {e(m["name"])} pages, e.g. {e(m["search_hint"])}" aria-label="Search {e(m["name"])} pages" autocomplete="off"></label>'
            f'<p class="mp-dir-count" aria-live="polite"><b data-dir-n>{total}</b> pages</p></div>'
            f'<div class="mp-chips" role="group" aria-label="Filter by category">{chips}</div>'
            f'<ul class="mp-dir-list">{rows}</ul>'
            '<p class="mp-dir-empty" hidden>No matching pages. Try another term, or <a href="book-an-assessment.html">ask us directly</a>.</p></div>')

def hub_main(key):
    m = MARKETS[key]
    hero = (f'<section class="mp-hero mp-hero--hub" data-dark>{wm(key, "mp-wm")}<div class="wrap">{crumbs([("index.html", "Home"), ("", m["name"])])}'
            f'<div class="mp-hero-copy">{badge(key)}<h1 class="mp-h1">{e(m["hub_h1"])}</h1><p class="mp-lead">{e(m["hub_lead"])}</p></div></div></section>')
    body = f'<section class="mp-sec mp-dir-sec"><div class="wrap">{directory(key)}</div></section>'
    end = (f'<section class="mp-sec mp-end"><div class="wrap">{cta("Not sure where your product fits?", "Tell us what it is and what you plan to claim. We will help you find the route that applies.")}{NOTE}</div></section>')
    return hero + body + end

MDSAP_SECTION = ('<section class="sec" id="mdsap-markets"><div class="wrap"><header class="sec-head sec-head--split"><div>'
                 '<p class="eyebrow"><span class="dot"></span><span>MDSAP</span></p><h2 class="title">One audit, five regulators</h2></div>'
                 '<div class="sec-head-aside"><p class="lead">An MDSAP audit can support device requirements in Australia, Brazil, Canada, Japan and the United States.</p></div></header>'
                 '<div class="grid grid--4" data-stagger>'
                 '<div class="card card--card"><h3 class="card-title">Canada</h3><p class="card-body">An MDSAP certificate is generally needed to apply for a Class II to IV licence.</p></div>'
                 '<div class="card card--card"><h3 class="card-title">United States</h3><p class="card-body">The FDA accepts MDSAP audit reports in place of routine inspections. It can still inspect for cause.</p></div>'
                 '<div class="card card--card"><h3 class="card-title">Scope</h3><p class="card-body">ISO 13485 plus the requirements of each market you name. The scope can be Canada only.</p></div>'
                 '<div class="card card--card"><h3 class="card-title">Audit cycle</h3><p class="card-body">Initial audit, annual surveillance and recertification every three years, with a recognized auditing organization.</p></div>'
                 '</div><p class="body">MDSAP does not cover the EU. Notified bodies audit separately, although much of the ISO 13485 work overlaps.</p></div></section>')

# ----------------------------------------------------------------------------------------------- shell
SHELL = open('cosmetics.html').read()
HEAD, TAIL = SHELL[:SHELL.index('<main id="main">')], SHELL[SHELL.index('</main>') + len('</main>'):]

def write_page(slug, key, title, meta, main):
    h = HEAD + f'<main id="main" class="mp" data-market="{key}">\n' + main + '\n</main>' + TAIL
    h = re.sub(r'<title>[^<]*</title>', f'<title>{e(title)} · PerfectPass Regulatory</title>', h, 1)
    h = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{escape(meta)}">', h, 1)
    open(slug, 'w').write(h)

def chooser():
    cards = ''
    for k in ORDER:
        m = MARKETS[k]
        picks = [t for _, ts in m['groups'] for t in ts][:6]
        lis = ''.join(f'<li><a href="{t["slug"]}">{e(t["nav"])}</a></li>' for t in picks)
        cards += (f'<article class="mk-card"><a class="mk-card-head" href="{m["hub"]}">{flag(k, "flag--lg")}<span><b>{e(m["name"])}</b>'
                  f'<small>{e(m["regulator"])}</small></span><i aria-hidden="true">→</i></a><ul>{lis}</ul></article>')
    return ('<section class="sec mk-choose" id="markets"><div class="wrap"><header class="sec-head sec-head--split"><div>'
            '<p class="eyebrow"><span class="dot"></span><span>Markets</span></p><h2 class="title">Where are you selling?</h2></div>'
            '<div class="sec-head-aside"><p class="lead">Pick a market, then your product. Every page gets to the requirements first.</p></div></header>'
            f'<div class="mk-choose-grid">{cards}</div></div></section>')

# ----------------------------------------------------------------------------------------------- run
def main():
    made = []
    for key, _, t in all_topics():
        if t.get('existing'):
            continue
        write_page(t['slug'], key, t['title'], t['meta'], topic_main(key, t))
        made.append(t['slug'])
    for key in ORDER:
        m = MARKETS[key]
        write_page(m['hub'], key, m['name'], m['hub_meta'], hub_main(key))
        made.append(m['hub'])

    nav_re = re.compile(r'<nav class="nav" aria-label="Primary">.*?</ul></nav>', re.S)
    mob_re = re.compile(r'<div class="mobile-menu-inner">.*?(?=<a class="btn btn-primary" href="book-an-assessment.html">)', re.S)
    foot_re = re.compile(r'<div class="f-col"><p class="mono">(?:Markets|Product Types)</p><ul>.*?</ul></div>', re.S)
    sub_re = re.compile(r'<nav class="mp-subnav".*?</nav>', re.S)
    for page in sorted(glob.glob('*.html')):
        h = open(page).read(); o = h
        h, n = nav_re.subn(nav_for(page), h, 1); assert n == 1, ('nav', page)
        h, n = mob_re.subn(mobile_menu(), h, 1); assert n == 1, ('mobile', page)
        h, n = foot_re.subn(FOOT_MARKETS, h, 1); assert n == 1, ('footer', page)
        h = sub_re.sub('', h)
        h = h.replace('<li><a href="index.html#services">Services</a></li>', '<li><a href="canada.html">Canada</a></li>')
        h = h.replace('<div class="f-col"><p class="mono">Services</p>', '<div class="f-col"><p class="mono">Licensing &amp; compliance</p>')
        if page == 'quality-systems.html' and 'id="mdsap-markets"' not in h:
            i = h.index('<section class="cta')
            h = h[:i] + MDSAP_SECTION + h[i:]
        if page == 'index.html':
            h = re.sub(r'<section class="sec mk-choose" id="markets">.*?</div></div></section>', '', h, flags=re.S)
            i = h.index('</section>', h.index('<main id="main"')) + len('</section>')
            h = h[:i] + chooser() + h[i:]
        if h != o:
            open(page, 'w').write(h)
    print(f'{len(made)} pages generated; navigation updated on {len(glob.glob("*.html"))} pages')

if __name__ == '__main__':
    main()
