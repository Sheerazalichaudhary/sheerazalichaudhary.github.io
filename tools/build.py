#!/usr/bin/env python3
"""Generates index/work/about/contact and the two case pages in the repo root from data/pieces.json.
Run:  python tools/build.py"""
import json, os, html, math

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = ROOT   # pages are written to the repository root (GitHub Pages serves the root)
pieces = [p for p in json.load(open(os.path.join(ROOT, 'data', 'pieces.json'), encoding='utf8')) if p['src']]

URL = 'https://sheerazalichaudhary.github.io/'
NAME = 'Sheraz Ali Chaudhary'
EMAIL = 'alisherazchaudhary@gmail.com'   # address already on the live site; confirm before launch
INSTAGRAM = 'https://www.instagram.com/imsheraaaz/'
FACEBOOK = 'https://www.facebook.com/SherazaliChaudhary/'
BEHANCE = 'https://www.behance.net/sherazalidesigns/projects'
e = html.escape

VIOLET, GOLD, ORANGE, INK = '#7A44F5', '#FFC61A', '#FF5C39', '#140D2B'

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">'
         '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=League+Gothic&amp;family=Outfit:wght@400;500;600;700&amp;display=swap" rel="stylesheet">')


# ───────────────────────── shape helpers
def burst(n, r1, r2, fill, size=120, glyph='asterisk', cls='', style='', rot=0):
    pts = []
    for k in range(n * 2):
        r = r2 if k % 2 == 0 else r1
        a = math.pi * k / n - math.pi / 2
        pts.append(f'{100 + r * math.cos(a):.1f},{100 + r * math.sin(a):.1f}')
    g = ''
    if glyph == 'asterisk':
        g = ''.join(f'<line x1="100" y1="64" x2="100" y2="136" stroke="#fff" stroke-width="15" stroke-linecap="round" transform="rotate({d} 100 100)"/>' for d in (0, 60, 120))
    elif glyph == 'arrow':
        g = '<path d="M72 128 L128 72 M84 72 H128 V116" fill="none" stroke="#fff" stroke-width="15" stroke-linecap="round" stroke-linejoin="round"/>'
    return (f'<svg class="stk {cls}" style="width:{size}px;height:{size}px;{style}" viewBox="0 0 200 200" aria-hidden="true">'
            f'<g transform="rotate({rot} 100 100)"><polygon points="{" ".join(pts)}" fill="{fill}"/>{g}</g></svg>')


def tag(fill, size=100, cls='', style='', rot=0, ink=INK):
    """rounded pentagon with a small 8-point star"""
    star = ''.join(f'<rect x="78" y="78" width="44" height="44" rx="4" fill="none" stroke="{ink}" stroke-width="8" transform="rotate({d} 100 100)"/>' for d in (0, 45))
    return (f'<svg class="stk {cls}" style="width:{size}px;height:{size}px;{style}" viewBox="0 0 200 200" aria-hidden="true">'
            f'<g transform="rotate({rot} 100 100)"><path d="M40 28 H160 Q176 28 176 44 V132 Q176 148 164 156 L112 188 Q100 195 88 188 L36 156 Q24 148 24 132 V44 Q24 28 40 28Z" fill="{fill}"/>{star}</g></svg>')


def scallop(R, a, n, steps=260):
    pts = []
    for k in range(steps + 1):
        t = 2 * math.pi * k / steps
        r = R + a * math.sin(n * t)
        pts.append(f'{100 + r * math.cos(t):.1f},{100 + r * math.sin(t):.1f}')
    return 'M' + ' L'.join(pts) + 'Z'


def badge(style=''):
    return (f'<svg class="stk badge" style="{style}" viewBox="0 0 200 200" aria-hidden="true">'
            f'<g class="spinslow" style="transform-origin:100px 100px;animation-direction:reverse"><path d="{scallop(95, 4, 16)}" fill="none" stroke="#D5CCF0" stroke-width="1"/><path d="{scallop(90, 4, 16)}" fill="none" stroke="#E4DDF7" stroke-width="1"/></g>'
            f'<path d="{scallop(80, 5, 16)}" fill="{GOLD}"/>'
            f'<defs><path id="bc" d="M100,100 m-60,0 a60,60 0 1,1 120,0 a60,60 0 1,1 -120,0"/></defs>'
            f'<g class="spinslow" style="transform-origin:100px 100px"><text font-size="13" font-weight="700" fill="{INK}" font-family="Outfit, sans-serif"><textPath href="#bc" textLength="372" lengthAdjust="spacing">SHERAZ ALI · BRANDING · DESIGN · VIDEO · </textPath></text></g>'
            f'<text x="100" y="124" text-anchor="middle" font-size="64" fill="{INK}" font-family="League Gothic, sans-serif">SA</text></svg>')


