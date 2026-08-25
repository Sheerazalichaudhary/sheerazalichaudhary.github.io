#!/usr/bin/env python3
"""Image engine. Called by build.py — you don't normally run it yourself.

Reads the lists in content.py and writes optimized copies into assets/img/.
Originals are never modified.

Per piece:
    work-<slug>.webp        main WebP
    work-<slug>@sm.webp     smaller WebP for phones
    logo-<slug>.png         PNG fallback for logos (keeps transparency)
    <a few>.jpg             JPEG twins, ONLY for the files named in SOCIAL_JPEG

Widths by declared ratio:
    4:5     900w / 500w
    3:4     900w / 500w
    9:16    720w / 400w
    1:1     800w / 440w
    16:9   1600w / 800w

WebP is served on its own — no JPEG twin. Every browser has supported WebP
since 2020, and the twins were 55% of the published weight for a fallback
nothing would ever take. The exception is SOCIAL_JPEG below: link-preview
crawlers are the one place WebP still gets dropped.

The originals never need to ship. `_sizes.json` remembers each one's pixel
size, so a rebuild after archiving them reuses the optimized files instead of
dropping tiles.

It also CHECKS the declared ratio against the file's real shape and warns on a
mismatch, so nothing is ever silently cropped.
"""
import json
import os
from PIL import Image, ImageChops

import content

Image.MAX_IMAGE_PIXELS = None          # one client logo is 10488px square

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'assets', 'img')

# Native pixel sizes are cached so captions and intrinsic dimensions survive
# after the big originals are archived out of the folder.
SIZES = os.path.join(OUT, '_sizes.json')

# declared ratio -> [(max_width, quality, filename_suffix)]
BY_RATIO = {
    '4:5':  [(900, 76, ''),  (500, 70, '@sm')],
    '3:4':  [(900, 76, ''),  (500, 70, '@sm')],
    '9:16': [(720, 76, ''),  (400, 70, '@sm')],
    '1:1':  [(800, 78, ''),  (440, 72, '@sm')],
    '16:9': [(1600, 78, ''), (800, 72, '@sm')],
}
BY_GROUP = {
    'logo':     [(480, 88, '')],
    'portrait': [(900, 82, ''), (500, 74, '@sm')],
    # His own mark. 176px for a 44px slot at 4x, and it also feeds the favicon,
    # so quality is high and the file is still ~5 KB.
    'brand':    [(176, 95, '')],
}

# Client marks here are white artwork on transparency — drawn for a dark theme,
# so invisible on a light one. Repaint: use the alpha, weighted by its own
# luminance so antialiased edges survive, as a mask for a dark ink colour.
LOGO_INK = (95, 99, 104)

# The only work/portrait files that keep a JPEG twin — defined in content.py so
# the tag and the file are decided from one place.
SOCIAL_JPEG = content.social_jpegs()


def recolour_logo(im):
    im = im.convert('RGBA')
    r, g, b, a = im.split()
    lum = Image.merge('RGB', (r, g, b)).convert('L')
    return Image.merge('RGBA', (*Image.new('RGB', im.size, LOGO_INK).split(),
                                ImageChops.multiply(a, lum)))


def _cached():
    try:
        with open(SIZES, encoding='utf-8') as f:
            return {k: tuple(v) for k, v in json.load(f).items()}
    except (OSError, ValueError):
        return {}


def _derived_exists(group, slug):
    """True when this piece is already optimized, so an archived original is
    fine. Checks exactly the files this piece is supposed to have — asking for
    a .jpg that is no longer emitted would report every tile as missing and
    empty the gallery."""
    key = f'{group}-{slug}'
    want = [f'{key}.webp']
    if group in ('logo', 'brand'):
        want.append(f'{key}.png')
    if key in SOCIAL_JPEG:
        want.append(f'{key}.jpg')
    return all(os.path.exists(os.path.join(OUT, f)) for f in want)


