#!/usr/bin/env python3
"""Finds work you haven't listed, and keeps the grid visually varied.

Two jobs, both called by build.py:

  discover()   — walks content.AUTO_FOLDERS and returns an entry for every
                 image not already named in WORK. Ratio is measured from the
                 real pixels; title and date come from the filename.

  interleave() — reorders the combined list so the masonry never runs a long
                 column of one shape. Deterministic: same input, same output.
                 Dropping in twenty 4:5 posters at once still looks varied.
"""
import hashlib
import json
import os
import re

from PIL import Image

import content

HERE = os.path.dirname(os.path.abspath(__file__))
IMG_EXT = ('.jpg', '.jpeg', '.png', '.webp')

# ratio name -> width/height, used to pick the closest match
RATIO_VALUES = {name: content.RATIOS[name][1] / content.RATIOS[name][2]
                for name in content.RATIOS}

DATE_RE = re.compile(r'^(\d{1,2})-(\d{1,2})-(\d{4})-(.*)$')


def _title_and_date(filename):
    """'7-20-2026-Haya--the-Lost-Filter.jpg' -> ('Haya — The Lost Filter',
    '2026-07-20')."""
    stem = os.path.splitext(filename)[0]
    date = None

    m = DATE_RE.match(stem)
    if m:
        month, day, year, rest = m.groups()
        date = f'{year}-{int(month):02d}-{int(day):02d}'
        stem = rest

    # A double dash reads as a break in the title, not a word separator. Split
    # on it FIRST so the word after the dash is capitalised too.
    SMALL = {'a', 'an', 'and', 'as', 'at', 'but', 'by', 'for', 'from', 'in',
             'of', 'on', 'or', 'the', 'to', 'via', 'with'}

    def words_of(chunk):
        out = []
        for i, w in enumerate(w for w in re.split(r'[-_\s]+', chunk) if w):
            w = content.TITLE_FIXES.get(w, content.TITLE_FIXES.get(w.lower(), w))
            if w.isupper() and len(w) > 1:
                w = w.capitalize()          # AGAINST -> Against, not shouting
            if i and w.lower() in SMALL:
                out.append(w.lower())       # "Traps of Shaytan", not "Traps Of"
            elif w[1:2].isupper():
                out.append(w)               # leave "McDonald" / "iPhone" alone
            else:
                out.append(w[:1].upper() + w[1:])
        return ' '.join(out)

    parts = [words_of(c) for c in stem.split('--') if c.strip('-_')]
    title = ' — '.join(p for p in parts if p)
    title = re.sub(r'\bV(\d)\b', r'V\1', title)
    return title.strip(), date


def _detect_ratio(path, tolerance=content.RATIO_TOLERANCE):
    """Nearest supported ratio, or None if the image matches none of them."""
    with Image.open(path) as im:
        w, h = im.size
    actual = w / h
    best = min(RATIO_VALUES, key=lambda r: abs(actual - RATIO_VALUES[r]))
    off = abs(actual - RATIO_VALUES[best]) / RATIO_VALUES[best]
    return (best, f'{w}x{h}') if off <= tolerance else (None, f'{w}x{h}')


# Every auto-discovered piece, remembered per source folder.
#
# Discovery IS the folder scan, so an absent folder used to mean those pieces
# silently disappeared from the grid. That is exactly what a fresh `git clone`
# looks like — the originals are gitignored — and what archiving them does.
# This file is committed, so the grid can be rebuilt from it with no artwork on
# disk at all. A folder that IS present always wins, so deleting a file still
# removes its card.
MANIFEST = os.path.join(HERE, 'assets', 'img', '_manifest.json')


def _digest(rel):
    """sha256 of a source file, or None if it isn't on disk."""
    if not rel:
        return None
    path = os.path.join(HERE, rel)
    if not os.path.isfile(path):
        return None
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for block in iter(lambda: f.read(1 << 20), b''):
            h.update(block)
    return h.hexdigest()


def _manifest_read():
    try:
        with open(MANIFEST, encoding='utf-8') as f:
            return json.load(f)
    except (OSError, ValueError):
        return {}


def _manifest_write(data):
    os.makedirs(os.path.dirname(MANIFEST), exist_ok=True)
    with open(MANIFEST, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=1, sort_keys=True)