STAR_LOGO = (f'<svg viewBox="0 0 40 40" aria-hidden="true"><g fill="none" stroke="{VIOLET}" stroke-width="5">'
             '<rect x="9" y="9" width="22" height="22" rx="2"/><rect x="9" y="9" width="22" height="22" rx="2" transform="rotate(45 20 20)"/></g></svg>')

WAVES = (f'<svg viewBox="0 0 120 70" preserveAspectRatio="none" aria-hidden="true"><g fill="none" stroke="{GOLD}" stroke-width="15" stroke-linecap="round">'
         '<path d="M-10 26 q15 -22 30 0 t30 0 t30 0 t30 0 t30 0"/><path d="M-10 52 q15 -22 30 0 t30 0 t30 0 t30 0 t30 0"/></g></svg>')

CUE = ('<svg viewBox="0 0 34 60" aria-hidden="true"><path d="M17 2 V56 M4 44 L17 57 L30 44" fill="none" stroke="#140D2B" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>')


def head(title, desc, page, extra=''):
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="theme-color" content="#7A44F5">
<link rel="canonical" href="{URL}{page}">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{URL}{page}">
<meta property="og:image" content="{URL}assets/img/portrait-sheraz.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
<link rel="icon" href="assets/favicon.png" type="image/png">
{FONTS}
<link rel="stylesheet" href="assets/site.css">
{extra}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
'''


def header(cur):
    def a(href, label):
        c = ' aria-current="page"' if href == cur else ''
        return f'<a href="{href}"{c} data-keep>{label}</a>'
    return f'''<header class="site-head"><div class="wrap">
<a class="brand" href="index.html" aria-label="{NAME}, home">{STAR_LOGO}<span>Sheraz Ali</span></a>
<nav class="nav" aria-label="Primary">
{a('work.html', 'Work')}{a('about.html', 'About')}{a('contact.html', 'Contact')}
<a class="btn" href="contact.html">Start a project</a>
</nav></div></header>
'''


def footer():
    return f'''<footer class="foot"><div class="wrap">
