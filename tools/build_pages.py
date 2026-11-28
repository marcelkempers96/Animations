#!/usr/bin/env python3
"""Build the Reef Support content pages next to the ASCII home page.

The pages are the new Reef Support website (reefsupport.vercel.app), copied as
built so they keep its menus, wording and design exactly, plus the Insights
articles migrated from the previous site (content/insights/*.md), rendered in
the same design. The ASCII sea stays the home page (index.html).

  python3 tools/build_pages.py            # mirror the live site, then build
  python3 tools/build_pages.py --offline  # rebuild from the last mirror

Photos: put a file in uploads/photos/ named after a placeholder's slug
(e.g. uploads/photos/coral-lab-tanks.jpg) and it replaces that grey box.
"""
import html
import os
import re
import shutil
import subprocess
import sys

import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MIRROR = os.path.join(ROOT, '.mirror')
SITE = os.path.join(ROOT, '.site')
LIVE = 'https://reefsupport.vercel.app/'
ARTICLES = os.path.join(ROOT, 'content', 'insights')
PHOTOS = os.path.join(ROOT, 'uploads', 'photos')
OUTS = [os.environ['BUILD_OUT']] if os.environ.get('BUILD_OUT') else [ROOT, os.path.join(ROOT, 'docs')]   # GitHub Pages serves one of these
KEEP_OURS = {'index.html'}                          # the ASCII sea stays the home page

AREA = {   # practice area -> (colour variable, slug)
    'Coral reef intelligence': ('royal', 'coral-reefs'),
    'Mangroves and blue carbon': ('navy', 'mangroves-blue-carbon'),
    'Coastal water and earth observation': ('teal', 'coastal-water'),
    'Field programmes and open innovation': ('sky', 'field-programmes'),
}


def mirror():
    shutil.rmtree(MIRROR, ignore_errors=True)
    subprocess.run(['wget', '-q', '--mirror', '--no-parent', '--page-requisites', '--adjust-extension',
                    '--convert-links', '--no-host-directories', '-e', 'robots=off', '-P', MIRROR, LIVE])
    os.makedirs(os.path.join(MIRROR, 'pagefind'), exist_ok=True)
    subprocess.run(['curl', '-s', '-o', os.path.join(MIRROR, 'pagefind', 'pagefind-ui.js'), LIVE + 'pagefind/pagefind-ui.js'])
    subprocess.run(['curl', '-s', '-o', os.path.join(MIRROR, 'pagefind', 'pagefind-ui.css'), LIVE + 'pagefind/pagefind-ui.css'])


def fix_links(s):
    # wget saves "contact?project=x" as a file; point back at the real page with its query
    s = re.sub(r'(href="[^"]*?)(contact|projects)%3F([^"]*?)\.html"', lambda m: f'{m.group(1)}{m.group(2)}.html?{m.group(3)}"', s)
    # share links and canonical URLs name the public site, without .html
    s = re.sub(r'(https(?::|%3A)(?://|%2F%2F)reef\.support[^"&]*?)\.html', r'\1', s)
    return s


def esc(t):
    return html.escape(t, quote=True)


def inline(t):
    t = esc(t)
    t = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', t)
    t = re.sub(r'(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?!\w)', r'<em>\1</em>', t)

    def link(m):
        text, url = m.group(1), html.unescape(m.group(2))
        if url.startswith('/'):
            url = url.lstrip('/') or 'index'
            url = REL + (url if url.endswith('.html') or '#' in url else url + '.html')
        ext = ' rel="noopener"' if url.startswith('http') else ''
        return f'<a href="{esc(url)}"{ext}>{text}</a>'
    return re.sub(r'\[([^\]]+)\]\(([^)\s]+)\)', link, t)


def photo(caption, slug, cid, bar=None):
    caption = caption.replace('Photo to come:', '').strip()
    for ext in ('jpg', 'jpeg', 'png', 'webp'):
        f = os.path.join(PHOTOS, f'{slug}.{ext}')
        if slug and os.path.exists(f):
            img = f'<img src="{REL}uploads/photos/{slug}.{ext}" alt="{esc(caption)}" loading="lazy" style="width:100%;aspect-ratio:16/9;object-fit:cover;display:block">'
            break
    else:
        img = (f'<div class="ph" style="aspect-ratio: 16 / 9" role="img" data-pagefind-ignore aria-label="Photo to come: {esc(caption)}" '
               f'{CID_PH}> <span class="ph__label" {CID_PH}>{esc(caption)}</span> </div>')
    b = f'<div class="bar" style="background: var(--{bar})" {cid}></div>' if bar else ''
    return f'<figure class="photo" {cid}>{img}{b}</figure>'