def _dedupe(found, seen_bytes, dupes):
    """Drop anything whose cover image is byte-identical to a card already in
    the grid. Prefers whichever was seen first: WORK entries are seeded before
    any folder is walked, so a hand-written title always wins over an
    auto-derived one."""
    out = []
    for it in found:
        h = _digest(it.get('src'))
        if h and h in seen_bytes:
            dupes.append((it['src'], seen_bytes[h]))
            continue
        if h:
            seen_bytes[h] = it['src']
        out.append(it)
    return out


def discover():
    """Returns (entries, skipped, restored, dupes). Newest first.

    `restored` names folders whose pieces came from the manifest because the
    folder itself is not on disk — build.py prints it, so a rebuild without the
    originals is never silent."""
    listed = set()
    for it in content.WORK:
        if it.get('src'):
            listed.add(it['src'].replace('\\', '/'))

    cached = _manifest_read()
    fresh = {}
    entries, skipped, restored = [], [], []

    # Card-level duplicate guard. The same artwork is often saved twice — once
    # under a dated name, once not, or once as a poster and again inside its
    # brand project. Two identical CARDS in the grid is the thing to avoid, so
    # this compares the bytes of what each card would show. Slides are not
    # compared: they only appear once a card is opened, so a poster that is also
    # a slide inside its project is not a visible duplicate.
    dupes = []
    seen_bytes = {}
    for it in content.WORK:
        h = _digest(it.get('src'))
        if h:
            seen_bytes.setdefault(h, it['src'])

    for folder in getattr(content, 'AUTO_FOLDERS', []):
        path = folder['path']
        base = os.path.join(HERE, path)
        found = []

        if not os.path.isdir(base):
            was = cached.get(path)
            if was:
                entries += was
                fresh[path] = was          # keep it for the next run too
                restored.append(f'{path} ({len(was)})')
            continue
        if folder.get('carousel'):
            found = _dedupe(_carousels(folder, base, listed, skipped,
                                       seen_bytes),
                            seen_bytes, dupes)
            entries += found
            fresh[path] = found
            continue

        for name in sorted(os.listdir(base)):
            if not name.lower().endswith(IMG_EXT):
                continue
            rel = f"{folder['path']}/{name}"
            if rel in listed:
                continue
            extra = {}
            if folder.get('mark'):
                # A logo is whatever shape the mark is. Don't measure it against
                # poster ratios: put it whole inside a square card, padded, so a
                # 2:1 wordmark is neither cropped in half nor thrown away.
                ratio, extra['contain'] = '1:1', True
            else:
                ratio, size = _detect_ratio(os.path.join(base, name))
                if ratio is None:
                    skipped.append((rel, size))
                    continue
            title, date = _title_and_date(name)
            found.append(dict(src=rel, ratio=ratio, title=title, date=date,
                              tags=list(folder.get('tags', [])), auto=True,
                              **extra))

        found = _dedupe(found, seen_bytes, dupes)
        entries += found
        fresh[path] = found

    _manifest_write(fresh)

    # Newest first; undated pieces fall to the end of the auto block.
    entries.sort(key=lambda d: d.get('date') or '', reverse=True)
    return entries, skipped, restored, dupes


CAROUSEL_PREFIX = re.compile(r'^\s*carousel\s*-\s*\d+\s*-\s*', re.I)


def _slug(text):
    return re.sub(r'[^a-z0-9]+', '-', text.lower()).strip('-')


# Words that mark a file as a *variant* of a project's main artwork rather than
# the artwork itself. Used only to choose which image fronts the card — every
# file still appears inside it.
VARIANT = re.compile(
    r'(mobile|web|reel|thumbnail|story|slide|square|rectangle|page[-_ ]?\d|'
    r'visual|maljha|malja|cover[-_ ]?\d|\d{3,4}\s*x\s*\d{3,4})', re.I)


