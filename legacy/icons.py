#!/usr/bin/env python3
"""Inline SVG icon sprite.

Called by build.py — you don't normally run this yourself.

Replaces Material Symbols icon-font placeholders with an inline SVG sprite.

Why: the icon font is a third-party request, and until it loads the browser
paints the ligature text — so a slow or blocked fonts.googleapis.com shows the
words "palette", "arrow_forward", "mail" inside the buttons. Inline SVG has no
network dependency and cannot degrade that way.
"""
import os, re, glob

HERE = os.path.dirname(os.path.abspath(__file__))
BUILD = HERE

# Material Symbols ligature name -> sprite id
MAP = {
    'menu': 'menu', 'close': 'close',
    'arrow_forward': 'arrow-right', 'arrow_back': 'arrow-left',
    'arrow_downward': 'arrow-down', 'arrow_upward': 'arrow-up',
    'mail': 'mail', 'open_in_new': 'external', 'open_in_full': 'expand',
    'palette': 'palette', 'auto_stories': 'book', 'smartphone': 'phone',
    'campaign': 'megaphone', 'text_fields': 'type', 'movie': 'film',
    'workspaces': 'layers', 'wallpaper': 'image', 'description': 'doc',
    'grid_view': 'grid', 'menu_book': 'book',
}

PATHS = {
    'menu':        '<path d="M4 7h16M4 12h16M4 17h16"/>',
    'close':       '<path d="M6 6l12 12M18 6L6 18"/>',
    'arrow-right': '<path d="M5 12h14M13 6l6 6-6 6"/>',
    'arrow-left':  '<path d="M19 12H5M11 18l-6-6 6-6"/>',
    'arrow-down':  '<path d="M12 5v14M6 13l6 6 6-6"/>',
    'arrow-up':    '<path d="M12 19V5M6 11l6-6 6 6"/>',
    'mail':        '<rect x="3" y="5" width="18" height="14" rx="2"/>'
                   '<path d="M3.5 7.5L12 13.5l8.5-6"/>',
    'external':    '<path d="M14 4h6v6M20 4l-8 8"/>'
                   '<path d="M18 13.5V18a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h4.5"/>',
    'expand':      '<path d="M14 4h6v6M20 4l-7 7M10 20H4v-6M4 20l7-7"/>',
    'palette':     '<path d="M4 20c.2-2.2 1.4-3.3 3.2-3.7L15.3 4.9a1.8 1.8 0 0 1 2.6-.3l1.5 1.3a1.8 1.8 0 0 1 .2 2.6L9.1 18.7C8.1 19.7 6.3 20.1 4 20z"/>'
                   '<path d="M14.2 6.6l3.4 3"/>',
    'book':        '<path d="M12 6.5v13"/>'
                   '<path d="M12 6.5C10.4 5.2 7.9 4.5 5 4.5v13c2.9 0 5.4.7 7 2 1.6-1.3 4.1-2 7-2v-13c-2.9 0-5.4.7-7 2z"/>',
    'phone':       '<rect x="7" y="3" width="10" height="18" rx="2.2"/><path d="M11 18h2"/>',
    'megaphone':   '<path d="M3 11v2a1 1 0 0 0 1 1h3l7 4V6L7 10H4a1 1 0 0 0-1 1z"/>'
                   '<path d="M17 9.6a3.6 3.6 0 0 1 0 4.8"/>'
                   '<path d="M19.6 7a7.2 7.2 0 0 1 0 10"/>',
    'type':        '<path d="M4 7.5V5h16v2.5M12 5v14M9 19h6"/>',
    'film':        '<rect x="3" y="5" width="18" height="14" rx="2.4"/>'
                   '<path d="M10.6 9.4l4.6 2.6-4.6 2.6z"/>',
    'layers':      '<path d="M12 3l8.2 4.6-8.2 4.6L3.8 7.6 12 3z"/>'
                   '<path d="M3.8 12.2L12 16.8l8.2-4.6M3.8 16.6L12 21.2l8.2-4.6"/>',
    'image':       '<rect x="3" y="5" width="18" height="14" rx="2"/>'
                   '<circle cx="8.6" cy="10" r="1.5"/>'
                   '<path d="M4 18l5-4.6 3.8 3.6L16 14l4.6 4.4"/>',
    'doc':         '<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/>'
                   '<path d="M14 3v5h5M9 13.5h6M9 17h4.5"/>',
    'person':      '<circle cx="12" cy="8" r="3.6"/>'
                   '<path d="M4.5 20c.6-3.7 3.7-5.6 7.5-5.6s6.9 1.9 7.5 5.6"/>',
    'instagram':   '<rect x="3.2" y="3.2" width="17.6" height="17.6" rx="5"/>'
                   '<circle cx="12" cy="12" r="4"/>'
                   '<circle cx="17" cy="7" r="1.1" fill="currentColor" stroke="none"/>',
    'facebook':    '<path d="M14.8 8.2h2.4V4.9h-2.6c-2.5 0-4 1.5-4 4.1v1.9H8.4v3.3h2.2V21h3.5v-6.8h2.4l.4-3.3h-2.8V9.4c0-.8.3-1.2 1.1-1.2z"/>',
    'grid':        '<rect x="4" y="4" width="7" height="7" rx="1.4"/>'
                   '<rect x="13" y="4" width="7" height="7" rx="1.4"/>'
                   '<rect x="4" y="13" width="7" height="7" rx="1.4"/>'
                   '<rect x="13" y="13" width="7" height="7" rx="1.4"/>',
}

