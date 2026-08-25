#!/usr/bin/env python3
"""
════════════════════════════════════════════════════════════════════
  RUN THIS AFTER EDITING content.py
════════════════════════════════════════════════════════════════════

    python build.py

It regenerates every optimized image, then writes the three pages:

    index.html     the masonry grid of your work
    about.html     portrait, intro, tools, clients
    contact.html   ways to reach you

All three share one head and one icon rail, generated here, so they can
never drift apart.

The case-study pages (sa-productions.html, explore-4.html) are hand-written
and are not touched.
"""
import os
import re
import sys

import content
import optimize
import icons
import casepage
import discover

HERE = os.path.dirname(os.path.abspath(__file__))
S = content.SITE


def esc(s):
    return (str(s).replace('&', '&amp;').replace('"', '&quot;')
            .replace('<', '&lt;').replace('>', '&gt;'))


def tag_slug(t):
    return re.sub(r'[^a-z0-9]+', '-', t.lower()).strip('-')


# ── shared chrome ───────────────────────────────────────────────────

def head(title, desc, canonical, og_img):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>

<meta name="description" content="{esc(desc)}">
<meta name="theme-color" content="#ffffff">
<link rel="canonical" href="{S['base']}{canonical}">

<meta property="og:type" content="website">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{S['base']}{canonical}">
<meta property="og:image" content="{S['base']}{og_img}">
<meta name="twitter:card" content="summary_large_image">

{ICON_LINKS}

<script>document.documentElement.classList.add('js');</script>

<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet"
      href="https://fonts.googleapis.com/css2?family=Roboto:wght@300;400;500;700&display=swap">
<link rel="stylesheet" href="assets/styles.css">
</head>
<body>
'''


# Tab icon. His own mark when there is one, otherwise the generated "SA" square.
# The PNG is listed first so browsers that support both take the real mark.
if S.get('logo_img'):
    ICON_LINKS = ('<link rel="icon" href="assets/favicon.png" type="image/png">\n'
                  '<link rel="apple-touch-icon" href="assets/favicon.png">')
else:
    ICON_LINKS = ('<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">\n'
                  '<link rel="apple-touch-icon" href="assets/favicon.svg">')


RAIL_ITEMS = [
    ('index.html',   'grid',     'Work'),
    ('about.html',   'person',   'About'),
    ('contact.html', 'mail',     'Contact'),
]


def rail(active):
    """The fixed icon rail. Icon-only, but every item carries a real label for
    screen readers and a tooltip for everyone else."""
    links = ''
    for href, icon, label in RAIL_ITEMS:
        cur = ' aria-current="page"' if href == active else ''
        links += (f'    <a class="rail__item" href="{href}"{cur} '
                  f'aria-label="{label}" data-tip="{label}">\n'
                  f'      <svg class="ico" aria-hidden="true" focusable="false">'
                  f'<use href="#i-{icon}"></use></svg>\n'
                  f'    </a>\n')

    social = ''
    for href, icon, label in [
        (S['instagram'], 'instagram', 'Instagram'),
        (S['facebook'], 'facebook', 'Facebook'),
        ('mailto:' + S['email'], 'mail', 'Email'),
    ]:
        social += (f'    <a class="rail__item" href="{href}" target="_blank" '
                   f'rel="noopener" aria-label="{label}" data-tip="{label}">\n'
                   f'      <svg class="ico" aria-hidden="true" focusable="false">'
                   f'<use href="#i-{icon}"></use></svg>\n'
                   f'    </a>\n')

    # His mark, or the two-letter fallback if `logo_img` is removed. The <img>
    # carries no alt: the link already has an aria-label, and repeating the name
    # would make a screen reader announce it twice.
    if S.get('logo_img'):
        mark = ('<img src="assets/img/brand-mark.webp" alt="" width="44" '
                'height="44" decoding="async">')
        logo_cls = 'rail__logo rail__logo--img'
    else:
        mark = esc(S['logo_text'])
        logo_cls = 'rail__logo'

    return f'''<a class="skip-link" href="#main">Skip to content</a>