<div class="foot__big display" aria-hidden="true">Sheraz Ali</div>
<div class="foot__row"><span>© 2026 {NAME}. Based in Lahore, working worldwide.</span>
<nav aria-label="Elsewhere"><a href="{INSTAGRAM}" rel="noopener">Instagram</a><a href="{FACEBOOK}" rel="noopener">Facebook</a><a href="{BEHANCE}" rel="noopener">Behance</a><a href="mailto:{EMAIL}">Email</a></nav></div>
</div></footer>
<script src="assets/site.js" defer></script>
</body>
</html>
'''


def cta():
    return f'''<section class="cta reveal">
{burst(12, 70, 96, ORANGE, 170, 'asterisk', 'float', 'right:6%;top:8%', 10)}
{tag(GOLD, 120, 'float2', 'right:22%;bottom:14%', -12)}
{burst(10, 72, 96, '#fff', 90, '', 'float', 'right:3%;bottom:30%')}
<h2 class="display">Let’s make it <span class="l">seen.</span></h2>
<div class="cta__row"><a class="btn btn--gold" href="contact.html">Start a project &nbsp;→</a><span>Or write to <a class="link" href="mailto:{EMAIL}">{EMAIL}</a></span></div>
</section>'''


def by_title(t):
    for p in pieces:
        if p['title'] == t:
            return p
    raise SystemExit('missing piece: ' + t)


def img(p, sizes='(max-width:640px) 90vw, 30vw'):
    return f'<img src="{p["src"]}" srcset="{p["sm"]} 450w, {p["src"]} 900w" sizes="{sizes}" alt="{e(p["title"])}" loading="lazy" decoding="async">'


# ───────────────────────── index
def mpiece(t, src=None):
    p = by_title(t)
    return p

MOSAIC = [
    # cls, title, type, format, image(src, sm), href, tone-class
    ('m-a', 'Against the World', 'Brand identity', 'Campaign poster', by_title('Against the World'), 'work.html?f=brand-identity'),
    ('m-b', 'Naseeha B4I', 'Reel cover', '9:16 vertical', by_title('Naseeha B4I'), 'work.html?f=reel-covers'),
    ('m-c', 'Explore 4.0', 'Case study', 'Full project', {'src': 'assets/img/wide-explore-4.webp', 'sm': 'assets/img/wide-explore-4@sm.webp', 'title': 'Explore 4.0'}, 'explore-4.html'),
    ('m-d', 'Zaiton', 'Logo', 'Mark + wordmark', by_title('Zaiton'), 'work.html?f=logos'),
    ('m-e', 'Spiritual Talk', 'Poster', '4:5 social', by_title('Spiritual Talk — Yasin Asad (II)'), 'work.html?f=posters'),
    ('m-f', 'Traps of Shaytan', 'Thumbnail', '16:9 YouTube', by_title('Traps of Shaytan'), 'work.html?f=thumbnails'),
    ('m-g', 'SA Productions', 'Case study', 'Full project', {'src': 'assets/img/wide-sa-productions.webp', 'sm': 'assets/img/wide-sa-productions@sm.webp', 'title': 'SA Productions'}, 'sa-productions.html'),
]
frames = ''
for cls, title, kind, fmt, p, href in MOSAIC:
    frames += (f'<a class="mc {cls} reveal" href="{href}" aria-label="{e(title)}, {kind}">'
               f'<span class="mc__go" aria-hidden="true">↗</span>'
               f'<h3 class="mc__t">{e(title)}</h3>'
               f'<img src="{p["src"]}" srcset="{p["sm"]} 450w, {p["src"]} 900w" sizes="(max-width:640px) 80vw, 30vw" alt="{e(p["title"])}" loading="lazy" decoding="async">'
               f'<div class="mc__meta"><span><small>Type</small>{kind}</span><span><small>Format</small>{fmt}</span></div></a>\n')

LOGOS = [('logo-naseeha-institute', 'Naseeha Institute'), ('logo-naseeha-foundation', 'Naseeha Foundation'), ('logo-maljha', 'Maljha'),
         ('logo-insights', 'Insights'), ('logo-system', 'System Trainings'), ('logo-virtue', 'Virtue Patch'), ('logo-zaiton', 'Zaiton')]
logos = ''.join(f'<div class="logo reveal"><img src="assets/img/{f}.webp" alt="{n}" loading="lazy"></div>' for f, n in LOGOS)

hero_letters = ''.join(f'<span><i style="--i:{k}">{ch}</i></span>' for k, ch in enumerate('SALAAM'))
hero_letters += '<span><i style="--i:6" class="o">.</i></span>'
ghost_words = 'Branding &nbsp; Graphic Design &nbsp; Video Editing &nbsp; Logos &nbsp; Thumbnails &nbsp; Reel Covers &nbsp; '

index = head(f'{NAME} — Branding and content for Islamic organisations',
             'Graphic designer in Lahore. Brand identity, social design and video for Islamic education and non-profit media.', 'index.html')
index += header('index.html') + f'''
<main id="main">
<section class="hero">
<h1 class="display" aria-label="Salaam">{hero_letters}</h1>
{badge('position:absolute')}
<p class="hero__sub">Branding, graphic design and video for Islamic organisations that want to be <b>seen</b> and remembered.</p>
<div class="hero__social"><a href="{INSTAGRAM}" rel="noopener" aria-label="Instagram">IG</a><a href="{FACEBOOK}" rel="noopener" aria-label="Facebook">FB</a><a href="{BEHANCE}" rel="noopener" aria-label="Behance">Be</a></div>
<a class="hero__cue" href="#what" aria-label="What I do">{CUE}<span>What I do!</span></a>
</section>

