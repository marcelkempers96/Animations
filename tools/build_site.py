#!/usr/bin/env python3
"""Build the Reef Support pages around the ASCII sea.

Every page shares the home page's look (dark, monospace) and its menu: the
Reef Support logo top left, three lines top right opening Projects / Get
involved / About us / Contact.

  content/pages/**/*.md     the pages (frontmatter: title, kicker, lead, hero, hero_alt)
  content/insights/*.md     field notes, published at news/<slug>.html
  uploads/                  photos, screenshots and logos, plus the old site's
                            pages, which tell us which image belonged where

Images are resized for the web into img/. A field note gets the images of the
old page it came from (frontmatter `source:`), in their original order, with the
old site's captions; logos among them go into a logo strip.

  python3 tools/build_site.py
"""
import html, io, json, os, re, shutil, urllib.parse
import yaml
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UP = os.path.join(ROOT, 'uploads')
PAGES = os.path.join(ROOT, 'content', 'pages')
NEWS = os.path.join(ROOT, 'content', 'insights')
OUTS = [ROOT, os.path.join(ROOT, 'docs')]
SITE_ICONS = ('617916397f2e69419b92ce4d', '60ce2e7c29f77630fa23ae3e', '60e23ca91e8c08793fd205ce')   # the old site's own logo and icons

MENU = [('Projects', 'projects/index.html', [
            ('3D photogrammetry', 'projects/3d-photogrammetry.html', ''),
            ('AI benthic detection', 'projects/ai-benthic-detection.html', ''),
            ('Remote sensing &amp; Earth observation', 'projects/remote-sensing.html', ''),
            ('Hackathons', 'projects/hackathons.html', ''),
            ('Student projects', 'projects/student-projects.html', ''),
            ('All projects', 'projects/index.html', '')]),
        ('Get involved', None, [('Open calls', 'get-involved.html', 'Students, research partners, challenge partners')]),
        (None, None, [('About us', 'about.html', ''), ('Contact', 'contact.html', ''), ('Field notes', 'news/index.html', '')])]

# ---------------------------------------------------------------- images
def variants():
    """the uploads, with the several sizes of one image collapsed to the largest"""
    groups = {}
    for f in os.listdir(UP):
        if f.endswith(('.html', '.md')) or not os.path.isfile(os.path.join(UP, f)):
            continue
        m = re.match(r'([0-9a-f]{24})_(.*?)(-p-\d+)?(\.\w+)$', f)
        key = (m.group(1) + m.group(2)) if m else f
        groups.setdefault(key, []).append(f)
    best = {}
    for key, fs in groups.items():
        big = max(fs, key=lambda f: os.path.getsize(os.path.join(UP, f)))
        for f in fs: best[f] = big
    return best

BEST = {}
_lp = os.path.join(ROOT, 'content', 'logo_links_verified.json')
LINKS = json.load(open(_lp)) if os.path.exists(_lp) else {}
def find(name):
    name = urllib.parse.unquote(name.split('/')[-1])
    return BEST.get(name)

def old_pages():
    """for each page of the old site: its images in order, with their captions"""
    out = {}
    for f in sorted(os.listdir(UP)):
        if not f.endswith('.html'): continue
        s = open(os.path.join(UP, f), encoding='utf-8', errors='ignore').read()
        s = re.sub(r'<(nav|footer)[^>]*>.*?</\1>', '', s, flags=re.S | re.I)
        seen, items = set(), []
        for m in re.finditer(r'<img[^>]*>', s):
            tag = m.group(0); src = re.search(r'src="([^"]*)"', tag)
            if not src: continue
            cands = [src.group(1)] + re.findall(r'([^\s,"]+)\s+\d+w', tag)
            hit = next((find(c) for c in cands if find(c)), None)
            if not hit or hit.startswith(SITE_ICONS) or hit in seen: continue
            seen.add(hit)
            alt = re.search(r'alt="([^"]*)"', tag); alt = html.unescape(alt.group(1)).strip() if alt else ''
            # a caption right after the image, as the old site often had
            tail = s[m.end():m.end() + 600]
            cap = re.search(r'<figcaption[^>]*>(.*?)</figcaption>', tail, re.S)
            text = re.sub(r'<[^>]+>', '', cap.group(1)).strip() if cap else ''
            items.append((hit, html.unescape(text) or (alt if len(alt) > 3 and not re.match(r'^(image|img|photo|picture)\s*\d*$', alt, re.I) else '')))
        out[f] = items
    return out