<nav class="rail" aria-label="Primary">
  <a class="{logo_cls}" href="index.html" aria-label="{esc(S['name'])} — home">
    {mark}
  </a>
  <div class="rail__group">
{links}  </div>
  <div class="rail__group rail__group--end">
{social}  </div>
</nav>
'''


def foot():
    return f'''<button class="fab" data-back-to-top aria-label="Back to top">
  <svg class="ico" aria-hidden="true" focusable="false"><use href="#i-arrow-up"></use></svg>
</button>

<script src="assets/main.js" defer></script>
</body>
</html>
'''


# ── the grid ────────────────────────────────────────────────────────

SIZES_ATTR = ('(max-width: 640px) 46vw, (max-width: 1024px) 30vw, '
              '(max-width: 1440px) 22vw, 260px')


def pin(item, native):
    """One masonry card."""
    kind = content.kind_of(item)
    slug = content.slug_of(item)
    ratio = content.ratio_of(item)
    cls, w, h = content.RATIOS[ratio]
    title = item.get('title', '')
    cats = ' '.join(tag_slug(t) for t in item.get('tags', []))

    url = content.clean_url(item.get('url'))
    if kind == 'yt':
        url = f"https://www.youtube.com/watch?v={item['yt']}"
    where = content.platform_of(url)

    meta = item.get('title_note') or ratio
    nat = native.get(f'work-{slug}')
    if nat:
        meta = f'{ratio} · {nat[0]} × {nat[1]}'

    data = [f'data-cat="{cats}"', f'data-title="{esc(title)}"',
            f'data-label="{esc(meta)}"']
    badge = ''
    if url:
        data.append(f'data-link="{url}"')
        data.append(f'data-link-label="{where}"')
        badge = ('\n      <span class="pin__badge" title="Posted on '
                 f'{where}"><svg class="ico" aria-hidden="true" '
                 'focusable="false"><use href="#i-external"></use></svg></span>')

    # media
    if kind == 'local':
        media = (
            f'      <img src="assets/img/work-{slug}.webp" alt="{esc(title)}"\n'
            f'           srcset="assets/img/work-{slug}@sm.webp {w // 2}w,\n'
            f'                   assets/img/work-{slug}.webp {w}w"\n'
            f'           sizes="{SIZES_ATTR}"\n'
            f'           width="{w}" height="{h}" loading="lazy" decoding="async">\n')
    elif kind == 'yt':
        media = (
            f'      <img src="https://i.ytimg.com/vi/{item["yt"]}/maxresdefault.jpg"\n'
            f'           alt="{esc(title)} — YouTube thumbnail"\n'
            f'           width="{w}" height="{h}" loading="lazy" decoding="async">\n')
    else:
        # No src at all: the poster is fetched from Instagram at page load.
        # Ships without an src so a failure can never paint a broken image.
        media = (f'      <img alt="{esc(title)} — poster from {where}"\n'
                 f'           width="{w}" height="{h}" loading="lazy" decoding="async">\n')
        data.append(f'data-ig="{url}"')

    slides = item.get('slides') or []
    if slides:
        data.append('data-slides="' + ','.join(
            f'assets/img/work-{sl["slug"]}.webp' for sl in slides) + '"')
        badge = ('\n      <span class="pin__count" title="'
                 f'{len(slides)} slides">{len(slides)}<svg class="ico" '
                 'aria-hidden="true" focusable="false">'
                 '<use href="#i-layers"></use></svg></span>')

    live = ' pin--live' if kind == 'live' else ''
    zoom = ('      <span class="pin__zoom"><svg class="ico" aria-hidden="true" '
            'focusable="false"><use href="#i-expand"></use></svg></span>')

    # A piece with its own case study navigates; everything else opens the viewer.
    page = item.get('page')
    if page:
        open_tag = (f'  <a class="pin pin--{cls}{live} reveal" href="{page}"\n'
                    f'     {" ".join(data)}>')
        close_tag = '  </a>'
        zoom = ('      <span class="pin__zoom"><svg class="ico" aria-hidden="true" '
                'focusable="false"><use href="#i-arrow-right"></use></svg></span>')
        cap_note = 'Case study'
    else:
        open_tag = (f'  <figure class="pin pin--{cls}{live} reveal" tabindex="0" '
                    f'role="button"\n          {" ".join(data)}>')
        close_tag = '  </figure>'
        cap_note = (item.get('tags') or [''])[0]
        # Show when it was made, if declared — recency is worth surfacing.
        if item.get('date'):
            y, m, _d = item['date'].split('-')
            months = ('Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec').split()
            cap_note = f'{cap_note} · {months[int(m) - 1]} {y}'.strip(' ·')

    cap_tag = 'figcaption' if not page else 'div'
    return (f'{open_tag}\n'
            f'    <div class="pin__media">\n'
            f'{media}{zoom}{badge}\n'
            f'    </div>\n'
            f'    <{cap_tag} class="pin__cap">\n'
            f'      <p class="t">{esc(title)}</p>\n'
            f'      <p class="s"{" data-ig-credit" if kind == "live" else ""}>'
            f'{esc(cap_note) if kind != "live" else "Loading from Instagram…"}</p>\n'
            f'    </{cap_tag}>\n'
            f'{close_tag}\n')


def region_chips(work):
    out = ['  <button class="chip" data-filter="all" aria-pressed="true">All</button>\n']
    for t in content.chips(work):
        out.append(f'  <button class="chip" data-filter="{tag_slug(t)}" '
                   f'aria-pressed="false">{esc(t)}</button>\n')
    return ''.join(out)


def region_grid(present, native, work):
    out = []
    for it in work:
        if it.get('src') and content.slug_of(it) not in present:
            continue          # file missing and never optimized — skip, don't ship
        out.append(pin(it, native))
    return ''.join(out)


# ── pages ───────────────────────────────────────────────────────────

def page_index(present, native, work):
    shown = sum(1 for it in work
                if not it.get('src') or content.slug_of(it) in present)
    return (
        head(f"{S['name']} — {S['role']}", S['blurb'], '', f"assets/img/{content.SOCIAL['index']}.jpg")
        + icons.sprite()
        + rail('index.html')
        + f'''