<section class="state" id="what">
<div class="ghost display" aria-hidden="true">{ghost_words}{ghost_words}{ghost_words}{ghost_words}</div>
{burst(10, 70, 96, ORANGE, 110, 'asterisk', 'float', 'left:34%;top:11%')}
{tag(GOLD, 110, 'float2', 'left:30%;bottom:23%', 8)}
<div class="wrap">
<h2 class="display reveal">One <span class="pill">{WAVES}</span> designer for all your <span class="swap"><span class="l">Branding</span><span class="o">Graphic</span><span style="color:#B79CFF">Video</span></span> needs</h2>
<div class="state__foot reveal"><a class="btn" href="contact.html">Start a project</a><p>Let’s get your message noticed. Like, really noticed.</p></div>
</div>
</section>
<div class="svcs">
<a class="svc svc--violet dots reveal" href="work.html?f=brand-identity"><span class="go">→</span><span class="n">01</span><div><h3 class="display">Branding</h3><p>Logos, brand guidelines and identity systems that make an organisation instantly recognisable.</p></div></a>
<a class="svc svc--gold dots-d reveal" href="work.html?f=posters"><span class="go">→</span><span class="n">02</span><div><h3 class="display">Graphic Design</h3><p>Posters, carousels, event material, YouTube thumbnails and reel covers, delivered every week.</p></div></a>
<a class="svc svc--orange dots-d reveal" href="contact.html"><span class="go">→</span><span class="n">03</span><div><h3 class="display">Video Editing</h3><p>Reels and YouTube videos, cut to hold attention and carry the message all the way through.</p></div></a>
</div>

<section class="section wrap">
<div class="sec-head"><h2 class="display h-xl">Selected <span class="b">work</span></h2><a class="btn" href="work.html">See all {len(pieces)} &nbsp;→</a></div>
<div class="mosaic">{frames}</div>
</section>