LOGO = {}
def photo_score(f):
    """how much an image looks like a photograph: many colours, no flat white page"""
    try:
        im = Image.open(os.path.join(UP, f)); im.seek(0); im = im.convert('RGB')
        w, h = im.size; q = im.resize((48, 48))
        px = list(q.getdata()); white = sum(1 for r, g, b in px if r > 225 and g > 225 and b > 225) / len(px)
        cols = len(set((r >> 4, g >> 4, b >> 4) for r, g, b in px))
        shot = 0.5 if re.search(r'screenshot|screen recording', f, re.I) else 0
        return cols / 300 - white - shot + (0.2 if w >= 900 else 0) - (0.4 if w / max(h, 1) > 2.2 else 0)
    except Exception:
        return -9

def is_logo(f):
    if f in LOGO: return LOGO[f]
    p = os.path.join(UP, f); r = False
    if re.search(r'logo|copernicus|tudelft|nos\.|bnr|esa-|npo|omroep|gisuser|nso|azo|newsbreak|gim international|cceit|5uur|microsoft|soa_|oceanhub|ibf-|climatelaunchpad|innovation-quarter|wageningen|utrecht|stacked|ml6|everest|reefolution|rrreefs|houd|sloos|s4s|ekm23|blueinvest|med-hubs', f, re.I):
        r = True
    else:
        try:
            im = Image.open(p); im.seek(0)
            if im.mode in ('RGBA', 'LA', 'P'):
                a = im.convert('RGBA').getchannel('A').resize((64, 64))
                r = sum(1 for v in a.tobytes() if v < 20) > 64 * 64 * 0.12
            if not r:                                   # a flat background and few colours: a logo on white
                w, h = im.size; q = im.convert('RGB').resize((48, 48)).quantize(64)
                cols = sorted(q.getcolors() or [], reverse=True)
                r = bool(cols) and cols[0][0] > 48 * 48 * 0.5 and len([c for c in cols if c[0] > 6]) < 14 and min(w, h) < 900
        except Exception:
            pass
    LOGO[f] = r
    return r

USED = {}
def web(f):
    """the image resized for the web, once, into img/; returns its site path"""
    if f in USED: return USED[f]
    base = re.sub(r'^[0-9a-f]{24}_', '', os.path.splitext(f)[0])
    slug = re.sub(r'[^a-z0-9]+', '-', base.lower()).strip('-')[:60] or 'image'
    n, name = 1, slug
    taken = {os.path.splitext(v)[0][4:] for v in USED.values()}     # 'img/x.jpg' -> 'x'
    while name in taken:                                          # two uploads may share a name ('Picture 1.jpg')
        n += 1; name = f'{slug}-{n}'
    im = Image.open(os.path.join(UP, f))
    anim = getattr(im, 'is_animated', False)
    if anim:                                   # keep animations as they are
        ext = os.path.splitext(f)[1].lower(); data = open(os.path.join(UP, f), 'rb').read()
    else:
        logo = is_logo(f)
        im = im.convert('RGBA') if (logo or im.mode in ('RGBA', 'LA', 'P')) else im.convert('RGB')
        im.thumbnail((640, 640) if logo else (1600, 1600))
        buf = io.BytesIO()
        if im.mode == 'RGBA':
            im.save(buf, 'PNG', optimize=True); ext = '.png'
        else:
            im.save(buf, 'JPEG', quality=84, optimize=True, progressive=True); ext = '.jpg'
        data = buf.getvalue()
    path = f'img/{name}{ext}'
    for out in OUTS:
        os.makedirs(os.path.join(out, 'img'), exist_ok=True)
        open(os.path.join(out, path), 'wb').write(data)
    USED[f] = path
    return path

