#!/usr/bin/env python3
"""Renders a case-study page from a CASE_STUDIES dict in content.py.

Kept in its own file so the long HTML template isn't tangled up with the
grid builder. build.py imports render() and passes it the shared head/rail
so every page on the site carries identical chrome.
"""
import content

S = content.SITE


def _esc(s):
    return (str(s).replace('&', '&amp;').replace('"', '&quot;')
            .replace('<', '&lt;').replace('>', '&gt;'))


def render(cs, head, sprite, rail, foot):
    hero = cs['hero']
    hw, hh = content.RATIOS['16:9'][1], content.RATIOS['16:9'][2]

    pills = []
    for i, p in enumerate(cs['pills']):
        dot = '<span class="dot"></span>' if i == 0 else ''
        cls = 'pill pill--status' if i == 0 else 'pill'
        pills.append(f'      <span class="{cls}">{dot}{_esc(p)}</span>')
    pills = '\n'.join(pills)

    # brief paragraphs already contain intentional <strong> markup
    brief = '\n'.join(f'            <p>{p}</p>' for p in cs['brief'])

    stats = '\n'.join(
        f'              <div class="stat"><p class="n">{_esc(n)}</p>'
        f'<p class="l">{_esc(l)}</p></div>'
        for n, l in cs['stats'])

    delivs = []
    for icon, title, desc in cs['deliverables']:
        delivs.append(
            '        <div class="svc reveal">\n'
            f'          <div class="svc__icon"><svg class="ico" aria-hidden="true"'
            f' focusable="false"><use href="#i-{icon}"></use></svg></div>\n'
            f'          <h3>{_esc(title)}</h3>\n'
            f'          <p class="body body--sm">{_esc(desc)}</p>\n'
            '        </div>')
    delivs = '\n'.join(delivs)

    nxt = next((c for c in content.CASE_STUDIES if c['file'] == cs.get('next')), None)
    next_block = ''
    if nxt:
        nw = nxt['hero']
        next_block = (
            '\n    <section class="section--tight">\n'
            '      <p class="eyebrow reveal">Next project</p>\n'
            f'      <a class="pin pin--16x9 reveal" href="{nxt["file"]}" style="max-width:620px">\n'
            '        <div class="pin__media">\n'
            f'          <img src="assets/img/work-{nw}.webp" alt="{_esc(nxt["title"])}"\n'
            f'               srcset="assets/img/work-{nw}@sm.webp 800w,\n'
            f'                       assets/img/work-{nw}.webp 1600w"\n'
            '               sizes="(max-width: 900px) 92vw, 620px"\n'
            f'               width="{hw}" height="{hh}" loading="lazy" decoding="async">\n'
            '          <span class="pin__zoom"><svg class="ico" aria-hidden="true"'
            ' focusable="false"><use href="#i-arrow-right"></use></svg></span>\n'
            '        </div>\n'
            '        <div class="pin__cap">\n'
            f'          <p class="t">{_esc(nxt["title"])}</p>\n'
            f'          <p class="s">{_esc(nxt["eyebrow"])}</p>\n'
            '        </div>\n'
            '      </a>\n'
            '    </section>\n')

    body = f'''
<div class="shell">
  <main id="main" class="page">

    <p class="eyebrow">{_esc(cs['eyebrow'])}</p>
    <h1 class="display" style="max-width:16ch">{_esc(cs['title'])}</h1>
    <p class="body body--lg measure" style="margin-top:20px">{_esc(cs['lede'])}</p>
    <div class="chips" style="margin-top:28px">
{pills}
    </div>

    <figure class="reveal" style="margin-top:44px">
      <div class="case-hero">
        <img src="assets/img/work-{hero}.webp" alt="{_esc(cs['title'])} — hero visual"
             srcset="assets/img/work-{hero}@sm.webp 800w,
                     assets/img/work-{hero}.webp 1600w"
             sizes="(max-width: 1100px) 92vw, 1020px"
             width="{hw}" height="{hh}" decoding="async">
      </div>
      <figcaption class="body body--sm" style="margin-top:12px">{_esc(cs['hero_cap'])}</figcaption>
    </figure>

    <section class="section--tight">
      <div class="page__grid">
        <div>
          <p class="eyebrow reveal">The brief</p>
          <h2 class="headline reveal" style="margin-bottom:24px">{_esc(cs['brief_head'])}</h2>
          <div class="body reveal stack-16">
{brief}
          </div>
        </div>
        <div class="reveal">
          <div class="stats">
{stats}
          </div>
        </div>
      </div>
    </section>

    <section class="section--tight">
      <p class="eyebrow reveal">Deliverables</p>
      <h2 class="headline reveal" style="margin-bottom:32px">What was handed over.</h2>
      <div class="grid grid--3">
{delivs}
      </div>
    </section>
{next_block}
    <section class="section--tight">
      <div class="cta reveal">
        <span class="dots" aria-hidden="true"><i></i><i></i><i></i><i></i></span>
        <h2 class="headline" style="margin-top:20px">Need something built like this?</h2>
        <p class="body body--lg measure" style="margin-inline:auto">
          Tell me what it's for and who it's for, and I'll tell you what it would take.
        </p>
        <div class="cta__actions">
          <a class="btn btn-filled" href="contact.html">
            <svg class="ico" aria-hidden="true" focusable="false"><use href="#i-mail"></use></svg>
            Get in touch
          </a>
          <a class="btn btn-outline" href="index.html">See all work</a>
        </div>
      </div>
    </section>

  </main>
</div>

'''

    return (head(f"{cs['title']} — {S['name']}", cs['lede'], cs['file'],
                 f'assets/img/work-{hero}.jpg')
            + sprite() + rail('') + body + foot())