# NOTE: presentation attributes on the sprite's root <svg> are NOT inherited
# across a <use> shadow boundary, so they must live on each <symbol>. (The .ico
# CSS rule sets the same properties as a second line of defence.)
SYM_ATTRS = ('fill="none" stroke="currentColor" stroke-width="1.7" '
             'stroke-linecap="round" stroke-linejoin="round"')


def sprite():
    syms = ''.join(
        f'<symbol id="i-{k}" viewBox="0 0 24 24" {SYM_ATTRS}>{v}</symbol>'
        for k, v in sorted(PATHS.items())
    )
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" aria-hidden="true" focusable="false" '
        'style="position:absolute;width:0;height:0;overflow:hidden">'
        f'{syms}</svg>\n'
    )

SPAN = re.compile(
    r'<span class="msym"(?P<attrs>[^>]*)>(?P<name>[a-z_]+)</span>'
)

def convert(html):
    def repl(m):
        name = m.group('name')
        icon = MAP.get(name)
        if not icon:
            raise SystemExit(f'unmapped icon: {name}')
        hidden = '' if 'aria-hidden' in m.group('attrs') else ' aria-hidden="true"'
        return (f'<svg class="ico"{hidden} focusable="false">'
                f'<use href="#i-{icon}"></use></svg>')
    html = SPAN.sub(repl, html)

    # Drop the Material Symbols family from the Google Fonts request.
    html = html.replace(
        '&family=Material+Symbols+Outlined:opsz,wght,FILL,GRAD@24,400,0,0', '')
    html = html.replace(
        '&amp;family=Material+Symbols+Outlined:opsz,wght,FILL,GRAD@24,400,0,0', '')

    # Inject (or refresh) the sprite as the first thing inside <body>.
    html = re.sub(r'<svg xmlns="http://www\.w3\.org/2000/svg" aria-hidden="true" '
                  r'focusable="false" style="position:absolute[^>]*>.*?</svg>\n',
                  '', html, flags=re.S)
    html = html.replace('<body>\n', '<body>\n' + sprite(), 1)
    return html


if __name__ == '__main__':
    files = sorted(glob.glob(os.path.join(BUILD, '*.html')) +
                   glob.glob(os.path.join(BUILD, '**', '*.html'), recursive=True))
    for f in sorted(set(files)):
        src = open(f, encoding='utf-8').read()
        out = convert(src)
        if out != src:
            open(f, 'w', encoding='utf-8').write(out)
            n = len(SPAN.findall(src))
            print(f'{os.path.relpath(f, BUILD):32s} {n} icon(s) inlined')
    leftover = 0
    for f in sorted(set(files)):
        leftover += open(f, encoding='utf-8').read().count('class="msym"')
    print('remaining msym spans:', leftover)