# old addresses (from the previous and the interim site) -> the page that covers them now
REMAP = {f'{k}.html': f'{v}.html' for k, v in {
    'projects/photogrammetry-colombia': 'projects/3d-photogrammetry', 'projects/coral-ai': 'projects/ai-benthic-detection',
    'research/open-source': 'projects/ai-benthic-detection', 'work/coral-reefs': 'projects/ai-benthic-detection',
    'research/publications': 'projects/student-projects', 'research/methods': 'projects/index', 'research': 'projects/index',
    'about/opportunities': 'get-involved', 'research/hackathons': 'projects/hackathons',
    'work/field-programmes': 'projects/student-projects', 'projects/coral-lab-lombok': 'projects/student-projects',
    'about/media': 'about', 'about/partners': 'about', 'about/policies': 'privacy',
    'work/coastal-water': 'projects/remote-sensing', 'projects/algae-tracker': 'projects/remote-sensing',
    'projects/plastic-tracker': 'projects/remote-sensing', 'projects/coastal-gis': 'projects/remote-sensing',
    'work/mangroves-blue-carbon': 'projects/index', 'projects/mangrove-ai': 'projects/index', 'projects/akar-biru-lombok': 'projects/index',
    'work': 'projects/index', 'services': 'projects/index', 'projects': 'projects/index', 'insights': 'news/index', 'news': 'news/index'}.items()}

# ---------------------------------------------------------------- markdown
def inline(t, rel):
    t = html.escape(t, quote=True)
    t = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', t)
    t = re.sub(r'(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?!\w)', r'<em>\1</em>', t)
    def link(m):
        text, url = m.group(1), html.unescape(m.group(2))
        if url.startswith('/'):
            url = url.lstrip('/')
            if not re.search(r'\.\w+($|#)', url): url = url.rstrip('/') + '.html'
            url = url.replace('insights/', 'news/')
            url = REMAP.get(url.split('#')[0], url)
            url = rel + url
        ext = ' target="_blank" rel="noopener"' if url.startswith('http') else ''
        return f'<a href="{html.escape(url)}"{ext}>{text}</a>'
    return re.sub(r'\[([^\]]+)\]\(([^)\s]+)\)', link, t)

def figure(f, cap, rel, cls=''):
    if not f: return ''
    src = rel + web(f)
    c = f'<figcaption>{inline(cap, rel)}</figcaption>' if cap else ''
    w = Image.open(os.path.join(OUTS[0], web(f))).size[0]
    return f'<figure class="{cls}" style="--nat:{w}px"><img src="{src}" alt="{html.escape(cap or "")}" loading="lazy">{c}</figure>'

def logos(fs, rel, title=''):
    if not fs: return ''
    h = f'<h3 class="strip-h">{html.escape(title)}</h3>' if title else ''
    def tile(f):
        L = LINKS.get(f) or {}
        img = f'<img src="{rel + web(f)}" alt="{html.escape(L.get("org") or "")}" loading="lazy">'
        cls = ' class=dk' if light(f) else ''
        if L.get('url'):
            return f'<a{cls} href="{html.escape(L["url"])}" target="_blank" rel="noopener" title="{html.escape(L.get("org") or "")}">{img}</a>'
        return f'<span{cls}>{img}</span>'
    return h + '<div class="logos">' + ''.join(tile(f) for f in fs) + '</div>'

def light(f):
    """a white logo on a transparent or black ground: it needs a dark tile"""
    try:
        im = Image.open(os.path.join(UP, f)); im.seek(0); im = im.convert('RGBA').resize((64, 64))
        px = [(r, g, b) for r, g, b, a in im.getdata() if a > 128]
        if not px: return False
        lum = [0.3 * r + 0.59 * g + 0.11 * b for r, g, b in px]
        dark_bg = sum(1 for v in lum if v < 30) / len(lum)
        bright = sum(v for v in lum if v >= 30) / max(1, sum(1 for v in lum if v >= 30))
        return (len(px) < 64 * 64 * 0.9 and sum(lum) / len(lum) > 200) or (dark_bg > 0.5 and bright > 190)
    except Exception:
        return False

def gallery(items, rel):
    if not items: return ''
    if len(items) == 1:
        w = Image.open(os.path.join(OUTS[0], web(items[0][0]))).size[0]
        return figure(items[0][0], items[0][1], rel, 'wide' if w >= 900 else 'half')
    return '<div class="gallery">' + ''.join(figure(f, c, rel) for f, c in items) + '</div>'