def markdown(md, cid):
    out, para, items = [], [], []

    def flush():
        if para:
            out.append(f'<p {cid}>{inline(" ".join(para))}</p>'); para.clear()
        if items:
            out.append(f'<ul {cid}>' + ''.join(f'<li {cid}>{inline(i)}</li>' for i in items) + '</ul>'); items.clear()
    for line in md.splitlines():
        l = line.rstrip()
        m = re.match(r'!\[([^\]]*)\]\(photo:([\w-]*)\)', l.strip())
        if m:
            flush(); out.append(photo(m.group(1), m.group(2), cid)); continue
        h = re.match(r'(#{2,4})\s+(.*)', l)
        if h:
            flush(); n = len(h.group(1)); out.append(f'<h{n} {cid}>{inline(h.group(2))}</h{n}>'); continue
        if re.match(r'\s*[-*]\s+', l):
            if para: flush()
            items.append(re.sub(r'^\s*[-*]\s+', '', l)); continue
        if not l.strip():
            flush(); continue
        if items: flush()
        para.append(l.strip())
    flush()
    return '\n'.join(out)


def load_articles():
    arts = []
    if not os.path.isdir(ARTICLES):
        return arts
    for f in sorted(os.listdir(ARTICLES)):
        if not f.endswith('.md') or f.startswith('_'):
            continue
        s = open(os.path.join(ARTICLES, f), encoding='utf-8').read()
        m = re.match(r'---\n(.*?)\n---\n(.*)', s, re.S)
        meta, body = (yaml.safe_load(m.group(1)) or {}, m.group(2)) if m else ({}, s)
        meta.setdefault('slug', f[:-3])
        meta['body'] = body
        meta['date'] = str(meta.get('date') or '')
        ph = re.search(r'!\[([^\]]*)\]\(photo:([\w-]*)\)', body)        # the card shows the article's first photo
        if ph and not meta.get('photo'): meta['photo'], meta['photo_slug'] = ph.group(1), ph.group(2)
        arts.append(meta)
    arts.sort(key=lambda a: a['date'], reverse=True)
    return arts


MONTHS = 'January February March April May June July August September October November December'.split()


def nice_date(d):
    m = re.match(r'(\d{4})(?:-(\d{2}))?(?:-(\d{2}))?', d or '')
    if not m:
        return ''
    y, mo, da = m.groups()
    if da: return f'{int(da)} {MONTHS[int(mo) - 1]} {y}'
    if mo: return f'{MONTHS[int(mo) - 1]} {y}'
    return y


def scoped(page, cls):
    """the data-astro-cid attribute Astro gave a component, read from a page that uses it"""
    m = re.search(r'class="' + cls + r'"[^>]*?(data-astro-cid-\w+)', page)
    return m.group(1) if m else ''


def page_title(url):
    """the title a page gives itself, for link text"""
    f = os.path.join(SITE, url.strip('/') + '.html')
    if os.path.exists(f):
        m = re.search(r'<title>(.*?)( · Reef Support)?</title>', open(f, encoding='utf-8').read())
        if m: return html.unescape(m.group(1))
    return url.strip('/').split('/')[-1].replace('-', ' ').capitalize()


