# Portfolio — how it works

A Pinterest-style masonry of your work, with an icon rail down the left.
Your original HTML from before any of this is in `_original-backup/`.

---

## Adding work — just drop the file in

Your folders are watched. Save a file into any of these and run
`python build.py` — that's the whole process:

| folder | becomes | chip |
|---|---|---|
| `Posters/` | a card | Posters |
| `Reel Covers/` | a card | Reel covers |
| `Thumbanails/` | a card | Thumbnails |
| `Brand Logos/` | a card | Logos |
| `Trust Brand Logos/` | client mark on the about page | — |
| `My Photo/` | your portrait on the about page | — |
| `Carousels/<any folder>/` | ONE card; opening it scrolls every slide | Carousels |
| `Brand Identities/` | listed by hand in WORK (each has a case study) | Brand identity |

The build measures the ratio from the real pixels, reads a date from a leading
`M-D-YYYY` in the filename, and title-cases the rest. It prints what it found.

`Trust Brand Logos/` is deliberately not watched — those are client marks, not
pieces of work.

### Carousels

Make a folder inside `Carousels/` and put the slides in it, named so they sort
in order (`..._01.jpg`, `..._02.jpg`, …). The grid shows **one** card with a
slide-count chip; clicking it opens a continuous scroll through every slide,
the way Pinterest shows a multi-page pin.

The card's title comes from the folder name, with any `carousel - 1 - `
bookkeeping stripped, so `carousel - 1 - Ambesider Program` becomes
"Ambassador Program" (via TITLE_FIXES). The date comes from the first slide's
filename.

## Adding work by hand — one line

Everything in the grid comes from **one list in `content.py`**. Save the
artwork into this folder, then paste ONE line matching its shape:

```python
dict(src='New-Poster.jpg', ratio='4:5',  title='New Poster'),
dict(src='New-Cover.jpg',  ratio='9:16', title='New Cover'),
dict(src='New-Mark.png',   ratio='1:1',  title='New Mark'),
dict(src='New-Thumb.jpg',  ratio='16:9', title='New Thumb'),
```

Then run:

```
python build.py
```

It gets resized, compressed to WebP + JPEG, given a card, and slotted into
the masonry. Nothing else to touch.

### Optional extras on any entry

| field | does |
|---|---|
| `tags=['Posters','Naseeha']` | which filter chips it appears under |
| `url='https://...'` | adds a "View original" button in the viewer |
| `page='my-case-study.html'` | the card links to a page instead of opening the viewer |
| `slug='my-name'` | output filename (auto-derived from `src` otherwise) |

### Two other ways to add work

```python
# Instagram link only — the poster is pulled from Instagram on page load
dict(url='https://www.instagram.com/p/Db3beNNCT2b/', ratio='4:5',
     title='Instagram post'),

# A YouTube thumbnail — just the video id. Always 16:9.
dict(yt='paHVmW5uXe8', title='Welcoming Ramadan', tags=['Thumbnails']),
```

### It checks your ratio

`ratio` must match the image's real shape. If you declare `4:5` on a 16:9
file, `build.py` says so and names the entry rather than silently cropping
your artwork.

---

## The layout

**Masonry** is CSS multi-column, not grid. Columns pack different heights
with no gaps and no JavaScript — a grid would need per-item row-span maths
that breaks whenever the column width changes. Order runs down each column
then across, the same as the reference.

The positions are **stable, not random**. Heights vary because the ratios
vary, which is exactly what Pinterest does. Truly random placement would
reshuffle on every reload, so a client could never find a piece again.
Reorder by moving lines in `WORK`.

**Chips** filter by tag. A piece can carry several tags and shows under each.
`index.html#posters` opens with that chip already active, so a category can
be linked or bookmarked.

**The rail** is icon-only, as you asked. Every icon still has a real
`aria-label` and a hover tooltip — an icon with no accessible name is a dead
end for anyone using a screen reader. Below 720px it becomes a bottom bar; a
76px rail would eat a fifth of a phone screen.

---

## Files

```
content.py            ← the only file you edit
build.py              ← run this afterwards
optimize.py              image engine
icons.py                 inline SVG icon sprite
casepage.py              case-study page template

index.html            the grid          (generated)
about.html            portrait + intro  (generated)
contact.html                            (generated)
sa-productions.html   case study        (generated from CASE_STUDIES)
explore-4.html        case study        (generated from CASE_STUDIES)

assets/styles.css     the whole design system
assets/main.js        all behaviour
assets/img/           generated images + _sizes.json
_original-backup/     your very first HTML
```

Every page is generated, so the head and the rail can never drift apart
between them.

### Your logo

`SITE['logo_text']` in `content.py` is `'SA'`. When you send the real mark
I will swap it for an image.

---

## Safe to delete

- `4x/` — duplicates of `Insights.png` and `maljha.png`
- `virtue.jpg` — a 200x200 file; `virtue.png` is the one in use
- `Portfolio/` — the old separate archive page; the homepage is the archive now
- `gen_covers.py`, `templates/` — replaced by `build.py` and `casepage.py`
- any `assets/img/post-*`, `cover-*`, `wide-*` files — renamed to `work-*`

**The big original JPG/PNGs can be archived off the repo too** (~33 MB).
Nothing points at them: each has a WebP *and* a JPEG/PNG fallback in
`assets/img/`. `_sizes.json` remembers each original's pixel size, so a
rebuild after archiving reuses the optimized files instead of dropping
tiles. Keep them somewhere safe for re-exports.

---

## Still to confirm

1. Are **"KEYHAN"** and **"Adiel"** in your portrait yours? If not, they are
   another person's name on your about page.
2. Your real **years designing** — the old number came from copy that sat
   next to an invented job history, so I left it out of the new pages
   rather than repeat something unverified.