def render(md, rel, pool=None):
    """markdown to html; `pool` feeds images into photo: placeholders, in order"""
    out, para, items, gal, logo_mode = [], [], [], [], [False]
    def flush():
        if para: out.append(f'<p>{inline(" ".join(para), rel)}</p>'); para.clear()
        if items: out.append('<ul>' + ''.join(f'<li>{inline(i, rel)}</li>' for i in items) + '</ul>'); items.clear()
        if gal:
            if logo_mode[0]: out.append(logos([g[0] for g in gal], rel))
            else: out.append(gallery(gal, rel))
            gal.clear()
        logo_mode[0] = False
    for line in md.splitlines():
        l = line.rstrip(); st = l.strip()
        if st == '::logos':
            flush(); logo_mode[0] = True; continue
        if st == '::form':
            flush(); out.append(FORM); continue
        bm = re.match(r'::band\s+uploads/(.+)$', st)              # a wide photo strip between sections
        if bm:
            flush(); f = find(bm.group(1))
            if f: out.append(f'<div class="band"><img src="{rel + web(f)}" alt="" loading="lazy"></div>')
            continue
        vm = re.match(r'::video\s+uploads/(.+?)(?:\s+"(.*)")?$', st)   # a short screen recording
        if vm:
            flush(); f = find(vm.group(1))
            if f:
                path = 'img/' + re.sub(r'[^a-z0-9.]+', '-', re.sub(r'^[0-9a-f]{24}_', '', f).lower())
                for o in OUTS: os.makedirs(os.path.join(o, 'img'), exist_ok=True); shutil.copy2(os.path.join(UP, f), os.path.join(o, path))
                cap = f'<figcaption>{inline(vm.group(2), rel)}</figcaption>' if vm.group(2) else ''
                out.append(f'<figure class="wide video"><video src="{rel + path}" autoplay muted loop playsinline controls></video>{cap}</figure>')
            continue
        m = re.match(r'!\[([^\]]*)\]\((.+)\)$', st)
        if m:
            if para or items:
                keep = logo_mode[0]; flush(); logo_mode[0] = keep
            cap, src = m.group(1), m.group(2)
            if src.startswith('photo:'):
                if pool:
                    f, c = pool.pop(0); gal.append((f, c))
                continue
            half = src.endswith('#half'); src = src[:-5] if half else src
            f = find(src)
            if f and half:
                if para or items or gal: flush()
                out.append(figure(f, cap, rel, 'half')); continue
            if f: gal.append((f, cap))
            else: print('  missing image:', src)
            continue
        if gal and st: flush()
        h = re.match(r'(#{2,4})\s+(.*)', l)
        if h:
            flush(); n = len(h.group(1)); out.append(f'<h{n}>{inline(h.group(2), rel)}</h{n}>'); continue
        if re.match(r'\s*[-*]\s+', l):
            if para: flush()
            items.append(re.sub(r'^\s*[-*]\s+', '', l)); continue
        if not st:
            flush(); continue
        if items: flush()
        para.append(st)
    flush()
    return '\n'.join(out)

def front(path):
    s = open(path, encoding='utf-8').read()
    m = re.match(r'---\n(.*?)\n---\n(.*)', s, re.S)
    return (yaml.safe_load(m.group(1)) or {}, m.group(2)) if m else ({}, s)

# the contact form: sent by FormSubmit to hello@reef.support, with a plain email fallback
FORM = """<form class="cform" method="post" action="https://formsubmit.co/hello@reef.support">
<input type="hidden" name="_subject" value="Message from the Reef Support website">
<input type="hidden" name="_template" value="table">
<input type="text" name="_honey" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">
<label>Name<input name="name" autocomplete="name" required></label>
<label>Email<input name="email" type="email" autocomplete="email" required></label>
<label>Organisation<input name="organisation" autocomplete="organization"></label>
<label>About<select name="topic"><option>Monitoring for my sites</option><option>Partnering on a proposal</option><option>Coral AI</option><option>Internship or thesis</option><option>Hackathon or challenge</option><option>Press or media</option><option>Something else</option></select></label>
<label class="wide">Message<textarea name="message" rows="6" required placeholder="Where you work, the ecosystem, what you need to measure, and your timeline"></textarea></label>
<p class="wide fnote">Your message goes to hello@reef.support and is used only to reply to you; see our <a href="privacy.html">privacy policy</a>.</p>
<div class="wide"><button type="submit">Send message</button></div>
</form>"""