def build():
    global REL, CID_PH
    shutil.rmtree(SITE, ignore_errors=True)
    shutil.copytree(MIRROR, SITE, ignore=lambda d, names: [n for n in names if '?' in n])
    for d, _, files in os.walk(SITE):
        for f in files:
            if f.endswith('.html'):
                p = os.path.join(d, f)
                s = open(p, encoding='utf-8').read()
                open(p, 'w', encoding='utf-8').write(fix_links(s))

    arts = load_articles()
    shell = open(os.path.join(SITE, 'projects', 'coral-ai.html'), encoding='utf-8').read()
    listing = open(os.path.join(SITE, 'projects.html'), encoding='utf-8').read()
    CID_PH = scoped(shell, 'ph')
    cid = scoped(shell, 'back-link')
    card_cid = scoped(listing, 'card')
    grid_cid = scoped(listing, 'cards project-grid')
    item_cid = scoped(listing, 'item')
    kick_cid = scoped(shell, 'kicker')
    stat_cid = re.search(r'class="status status--teal" (data-astro-cid-\w+)', shell).group(1)
    side = re.search(r'(<div class="cta" .*?</div>)', shell, re.S).group(1)
    head, main_and_tail = shell.split('<main', 1)
    tail = main_and_tail.split('</main>', 1)[1]

    os.makedirs(os.path.join(SITE, 'insights'), exist_ok=True)
    REL = '../'
    for a in arts:
        colour = AREA.get(a.get('area'), ('royal', ''))[0]
        kicker = ' · '.join(x for x in (a.get('type'), a.get('area'), a.get('country')) if x)
        when = nice_date(a['date'])
        related = ''.join(f'<li {cid}>{inline(f"[{page_title(r)}]({r})")}</li>' for r in a.get('related') or [])
        body = markdown(a['body'], cid)
        aside = side.replace('../contact.html?project=coral-ai', '../contact.html').replace('Discuss a similar project', 'Talk to us about this work')
        if related:
            aside = f'<div class="cta" {cid}><h2 {cid}>Related pages</h2><ul class="outputs" {cid}>{related}</ul></div>' + aside
        main = (f'<main id="main" tabindex="-1" data-pagefind-body> <article {cid}> <header class="head" {cid}> <div class="container" {cid}>'
                f'<a class="back-link" href="../insights.html" {cid}><span aria-hidden="true" {cid}>←</span> All insights</a>'
                f'<p class="kicker" {kick_cid}> <span class="ksq" style="background: var(--{colour})" aria-hidden="true" {kick_cid}></span> <span {kick_cid}>{esc(kicker)}</span> </p>'
                f'<h1 class="display" {cid}>{esc(a["title"])}</h1><p class="lead" {cid}>{esc(a.get("summary", ""))}</p>'
                + (f'<div class="status" {cid}><span class="status status--teal" {stat_cid}>{esc(when)}</span></div>' if when else '') +
                f'</div> </header> <section class="section" {cid}> <div class="container split" {cid}> <div class="split__main prose" {cid}>{body}</div>'
                f'<div class="split__side" {cid}>{aside}</div> </div> </section> </article> </main>')
        head2 = head.replace('href="../projects.html" class="nav__link is-active"', 'href="../projects.html" class="nav__link"').replace('href="../insights.html" class="nav__link"', 'href="../insights.html" class="nav__link is-active"')
        page = re.sub(r'<script type="application/ld\+json">.*?</script>', '', head2, flags=re.S)
        page = page.replace('projects/coral-ai', 'insights/' + a['slug']).replace('Coral AI · Reef Support', f'{esc(a["title"])} · Reef Support')
        page = re.sub(r'(<meta property="og:title" content=")[^"]*"', lambda m: m.group(1) + esc(a['title']) + '"', page)
        page = re.sub(r'<meta (name|property)="(description|og:description|twitter:description)" content="[^"]*"', lambda m: f'<meta {m.group(1)}="{m.group(2)}" content="{esc(a.get("summary", ""))}"', page)
        open(os.path.join(SITE, 'insights', a['slug'] + '.html'), 'w', encoding='utf-8').write(page + '<main' + main.split('<main', 1)[1] + tail)

    # the Insights page lists them, newest first, as cards like the projects page
    REL = ''
    p = os.path.join(SITE, 'insights.html')
    s = open(p, encoding='utf-8').read()
    cards = []
    for a in arts:
        colour = AREA.get(a.get('area'), ('royal', ''))[0]
        cap = a.get('photo') or a['title']
        cards.append(f'<div class="item" {item_cid}><article class="card" {card_cid}>'
                     + photo(cap, a.get('photo_slug', ''), card_cid).replace('<figure class="photo"', '<div').replace('</figure>', '</div>') +
                     f'<div class="bar" style="background: var(--{colour})" {card_cid}></div><div class="body" {card_cid}>'
                     f'<p class="kicker" {card_cid}>{esc(" · ".join(x for x in (a.get("type"), a.get("area")) if x))}</p>'
                     f'<h2 class="title" {card_cid}><a href="insights/{a["slug"]}.html" {card_cid}>{esc(a["title"])}</a></h2>'
                     f'<p class="summary" {card_cid}>{esc(a.get("summary", ""))}</p>'
                     f'<div class="foot" {card_cid}><span class="meta" {card_cid}>{esc(nice_date(a["date"]))}</span></div></div></article></div>')
    if cards:
        # Astro splits CSS per page: bring in the stylesheets the project cards use
        for link in re.findall(r'<link rel="stylesheet"[^>]*>|<style>.*?</style>', listing, re.S):
            if link not in s: s = s.replace('</head>', link + '</head>', 1)
        grid = f'<p class="count meta">{len(cards)} articles</p><div class="cards project-grid" {grid_cid}>{"".join(cards)}</div>'
        s = re.sub(r'<div class="empty"[^>]*>.*?</div>', grid, s, count=1, flags=re.S)
        open(p, 'w', encoding='utf-8').write(s)

    # search index over everything, including the new articles
    subprocess.run(['npx', '-y', 'pagefind@1.3.0', '--site', SITE, '--output-subdir', 'pagefind'], check=False,
                   stdout=subprocess.DEVNULL)

    for out in OUTS:
        for d, dirs, files in os.walk(SITE):
            rel = os.path.relpath(d, SITE)
            os.makedirs(os.path.join(out, rel), exist_ok=True)
            for f in files:
                if rel == '.' and f in KEEP_OURS:
                    continue
                shutil.copy2(os.path.join(d, f), os.path.join(out, rel, f))
    for out in OUTS:                                  # GitHub Pages (Jekyll) would skip _astro/ without this
        open(os.path.join(out, '.nojekyll'), 'w').close()
    print(f'{len(arts)} insights articles; pages written to', ', '.join(os.path.relpath(o, ROOT) or '.' for o in OUTS))


if __name__ == '__main__':
    if '--offline' not in sys.argv:
        mirror()
    build()