<section class="section wrap">
<div class="sec-head"><h2 class="display h-xl">The <span class="b">journey</span> so far</h2></div>
<div class="bento">
<div class="tile t-a tile--ink plus reveal"><div class="bar"><i></i>{burst(9, 70, 96, ORANGE, 78, 'asterisk', 'float', '')}</div><span class="num l" data-to="7" data-suf="+">7+</span><p>years in graphic design: branding, social media and video.</p></div>
<div class="tile t-c tile--violet dots reveal">{burst(8, 66, 96, INK, 96, 'asterisk', 'float2', 'right:22px;top:20px')}<span class="num" data-to="2">2</span><p>years at Naseeha Institute, now Assistant Manager, Communication Design.</p></div>
<div class="tile t-d tile--gold dots-d reveal">{tag(INK, 70, 'float', 'right:18px;top:18px', 10, GOLD)}<span class="num" data-to="3">3</span><p>posters a day on average, alongside thumbnails and reel covers.</p></div>
<div class="tile t-e tile--orange dots-d reveal"><span class="num" data-to="{len(pieces)//10*10}" data-suf="+">{len(pieces)//10*10}+</span><p>pieces in the archive: posters, covers, thumbnails and identities.</p></div>
<div class="tile t-f tile--ink reveal">{burst(12, 70, 96, VIOLET, 150, 'arrow', 'spinslow', 'right:-20px;top:-20px')}<p class="tile-quote">Made for the scroll. <span class="l">Understood</span> before it’s admired.</p></div>
</div>
</section>

<section class="brands">
<div class="sec-head center"><h2 class="display h-xl">Brands that <span class="l">trust</span> me</h2></div>
<div class="logos">{logos}</div>
</section>

{cta()}
</main>
''' + footer()

# ───────────────────────── work archive
CHIPS = [('all', 'All'), ('posters', 'Posters'), ('carousels', 'Carousels'), ('reel-covers', 'Reel covers'),
         ('thumbnails', 'Thumbnails'), ('logos', 'Logos'), ('brand-identity', 'Brand identity'), ('naseeha', 'Naseeha')]
chips = ''.join(f'<button class="chip" type="button" data-filter="{k}" aria-pressed="false">{v}</button>' for k, v in CHIPS)
pins = ''
for p in pieces:
    pins += (f'<button class="pin" type="button" data-cat="{e(p["cat"])}" data-title="{e(p["title"])}" data-sub="{e(p["sub"])}" data-full="{e(p["src"])}">'
             f'<img src="{p["sm"]}" alt="{e(p["title"])}" width="{p["w"]}" height="{p["h"]}" loading="lazy" decoding="async">'
             f'<span class="pin__t">{e(p["title"])}</span><span class="pin__s">{e(p["sub"])}</span></button>\n')

work = head(f'Work — {NAME}', 'Posters, carousels, reel covers, thumbnails, logos and brand identities for Islamic education and non-profit media.', 'work.html')
work += header('work.html') + f'''
<main id="main" class="wrap">
<div class="page-title"><h1 class="display">Work<span class="o">.</span></h1>
<p>The full archive, newest first. Tap any piece to see it larger.</p></div>
<div class="chips" role="group" aria-label="Filter work by category">{chips}</div>
<p class="count"><span data-count>{len(pieces)}</span> pieces shown</p>
<div class="masonry" data-gallery>
{pins}</div>
</main>
<div class="lb" role="dialog" aria-modal="true" aria-label="Piece viewer"><button class="x" type="button" aria-label="Close">×</button><button class="p" type="button" aria-label="Previous">‹</button><button class="n" type="button" aria-label="Next">›</button><figure><img alt=""><figcaption></figcaption></figure></div>
{cta()}
''' + footer()

# ───────────────────────── about
TOOLS = ['Photoshop', 'Illustrator', 'InDesign', 'Figma', 'After Effects', 'Premiere Pro', 'Procreate', 'Canva']
tools = ''.join(f'<span class="tool">{t}</span>' for t in TOOLS)
ROLES = [
    ('Assistant Manager, Communication Design', 'Naseeha Institute · Lahore', 'Aug 2025 – Present',
     'Posters, YouTube thumbnails, reel covers, event material and brand identities for an Islamic education audience. Joined in Jan 2025 as Assistant, Communication Design.'),
    ('Senior Graphic Designer', 'Insights KSA · Saudi Arabia', 'Feb 2024 – Jan 2025', ''),
    ('Graphic Design Artist', 'Virtue Patch · Lahore', 'Jun 2022 – Jan 2024',
     'YouTube thumbnails built for click-through, and Snapchat tiles made through photo manipulation and digital art.'),
    ('Lead Graphic Designer', 'System Trainings · Lahore', 'Mar 2021 – Feb 2022', 'Social posts and short product videos. Managed the Shopify store.'),
]
roles = ''.join(f'<div class="role"><h3>{t}</h3><div class="o2">{o}</div><div class="d">{d}</div>{f"<p>{x}</p>" if x else ""}</div>' for t, o, d, x in ROLES)

about = head(f'About — {NAME}', 'Graphic designer in Lahore with 7+ years of experience. Most of my work is for Islamic education and non-profit media.', 'about.html')
about += header('about.html') + f'''
<main id="main" class="wrap">
<div class="page-title"><h1 class="display">Hello, I’m<br><span class="b">Sheraz</span><span class="o">.</span></h1></div>
<div class="split">
<div>
<p class="lead reveal">I’m a graphic designer based in Pakistan. Most of my work is for <b>Islamic education</b> and non-profit media — identity systems, campaign posters, reel covers and thumbnails for talks that need to reach someone mid-scroll.</p>
<p class="lead reveal">What I care about is the moment a person stops, and that’s usually one typeface decision and one colour decision away. If you’re making something that has to be understood before it’s admired, we’ll probably get on.</p>
<div class="reveal" style="margin-top:40px"><p class="eyebrow">Tools</p><div class="tools">{tools}</div></div>
<div class="reveal" style="margin-top:48px"><p class="eyebrow">Experience</p><div class="timeline">{roles}</div></div>
<div class="reveal" style="margin-top:48px"><p class="eyebrow">Education</p>
<div class="timeline"><div class="role"><h3>Islamic Studies Diploma</h3><div class="o2">Naseeha Institute</div><div class="d">2025</div></div>
<div class="role"><h3>Bachelor’s, Computer Science</h3><div class="o2">University of Management and Technology (UMT)</div><div class="d">2019 – 2022</div></div></div></div>
</div>
<div class="reveal"><div class="portrait"><img src="assets/img/portrait-sheraz.webp" alt="Portrait of {NAME}" width="900" height="900"></div>
<p style="margin-top:16px;color:var(--mute);font-size:15px">Based in Lahore, Pakistan · working with clients remotely</p>
<div style="margin-top:22px"><a class="btn" href="contact.html">Start a project &nbsp;→</a></div></div>
</div>
</main>
{cta()}
''' + footer()

# ───────────────────────── contact
contact = head(f'Contact — {NAME}', 'Start a project: branding, graphic design or video for Islamic organisations.', 'contact.html')
contact += header('contact.html') + f'''
<main id="main" class="wrap">
<div class="page-title"><span class="pill-live">Available for work</span><h1 class="display" style="margin-top:22px;color:var(--ink);font-size:clamp(110px,20vw,320px)">Let’s make it <span class="b">seen</span><span class="o">.</span></h1></div>
<div class="split" style="padding-bottom:clamp(40px,6vw,90px)">
<div>
<div class="contact-links">
<a href="mailto:{EMAIL}"><span>Email</span><span>{EMAIL}</span></a>
<a href="{INSTAGRAM}" rel="noopener"><span>Instagram</span><span>@imsheraaaz ↗</span></a>
<a href="{BEHANCE}" rel="noopener"><span>Behance</span><span>sherazalidesigns ↗</span></a>
<a href="{FACEBOOK}" rel="noopener"><span>Facebook</span><span>Sheraz Ali Chaudhary ↗</span></a>
</div>
</div>
<div class="panel-gold reveal">
<p class="eyebrow">To get started, send</p>
<ul class="checklist"><li>Who you are and what your organisation does</li><li>What you need: branding, design or video</li><li>Any dates or events it has to meet</li><li>Links to anything you already have</li></ul>
<p style="margin-top:24px;font-size:15px">Based in Lahore, Pakistan · working with clients remotely.</p>
</div>
</div>
</main>
''' + footer()


# ───────────────────────── case pages
CASES = [
    dict(file='sa-productions.html', title='SA Productions', kind='Brand identity · 2025', status='Delivered 2025',
         tags=['Brand identity', 'Motion · Print · Digital'],
         lead='A complete brand identity system for a media and content production house — from the logotype through to motion guidelines, built so every touchpoint reads as the same company.',
         img='work-sa-productoons', alt='SA Productions — hero visual', grad='linear-gradient(120deg,#140D2B 0%,#5B2BD0 60%,#7A44F5 100%)',
         brief_h='One system, broadcast to signage.',
         brief=['SA Productions needed a visual identity that could carry weight across both <strong>digital media and physical print</strong> — from social reels to broadcast overlays to event signage.',
                'The challenge was building something that felt <strong>premium yet approachable</strong>: rooted in the world of production, but sharp enough to stand next to global media brands.',
                'The result is built around a <strong>bold logotype, a disciplined typographic hierarchy</strong> and a colour language that commands attention without shouting.'],
         stats=[('1', 'Identity delivered'), ('5', 'Deliverables'), ('2025', 'Year'), ('∞', 'Scalable system')],
         dv=[('Logo system', 'Primary mark, monogram and responsive lockup variations for every placement size.'),
             ('Colour palette', 'Primary, secondary and neutral brand colours, with usage rules for light and dark placements.'),
             ('Typography scale', 'Display, body and mono hierarchy defined once and applied across all touchpoints.'),
             ('Motion guidelines', 'Logo animation principles for intro and outro sequences, timing included.'),
             ('Social templates', 'Reel covers, story frames and a thumbnail system the team can run without a designer.')],
         extra=('Guidelines document', 'Everything above collected into one file, so the system survives handover.'),
         nxt=dict(title='Explore 4.0', kind='Campaign identity · 2025', file='explore-4.html', img='work-explore-wintercamp')),
    dict(file='explore-4.html', title='Explore 4.0', kind='Campaign identity · 2025', status='Delivered 2025',
         tags=['Event campaign', 'Print · Digital · Motion'],
         lead='Campaign design for a youth winter outdoor camp — event identity, print collateral, social creatives and motion, all cohesive under one umbrella.',
         img='work-explore-wintercamp', alt='Explore 4.0 — winter camp campaign', grad='linear-gradient(120deg,#140D2B 0%,#5B2BD0 45%,#FF5C39 100%)',
         brief_h='Big enough to match the event.',
         brief=['Explore 4.0 is a winter outdoor camp for youth, and it needed an identity that could match the <strong>scale and ambition of the event itself</strong>.',
                'The campaign ran from <strong>event posters and registration flyers</strong> through to social creatives, reel covers and motion intro sequences — every piece traceable to the same source.',
                'The design language leans on <strong>high contrast, raw typography and cold-toned accents</strong> to carry the winter setting and the adventurous spirit of the camp.'],
         stats=[('4.0', 'Edition'), ('5', 'Deliverables'), ('2025', 'Year'), ('Camp', 'Campaign type')],
         dv=[('Event identity', 'Logo mark, wordmark and a badge system built specifically for Explore 4.0.'),
             ('Poster series', 'A2 event posters plus announcement and speaker posters, printed and digital.'),
             ('Social campaign', 'Instagram posts, stories, countdown frames and reel covers on one grid.'),
             ('Registration kit', 'Flyers, brochures and informational print collateral for sign-up.'),
             ('Motion intro', 'Animated intro and outro sequences for the event’s reels and recaps.')],
         extra=('One grid throughout', 'A single layout system so a banner, a poster and a feed post stay related.'),
         nxt=dict(title='SA Productions', kind='Brand identity · 2025', file='sa-productions.html', img='work-sa-productoons')),
]
TONES = ['dv--violet', 'dv--gold', 'dv--coral', 'dv--ink', 'dv--ice']
STONES = ['sx--violet', 'sx--gold', 'sx--coral', 'sx--ink']
for c in CASES:
    stats = ''.join(f'<div class="sx {STONES[k]} reveal"><span class="sx__n display">{e(n)}</span><span class="sx__l">{e(l)}</span></div>' for k, (n, l) in enumerate(c['stats']))
    dvs = ''.join(f'<div class="dv {TONES[k % 5]} reveal"><span class="dv__n">{k + 1:02d}</span><h3>{e(t)}</h3><p>{e(d)}</p></div>' for k, (t, d) in enumerate(c['dv']))
    dvs += f'<div class="dv dv--dark reveal"><span class="dv__n">+</span><h3>{e(c["extra"][0])}</h3><p>{e(c["extra"][1])}</p></div>'
    paras = ''.join(f'<p>{x}</p>' for x in c['brief'])
    n = c['nxt']
    page = head(f'{c["title"]} — {NAME}', c['lead'], c['file'])
    page += header('work.html') + f"""
<main id="main">
<section class="wrap case-top">
<p class="eyebrow b">{e(c['kind'])}</p>
<h1 class="display">{e(c['title'])}<span class="o">.</span></h1>
<p class="case-lead">{e(c['lead'])}</p>
<div class="tags"><span class="pill-live">{e(c['status'])}</span>{''.join(f'<span class="tag">{e(x)}</span>' for x in c['tags'])}</div>
</section>
<section class="wrap" style="padding-top:clamp(24px,3vw,44px)">
<figure class="case-hero reveal" style="background:{c['grad']}">
{burst(10, 70, 96, ORANGE, 120, 'asterisk', 'float', 'right:3%;top:-30px')}
<img src="assets/img/{c['img']}.webp" srcset="assets/img/{c['img']}@sm.webp 800w, assets/img/{c['img']}.webp 1600w" sizes="(max-width:1000px) 92vw, 1100px" alt="{e(c['alt'])}" width="1600" height="900" decoding="async">
</figure>
</section>
<section class="section wrap">
<div class="split">
<div><p class="eyebrow b reveal">The brief</p><h2 class="display h-lg reveal">{e(c['brief_h'])}</h2><div class="case-copy reveal">{paras}</div></div>
<div class="sxgrid">{stats}</div>
</div>
</section>
<section class="section wrap">
<p class="eyebrow b reveal">Deliverables</p><h2 class="display h-xl reveal" style="margin-bottom:clamp(20px,3vw,40px)">What was handed over<span class="o">.</span></h2>
<div class="dvgrid">{dvs}</div>
</section>
<section class="section wrap">
<a class="nextcase reveal" href="{n['file']}" style="background:{CASES[1]['grad'] if n['file'] == 'explore-4.html' else CASES[0]['grad']}">
<span class="eyebrow">Next project</span>
<span class="nextcase__t display">{e(n['title'])}</span>
<span class="nextcase__k">{e(n['kind'])} &nbsp;→</span>
<img src="assets/img/{n['img']}.webp" alt="" loading="lazy" decoding="async">
</a>
</section>
{cta()}
</main>
""" + footer()
    open(os.path.join(SITE, c['file']), 'w', encoding='utf8').write(page)

for name, content in [('index.html', index), ('work.html', work), ('about.html', about), ('contact.html', contact)]:
    open(os.path.join(SITE, name), 'w', encoding='utf8').write(content)
print('built', len(pieces), 'pieces')