<div class="shell">
  <header class="topbar">
    <div class="topbar__id">
      <h1>{esc(S['name'])}</h1>
      <p>{esc(S['role'])} · {esc(S['blurb'])}</p>
    </div>
    <div class="topbar__actions">
      <span class="pill pill--status"><span class="dot"></span>Available for work</span>
      <a class="btn btn-filled btn-sm" href="contact.html">Get in touch</a>
    </div>
  </header>

  <div class="chipbar" role="group" aria-label="Filter work by category" data-native-scroll>
{region_chips(work)}  </div>

  <main id="main">
    <p class="sr-only" aria-live="polite"><span data-count>{shown}</span> pieces shown</p>
    <div class="masonry" data-gallery>
{region_grid(present, native, work)}    </div>
  </main>
</div>

'''
        + viewer()
        + foot()
    )


def viewer():
    return '''<div class="lightbox" id="lightbox" role="dialog" aria-modal="true"
     aria-label="Artwork preview" aria-hidden="true">
  <div class="lightbox__panel">
    <button class="icon-btn lightbox__close" data-lb-close aria-label="Close preview">
      <svg class="ico" aria-hidden="true" focusable="false"><use href="#i-close"></use></svg>
    </button>
    <div class="lightbox__fig">
      <img data-lb-img alt="">
    </div>
    <div class="lightbox__info">
      <p class="label" data-lb-cat></p>
      <h2 class="title" data-lb-title></h2>
      <p class="body body--sm">Designed by ''' + esc(S['name']) + '''</p>
      <a class="btn btn-tonal btn-sm lightbox__link" data-lb-link target="_blank" rel="noopener" hidden>
        <svg class="ico" aria-hidden="true" focusable="false"><use href="#i-external"></use></svg>
        <span data-lb-link-text>View original</span>
      </a>
      <div class="spacer"></div>
      <div class="lightbox__nav">
        <button class="icon-btn" data-lb-prev aria-label="Previous">
          <svg class="ico" aria-hidden="true" focusable="false"><use href="#i-arrow-left"></use></svg>
        </button>
        <button class="icon-btn" data-lb-next aria-label="Next">
          <svg class="ico" aria-hidden="true" focusable="false"><use href="#i-arrow-right"></use></svg>
        </button>
        <span class="lightbox__count" data-lb-count></span>
      </div>
    </div>
  </div>
</div>