def _overscan(im, size, bleed=0.035):
    """Resize to `size` with the outermost band cropped away.

    The mark's own edge is antialiased, so scaling it down leaves a ring of
    part-transparent pixels. Composited on white that ring turns pale, and reads
    as a thin border drawn around the icon. Scaling slightly large and trimming
    puts the soft ring outside the frame, so the edge stays solid colour. The
    artwork is a flat field out there, so nothing is lost."""
    big = round(size * (1 + 2 * bleed))
    im = im.resize((big, big), Image.LANCZOS)
    off = (big - size) // 2
    return im.crop((off, off, off + size, off + size))


# Logo cards. The mark is fitted INSIDE the card with breathing room rather
# than filling it, because a logo cropped to a poster shape is a broken logo.
CARD_BG = (255, 255, 255)
CARD_PAD = 0.14                 # share of the card left empty around the mark


def _contain(im, width, declared):
    """Fit the whole image inside a `declared`-shaped canvas, centred, padded.

    The card is the fixed shape; the artwork keeps its own. A 2:1 wordmark and a
    1:1 monogram both come out as clean square tiles with the mark intact."""
    rw, rh = {'4:5': (4, 5), '3:4': (3, 4), '9:16': (9, 16),
              '1:1': (1, 1), '16:9': (16, 9)}[declared]
    cw = width
    ch = round(width * rh / rw)
    box_w, box_h = cw * (1 - 2 * CARD_PAD), ch * (1 - 2 * CARD_PAD)

    # Never upscale: a small mark blown up to fill the box is just blurry.
    scale = min(box_w / im.width, box_h / im.height, 1.0)
    new = (max(1, round(im.width * scale)), max(1, round(im.height * scale)))
    mark = im.resize(new, Image.LANCZOS)

    canvas = Image.new('RGB', (cw, ch), CARD_BG)
    off = ((cw - new[0]) // 2, (ch - new[1]) // 2)
    # Composite through alpha when the mark has any, so transparency reads as
    # the card colour instead of a black rectangle.
    if mark.mode in ('RGBA', 'LA', 'P'):
        mark = mark.convert('RGBA')
        canvas.paste(mark, off, mark)
    else:
        canvas.paste(mark.convert('RGB'), off)
    return canvas


def favicon(verbose=True):
    """Write the tab icon from SITE['logo_img'].

    Flattened onto WHITE rather than kept transparent: the mark's letterforms
    are cut-outs, so on a dark browser tab they would fill with dark and vanish
    into the dark purple. On white they always read as white letters."""
    src = content.SITE.get('logo_img')
    if not src or not os.path.exists(os.path.join(HERE, src)):
        return None
    im = Image.open(os.path.join(HERE, src)).convert('RGBA')
    # Squared by a hair of stretch, NOT by padding. Padding a 895x900 mark out to
    # 900x900 with transparency and then flattening it on white left a pale
    # washed-out edge — a border round the icon that isn't in the artwork. The
    # stretch here is 0.6% on one axis, which is not visible.
    out = Image.new('RGB', (180, 180), (255, 255, 255))
    small = _overscan(im, 180)
    out.paste(small, (0, 0), small)
    dest = os.path.join(HERE, 'assets', 'favicon.png')
    out.save(dest, 'PNG', optimize=True)
    if verbose:
        print(f'  favicon.png                            180x180 '
              f'{os.path.getsize(dest) / 1024:7.1f} KB  (from your mark)')
    return 'assets/favicon.png'


def _ratio_matches(w, h, declared):
    """Enough to catch a 16:9 declared as 4:5, loose enough to forgive a file
    that is 2401px wide instead of 2400. Shares content.RATIO_TOLERANCE with
    discover.py so the two can never disagree about what shape something is."""
    rw, rh, = content.RATIOS[declared][1], content.RATIOS[declared][2]
    want = rw / rh
    return abs((w / h) - want) / want < content.RATIO_TOLERANCE


def run(work=None, verbose=True):
    """Returns (made, missing, native, mismatched).

    `work` is the resolved item list (WORK plus auto-discovered pieces)."""
    os.makedirs(OUT, exist_ok=True)
    before = after = 0
    made, missing, mismatched = [], [], []
    cache = _cached()
    native = {}

    for item in content.all_local(work):
        group = item['group']
        slug = item['slug']
        src = item['src']
        key = f'{group}-{slug}'
        path = os.path.join(HERE, src)

        if not os.path.exists(path):
            if _derived_exists(group, slug) and key in cache:
                native[key] = cache[key]          # optimized already, original archived
            else:
                missing.append((group, slug, src))
            continue

        src_bytes = os.path.getsize(path)
        with Image.open(path) as probe:
            native[key] = probe.size

        declared = item.get('ratio')
        # Only CARDS are cropped to their declared shape (.pin__media uses
        # object-fit: cover), so only cards are worth validating. A slide is
        # painted with object-fit: contain in the scrolling viewer and a
        # `contain` mark is letterboxed here — neither is ever cropped, so
        # warning about their shape is noise that hides the real mismatches.
        checkable = (group == 'work' and declared in BY_RATIO
                     and not item.get('slide') and not item.get('contain'))
        if checkable:
            w, h = native[key]
            if not _ratio_matches(w, h, declared):
                mismatched.append((slug, f'{w}x{h}', declared))

        recipe = BY_GROUP.get(group) or BY_RATIO.get(declared) or BY_RATIO['4:5']
        if item.get('slide'):
            # One generous width for every slide, whatever its shape. Sizing a
            # 3840x1440 web cover by the 4:5 cover's 900px recipe made it tiny,
            # and a phone copy is never used — the viewer shows slides full size.
            recipe = [(1400, 78, '')]

        for width, quality, suffix in recipe:
            im = Image.open(path)
            # Keep the alpha channel for anything that will be composited onto a
            # card. Converting straight to RGB here flattens transparency to
            # BLACK, which turns a transparent logo into a black rectangle.
            keep_alpha = group in ('logo', 'brand') or item.get('contain')
            im = im.convert('RGBA' if keep_alpha else 'RGB')
            if group == 'logo' and item.get('recolour'):
                im = recolour_logo(im)
            if group == 'brand':
                # Same reason as the favicon: trim the antialiased edge so the
                # mark meets the frame in solid colour, with no pale rim.
                im = _overscan(im, width)
            elif item.get('contain'):
                im = _contain(im, width, declared)
            elif im.width > width:
                im = im.resize((width, round(im.height * width / im.width)),
                               Image.LANCZOS)

            dest = os.path.join(OUT, f'{group}-{slug}{suffix}.webp')
            im.save(dest, 'WEBP', quality=quality, method=6)

            if group in ('logo', 'brand'):
                im.save(dest[:-5] + '.png', 'PNG', optimize=True)
            elif suffix == '' and key in SOCIAL_JPEG:
                im.save(dest[:-5] + '.jpg', 'JPEG', quality=80,
                        optimize=True, progressive=True)

            if suffix == '':
                before += src_bytes
                after += os.path.getsize(dest)
                made.append((os.path.basename(dest), im.width, im.height,
                             src_bytes, os.path.getsize(dest)))

    with open(SIZES, 'w', encoding='utf-8') as f:
        json.dump({**cache, **{k: list(v) for k, v in native.items()}},
                  f, indent=1, sort_keys=True)

    if verbose:
        for f, w, h, sb, sa in sorted(made):
            print(f'  {f:38s} {w:5d}x{h:<5d} {sb/1024:8.0f} KB -> {sa/1024:7.1f} KB')
        if before:
            print(f'\n  images: {before/1048576:.1f} MB -> {after/1048576:.2f} MB '
                  f'({100 - after/before*100:.1f}% smaller)')
        reused = len(native) - len({m[0] for m in made})
        if reused > 0:
            print(f'  reused {reused} already-optimized image(s) (original archived)')

    return made, missing, native, mismatched


if __name__ == '__main__':
    made, missing, _n, bad = run()
    for group, slug, src in missing:
        print(f'  missing: {src} (needed by {group} "{slug}")')
    for slug, actual, declared in bad:
        print(f'  ratio mismatch: "{slug}" is {actual} but declared {declared}')