# ---------------------------------------------------------------- page shell
CSS = open(os.path.join(ROOT, 'tools', 'site.css'), encoding='utf-8').read()

def menu(rel, here):
    parts = ['<img src="' + rel + 'assets/reef-support-logo.png" alt="Reef Support">']
    for i, (head, href, links) in enumerate(MENU):
        if i: parts.append('<hr>')
        if head: parts.append(f'<h4>{f"<a href={chr(34)}{rel}{href}{chr(34)}>{head}</a>" if href else head}</h4>')
        parts.append('<ul>' + ''.join(
            f'<li><a href="{rel}{h}"{" aria-current=page" if h == here else ""}>{t}{f"<small>{sub}</small>" if sub else ""}</a></li>'
            for t, h, sub in links) + '</ul>')
    parts.append('<p class="mail">hello@reef.support</p>')
    return '\n'.join(parts)

def page(rel, here, title, kicker, lead, hero, body):
    hero_html = ''
    if hero and hero[0]:
        w = Image.open(os.path.join(OUTS[0], web(hero[0]))).size[0]
        hero_html = f'<figure class="lead-photo{" small" if w < 900 else ""}" style="--nat:{w}px"><img src="{rel + web(hero[0])}" alt="{html.escape(hero[1] or "")}"></figure>'
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{html.escape(title)} · Reef Support</title>
<meta name="description" content="{html.escape(lead or '')}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;600&display=swap">
<style>{CSS}</style>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="top">
  <a class="brand" href="{rel}index.html" aria-label="Reef Support home"><img src="{rel}assets/reef-support-logo.png" alt="Reef Support"></a>
  <button class="burger" id="burger" type="button" aria-label="Menu" aria-expanded="false" aria-controls="menuNav"><i></i><i></i><i></i></button>
</header>
<div class="menu" id="menu"><div class="shade" id="menuShade"></div><nav id="menuNav" aria-label="Reef Support">{menu(rel, here)}</nav></div>
<main id="main" tabindex="-1">
  <div class="wrap">
    {f'<p class="kicker">{html.escape(kicker)}</p>' if kicker and kicker.strip().lower() != title.strip().lower() else ''}
    <h1>{html.escape(title)}</h1>
    {f'<p class="lead">{inline(lead, rel)}</p>' if lead else ''}
    {hero_html}
    <div class="prose">{body}</div>
  </div>
</main>
<footer class="foot"><div class="wrap">
  <p><b>Reef Support</b> connects our digital world with our oceans.</p>
  <p>hello@reef.support · +31 6 41 57 14 62 · Herengracht 551, 1017 BW Amsterdam</p>
  <p><a href="{rel}index.html">ASCII sea</a> · <a href="{rel}projects/index.html">Projects</a> · <a href="{rel}get-involved.html">Get involved</a> · <a href="{rel}about.html">About us</a> · <a href="{rel}contact.html">Contact</a> · <a href="https://www.linkedin.com/company/reefsupport/" target="_blank" rel="noopener">LinkedIn</a> · <a href="https://github.com/reefsupport" target="_blank" rel="noopener">GitHub</a> · <a href="https://huggingface.co/reefsupport" target="_blank" rel="noopener">Hugging Face</a></p>
  <p class="legal"><a href="{rel}privacy.html">Privacy</a> · <a href="{rel}cookies.html">Cookies</a> · <a href="{rel}accessibility.html">Accessibility</a> · <a href="{rel}terms.html">Terms</a> · Reef Support B.V. · KvK 82884064</p>