'''


def page_about(present, native):
    port = content.PORTRAIT[0]
    pw, ph = content.RATIOS[port.get('ratio', '4:5')][1:]
    logos = ''
    for lg in content.CLIENT_LOGOS:
        if lg['slug'] not in present:
            continue
        logos += (
            '      <figure>\n'
            '        <picture>\n'
            f'          <source type="image/webp" srcset="assets/img/logo-{lg["slug"]}.webp">\n'
            f'          <img src="assets/img/logo-{lg["slug"]}.png" alt="{esc(lg["name"])}"\n'
            '               width="480" height="300" loading="lazy" decoding="async">\n'
            '        </picture>\n'
            '      </figure>\n')

    return (
        head(f"About — {S['name']}",
             f"{S['name']} is a graphic designer working across brand identity and "
             "social design for Islamic education and non-profit media.",
             "about.html", f"assets/img/{content.SOCIAL['about']}.jpg")
        + icons.sprite()
        + rail('about.html')
        + f'''
<div class="shell">
  <main id="main" class="page">
    <div class="page__grid">
      <div>
        <p class="eyebrow">About</p>
        <h1 class="headline" style="margin-bottom:24px">Hello — I'm {esc(S['name'])}.</h1>
        <div class="body body--lg" style="margin-bottom:32px">
          <p>
            I'm a graphic designer based in Pakistan. Most of my work is for Islamic
            education and non-profit media — identity systems, campaign posters, reel
            covers and thumbnails for talks that need to reach someone mid-scroll.
            What I care about is the moment a person stops, and that's usually one
            typeface decision and one colour decision away. If you're making something
            that has to be understood before it's admired, we'll probably get on.
          </p>
        </div>

        <h2 class="label" style="margin-bottom:12px">Tools</h2>
        <div class="tags" style="margin-bottom:36px">
          <span class="tag">Illustrator</span>
          <span class="tag">Photoshop</span>
          <span class="tag">InDesign</span>
          <span class="tag">Figma</span>
          <span class="tag">After Effects</span>
          <span class="tag">Premiere Pro</span>
          <span class="tag">Procreate</span>
        </div>

        <h2 class="label" style="margin-bottom:4px">Where I've worked</h2>
        <div class="rows" style="margin-bottom:36px">
          <div class="row">
            <div>
              <p class="row__role">Graphic Designer</p>
              <p class="row__org">Naseeha Foundation</p>
            </div>
            <p class="row__yr">Current</p>
          </div>
          <div class="row">
            <div>
              <p class="row__role">Brand &amp; Social Design</p>
              <p class="row__org">Freelance — identity, covers, campaign artwork</p>
            </div>
            <p class="row__yr">Ongoing</p>
          </div>
        </div>

        <h2 class="label" style="margin-bottom:20px">Brands I've designed for</h2>
        <div class="logos">
<!-- BEGIN:clients -->
{logos}<!-- END:clients -->
        </div>
      </div>

      <div>
        <figure class="portrait">
          <img src="assets/img/portrait-{port['slug']}.webp"
               srcset="assets/img/portrait-{port['slug']}@sm.webp 500w,
                       assets/img/portrait-{port['slug']}.webp 900w"
               sizes="(max-width: 900px) 92vw, 380px"
               alt="{esc(port['title'])}, seated, surrounded by hand-drawn lettering"
               width="{pw}" height="{ph}" decoding="async">
        </figure>
        <p class="body body--sm" style="margin-top:16px">
          Based in Pakistan · working with clients remotely
        </p>
        <a class="btn btn-filled" style="margin-top:24px" href="contact.html">
          Start a project
          <svg class="ico" aria-hidden="true" focusable="false"><use href="#i-arrow-right"></use></svg>
        </a>
      </div>
    </div>
  </main>
</div>

'''
        + foot()
    )


def page_contact(present, native):
    return (
        head(f"Contact — {S['name']}",
             f"Get in touch with {S['name']} about brand identity, campaign artwork "
             "or social design.",
             "contact.html", f"assets/img/{content.SOCIAL['contact']}.jpg")
        + icons.sprite()
        + rail('contact.html')
        + f'''