def _rank_covers(subdir, files, taken=()):
    """Candidates to front the project card, best first, as (filename, ratio).

    Alphabetical order put a white-on-transparent logo mark first, which is
    invisible on a light page — a card with nothing on it. So: prefer a real
    piece of artwork over the logo, prefer the shape the grid is built around,
    and prefer the main artwork over a '-Web-cover' style variant.

    Returns the whole ranked list, not just the winner, so the caller can move
    to the next one when its first choice is already used elsewhere."""
    SHAPE_RANK = {'4:5': 0, '3:4': 1, '1:1': 2, '9:16': 3, '16:9': 4}
    scored = []
    for i, f in enumerate(files):
        # A file already named in WORK has its own card. Fronting the project
        # with it would make the whole project a duplicate and drop it.
        if f in taken:
            continue
        ratio, _size = _detect_ratio(os.path.join(subdir, f))
        if ratio is None:
            continue
        stem = os.path.splitext(f)[0]
        scored.append((
            f.lower().endswith('.png'),        # logo marks last
            bool(VARIANT.search(stem)),        # main artwork before variants
            SHAPE_RANK.get(ratio, 9),
            i,                                 # stable tiebreak
        ))
        scored[-1] = scored[-1] + (f, ratio)
    scored.sort()
    return [(s[4], s[5]) for s in scored]


def _carousels(folder, base, listed, skipped, seen_bytes):
    """Each subfolder is one piece; the images inside are its slides."""
    out = []
    for sub in sorted(os.listdir(base)):
        subdir = os.path.join(base, sub)
        if not os.path.isdir(subdir):
            continue
        files = sorted(f for f in os.listdir(subdir)
                       if f.lower().endswith(IMG_EXT))
        if not files:
            continue

        taken = {f for f in files
                 if f"{folder['path']}/{sub}/{f}" in listed}

        # Walk the ranked covers and take the first whose bytes aren't already
        # fronting another card. A brand project is a set of 7 pieces; losing
        # all of it because its best cover also exists in Posters/ would be a
        # bad trade, so it just uses its second choice instead.
        cover = ratio = None
        contain = False
        for cand, cand_ratio in _rank_covers(subdir, files, taken):
            if _digest(f"{folder['path']}/{sub}/{cand}") in seen_bytes:
                continue
            cover, ratio = cand, cand_ratio
            break

        if cover is None:
            # Either nothing matches a card shape (a certificate, a banner, an
            # odd export) or every candidate is a duplicate. Fall back to the
            # first file not already used, shown WHOLE inside a 4:5 card rather
            # than dropping the project off the page.
            for cand in files:
                if cand not in taken and \
                        _digest(f"{folder['path']}/{sub}/{cand}") not in seen_bytes:
                    cover, ratio, contain = cand, '4:5', True
                    break
        if cover is None:
            continue        # genuinely nothing here that isn't already shown

        rel_cover = f"{folder['path']}/{sub}/{cover}"

        # Title from the folder name, with the "carousel - 1 - " bookkeeping
        # stripped; the date comes from the cover's filename, or any slide's.
        title, _d = _title_and_date(CAROUSEL_PREFIX.sub('', sub) + '.x')
        _t, date = _title_and_date(cover)
        if not date:
            for f in files:
                _t, date = _title_and_date(f)
                if date:
                    break

        # Cover first, then the rest in filename order — opening the card should
        # start on the image the card was showing, not jump somewhere else.
        ordered = [cover] + [f for f in files if f != cover]
        slides = [dict(src=f"{folder['path']}/{sub}/{f}",
                       slug=_slug(os.path.splitext(f)[0])) for f in ordered]

        item = dict(src=rel_cover, ratio=ratio, title=title, date=date,
                    tags=list(folder.get('tags', [])), auto=True)
        if contain:
            item['contain'] = True
        # A one-file "project" is just a card. Giving it a slide list would put a
        # "1" slide-count badge on it and open a scroll of a single image.
        if len(slides) > 1:
            item['slides'] = slides
        out.append(item)
    return out


def interleave(items, max_run=2):
    """Break up runs of the same shape by pulling the next different one
    forward. Order is otherwise preserved, and the result is deterministic —
    no shuffling, so the grid looks the same on every visit."""
    remaining = list(items)
    out = []
    run_ratio, run_len = None, 0

    while remaining:
        pick = 0
        if run_len >= max_run:
            for i, it in enumerate(remaining):
                if content.ratio_of(it) != run_ratio:
                    pick = i
                    break
        it = remaining.pop(pick)
        r = content.ratio_of(it)
        run_len = run_len + 1 if r == run_ratio else 1
        run_ratio = r
        out.append(it)
    return out