</div></footer>
<script>
const app = document.body, burger = document.getElementById('burger');
const setMenu = o => {{ app.classList.toggle('menu-open', o); burger.setAttribute('aria-expanded', String(o)); }};
burger.addEventListener('click', () => setMenu(!app.classList.contains('menu-open')));
document.getElementById('menuShade').addEventListener('click', () => setMenu(false));
document.addEventListener('keydown', e => {{ if (e.key === 'Escape') setMenu(false); }});
</script>
</body>
</html>
'''

def write(path, s):
    for out in OUTS:
        p = os.path.join(out, path); os.makedirs(os.path.dirname(p), exist_ok=True)
        open(p, 'w', encoding='utf-8').write(s)

# ---------------------------------------------------------------- build
def build():
    BEST.update(variants())
    OLD = old_pages()
    for out in OUTS:
        shutil.rmtree(os.path.join(out, 'img'), ignore_errors=True)
        open(os.path.join(out, '.nojekyll'), 'w').close()
        if out != ROOT: shutil.copytree(os.path.join(ROOT, 'assets'), os.path.join(out, 'assets'), dirs_exist_ok=True)
    built = []
    # field notes
    news = []
    for f in sorted(os.listdir(NEWS)) if os.path.isdir(NEWS) else []:
        if not f.endswith('.md') or f.startswith('_'): continue
        meta, body = front(os.path.join(NEWS, f)); meta.setdefault('slug', f[:-3]); meta['date'] = str(meta.get('date') or '')
        srcs = [x.strip() for x in str(meta.get('source') or '').split(';') if x.strip().endswith('.html')]
        imgs = []
        for sname in srcs:
            for it in OLD.get(sname, []):
                if it[0] not in [i[0] for i in imgs]: imgs.append(it)
        if meta.get('images') is not None: imgs = [(find(x), '') for x in meta['images'] if find(x)]
        skip = {find(x) for x in meta.get('skip') or []}
        forced = [find(x) for x in meta.get('logos') or [] if find(x)]
        imgs = [i for i in imgs if i[0] not in skip and i[0] not in forced]
        cov = find(meta['cover']) if meta.get('cover') else None
        if meta.get('all_logos'):
            forced = [i[0] for i in imgs if i[0] != cov] + forced; imgs = [i for i in imgs if i[0] == cov]
        photos = [i for i in imgs if i[0] == cov or not is_logo(i[0])]
        logo_fs = [i[0] for i in imgs if i[0] != cov and is_logo(i[0])] + [f for f in forced if f not in [i[0] for i in imgs]]
        if cov and cov not in [i[0] for i in photos]: photos.insert(0, (cov, ''))
        cover = find(meta['cover']) if meta.get('cover') else (max(photos, key=lambda i: photo_score(i[0]))[0] if photos else None)
        meta['cover'] = cover
        pool = [i for i in photos if i[0] != cover]
        html_body = render(body, '../', pool)
        if pool: html_body += '<h2>Photos</h2>' + gallery(pool, '../')
        if logo_fs: html_body += logos(logo_fs, '../', 'With')
        when = meta['date']
        kicker = ' · '.join(x for x in (meta.get('type'), meta.get('area'), when) if x)
        write(f'news/{meta["slug"]}.html', page('../', f'news/{meta["slug"]}.html', meta['title'], kicker, meta.get('summary', ''), (meta['cover'], meta['title']), html_body))
        news.append(meta); built.append(f'news/{meta["slug"]}.html')
    news.sort(key=lambda a: a['date'], reverse=True)
    cards = ''.join(
        f'<a class="card" href="{a["slug"]}.html">' + (f'<img src="../{web(a["cover"])}" alt="" loading="lazy">' if a.get('cover') else '<span class="noimg"></span>') +
        f'<span class="k">{html.escape(" · ".join(x for x in (a.get("type"), a["date"][:4]) if x))}</span><b>{html.escape(a["title"])}</b><span>{html.escape(a.get("summary", ""))}</span></a>'
        for a in news)
    write('news/index.html', page('../', 'news/index.html', 'Field notes', 'News', 'Field notes, news and events from our projects, newest first.', None, f'<div class="cards">{cards}</div>'))
    built.append('news/index.html')
    # pages
    for d, _, fs in os.walk(PAGES):
        for f in fs:
            if not f.endswith('.md'): continue
            rp = os.path.relpath(os.path.join(d, f), PAGES)[:-3] + '.html'
            rel = '../' * rp.count('/')
            meta, body = front(os.path.join(d, f))
            hero = find(meta['hero']) if meta.get('hero') else None
            write(rp, page(rel, rp, meta.get('title', ''), meta.get('kicker', ''), meta.get('lead', ''), (hero, meta.get('hero_alt', '')), render(body, rel)))
            built.append(rp)
    print(len(built), 'pages,', len(USED), 'images')
    return built

if __name__ == '__main__':
    build()