<div class="shell">
  <main id="main" class="page">
    <div class="cta">
      <span class="dots" aria-hidden="true"><i></i><i></i><i></i><i></i></span>
      <h1 class="headline" style="margin-top:20px">Got something that needs designing?</h1>
      <p class="body body--lg measure" style="margin-inline:auto">
        Tell me what it's for and who it's for. I'll tell you honestly whether I'm the
        right person and what it would take.
      </p>

      <div class="cta__actions">
        <a class="btn btn-filled" href="mailto:{S['email']}">
          <svg class="ico" aria-hidden="true" focusable="false"><use href="#i-mail"></use></svg>
          {S['email']}
        </a>
        <a class="btn btn-outline" href="{S['instagram']}" target="_blank" rel="noopener">
          Message on Instagram
        </a>
      </div>

      <div class="social">
        <a href="{S['instagram']}" target="_blank" rel="noopener">
          Instagram <svg class="ico" aria-hidden="true" focusable="false"><use href="#i-external"></use></svg>
        </a>
        <a href="{S['facebook']}" target="_blank" rel="noopener">
          Facebook <svg class="ico" aria-hidden="true" focusable="false"><use href="#i-external"></use></svg>
        </a>
        <a href="mailto:{S['email']}">
          Email <svg class="ico" aria-hidden="true" focusable="false"><use href="#i-mail"></use></svg>
        </a>
      </div>
    </div>
  </main>
</div>

'''
        + foot()
    )


# ── main ────────────────────────────────────────────────────────────

def main():
    print('\n[1/2] images')
    auto, unmatched, restored, dupes = discover.discover()
    if restored:
        print('  originals not on disk — these came from assets/img/_manifest.json:')
        for r in restored:
            print(f'     {r}')
    # Explicit entries first so hand-written titles win, then whatever turned
    # up in the auto folders, then a pass that stops the masonry running long
    # columns of one shape.
    work = discover.interleave(content.WORK + auto)
    made, missing, native, mismatched = optimize.run(work)
    optimize.favicon()
    if auto:
        print(f'\n  auto-discovered {len(auto)} piece(s) not listed in content.py:')
        for a in auto:
            print(f'     {a["ratio"]:>4}  {a["title"]}'
                  f'{"  (" + a["date"] + ")" if a["date"] else ""}')
    if dupes:
        print(f'\n  skipped {len(dupes)} duplicate(s) — same image already in the grid:')
        for src, kept in dupes:
            print(f'     {src}\n       same bytes as {kept}')
    for rel, size in unmatched:
        print(f'  ⚠  {rel} is {size} — no supported ratio is close, so it was '
              'skipped. Add its ratio to content.RATIOS or list it in WORK.')

    present = set()
    for key in native:
        group, slug = key.split('-', 1)
        present.add(slug)

    print('\n[2/2] pages')
    pages = {
        'index.html':   page_index(present, native, work),
        'about.html':   page_about(present, native),
        'contact.html': page_contact(present, native),
    }
    for name, html in pages.items():
        with open(os.path.join(HERE, name), 'w', encoding='utf-8') as f:
            f.write(html)
        print(f'  {name:16s} written')

    for cs in content.CASE_STUDIES:
        html = casepage.render(cs, head, icons.sprite, rail, foot)
        with open(os.path.join(HERE, cs['file']), 'w', encoding='utf-8') as f:
            f.write(html)
        print(f'  {cs["file"]:16s} written')

    kinds = {k: sum(1 for i in work if content.kind_of(i) == k)
             for k in ('local', 'yt', 'live')}
    print(f'\nDone. {len(work)} pieces in the grid '
          f'({kinds["local"]} local, {kinds["yt"]} YouTube, {kinds["live"]} live) '
          f'across {len(content.chips(work))} categories.')

    status = 0
    if mismatched:
        print('\n⚠  declared ratio does not match the file:')
        for slug, actual, declared in mismatched:
            print(f'     "{slug}" is {actual} but you wrote ratio=\'{declared}\' '
                  '— it will be cropped. Fix the ratio in content.py.')
        status = 1
    if missing:
        print(f'\n⚠  {len(missing)} entry with no image file, skipped:')
        for group, slug, src in missing:
            print(f'     "{slug}" wants {src} — put it in this folder and rebuild.')
        status = 1
    return status


if __name__ == '__main__':
    sys.exit(main())
