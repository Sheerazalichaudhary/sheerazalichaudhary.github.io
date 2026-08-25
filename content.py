#!/usr/bin/env python3
"""
════════════════════════════════════════════════════════════════════
  THE ONLY FILE YOU EDIT
════════════════════════════════════════════════════════════════════

The whole homepage grid is generated from the WORK list below.

── TO ADD A PIECE ──────────────────────────────────────────────────

  1. Save the artwork into this folder.
  2. Copy ONE line into WORK, matching the shape of the image:

        dict(src='New-Poster.jpg',  ratio='4:5',  title='New Poster'),
        dict(src='New-Flyer.jpg',   ratio='3:4',  title='New Flyer'),
        dict(src='New-Cover.jpg',   ratio='9:16', title='New Cover'),
        dict(src='New-Mark.png',    ratio='1:1',  title='New Mark'),
        dict(src='New-Thumb.jpg',   ratio='16:9', title='New Thumb'),

  3. Run:  python build.py

That's it. It gets resized, compressed into WebP + JPEG, given a card in
the masonry, and slotted in. Nothing else to touch.

── OPTIONAL EXTRAS ON ANY ENTRY ────────────────────────────────────

    tags=['Posters', 'Naseeha']   which filter chips it appears under
    date='2026-08-17'             shown under the title as "Aug 2026"
    url='https://...'             adds a "View on Instagram" button
    slug='my-name'                output filename (auto-derived otherwise)

── TWO OTHER WAYS TO ADD WORK ──────────────────────────────────────

    # Instagram link only — the poster is pulled from Instagram on load.
    dict(url='https://www.instagram.com/p/Db3beNNCT2b/', ratio='4:5',
         title='Instagram post'),

    # A YouTube thumbnail — just the video id. Always 16:9.
    dict(yt='paHVmW5uXe8', title='Welcoming Ramadan', tags=['Thumbnails']),

── NOTES ───────────────────────────────────────────────────────────

  • `ratio` must match the image's real shape. build.py checks it and warns
    if they disagree, so nothing is ever silently cropped.
  • Order in this list = order on the page. The masonry staggers the
    heights for you; mixing ratios as you go looks best.
  • A missing file is reported and skipped, never shipped broken.
"""

# ════════════════════════════════════════════════════════════════════
#  WORK — everything in the homepage grid
# ════════════════════════════════════════════════════════════════════
WORK = [
    # ── Newest first, with the other formats woven through so the masonry
    #    stays varied instead of running long columns of one shape.
    dict(src='Posters/8-17-2026-Before-the-ride-ends.jpg', ratio='4:5',
         title='Before the Ride Ends', date='2026-08-17', tags=['Posters']),
    dict(src='Reel Covers/reel-1.jpg', ratio='9:16', title='Naseeha B4I',
         tags=['Reel covers', 'Naseeha']),
    dict(src='Posters/8-17-2026-Understanding-life-through-death.jpg', ratio='4:5',
         title='Understanding Life Through Death', date='2026-08-17', tags=['Posters']),
    dict(src='Thumbanails/Traps-of-Shaytan.jpg', ratio='16:9', title='Traps of Shaytan',
         tags=['Thumbnails', 'Naseeha']),

    dict(src='Posters/8-10-2026-Husn-al-Zann-The-Art-of-Thinking-Well.jpg', ratio='4:5',
         title='Husn al-Zann — The Art of Thinking Well', date='2026-08-10',
         tags=['Posters']),
    dict(src='Brand Logos/s.png', ratio='1:1', title='S monogram', tags=['Logos']),
    dict(src='Posters/8-10-2026-Beyond-Paycheck.jpg', ratio='4:5',
         title='Beyond Paycheck', date='2026-08-10', tags=['Posters']),
    dict(src='Reel Covers/Duroose-Zindag-reel.jpg', ratio='9:16',
         title='Duroose Zindagi — Reel', tags=['Reel covers', 'Naseeha']),

    # Filename reads "Psuchology" — the displayed title is spelled correctly.
    dict(src='Posters/8-7-2026-Quranic-Psuchology-of-Trials-and-Blessings.jpg',
         ratio='4:5', title='Quranic Psychology of Trials and Blessings',
         date='2026-08-07', tags=['Posters']),

    dict(src='Posters/7-27-2026-My-Social-Context.jpg', ratio='4:5',
         title='My Social Context', date='2026-07-27', tags=['Posters']),
    dict(src='Thumbanails/Scrolling-Seeing-and-the-Soul.jpg', ratio='16:9',
         title='Scrolling, Seeing and the Soul', tags=['Thumbnails', 'Naseeha']),
    # Filename reads "Strenth" — the displayed title is spelled correctly.
    dict(src='Posters/7-20-2026-Strenth-in-Restraint.jpg', ratio='4:5',
         title='Strength in Restraint', date='2026-07-20', tags=['Posters']),
    dict(src='Brand Logos/zaiton.png', ratio='1:1', title='Zaiton', tags=['Logos']),
    # Named from the artwork itself — the filenames ("Asset 17") are Illustrator
    # export defaults, and a card labelled "Asset 17" tells a client nothing.
    # contain=True: these are wide wordmarks (2.0 and 1.7), so they sit whole
    # inside the square card instead of being cropped through the middle.
    dict(src='Brand Logos/Asset 17.png', ratio='1:1', contain=True,
         title='Children of Guidance', tags=['Logos']),
    dict(src='Brand Logos/Nisa Al-Huda - Pink.png', ratio='1:1', contain=True,
         title='Nisa al-Huda — Women of Guidance', tags=['Logos']),

    dict(src='Posters/7-13-2026-The-Ultimate-Purpose.jpg', ratio='4:5',
         title='The Ultimate Purpose', date='2026-07-13', tags=['Posters']),
    dict(src='Reel Covers/Surah-An-Nas-Reel-Cover.jpg', ratio='9:16', title='Surah An-Nas',
         title_note='YouTube Shorts', tags=['Reel covers']),
    dict(src='Posters/7-13-2026-Mataa-Nasrullah.jpg', ratio='4:5',
         title='Mataa Nasrullah', date='2026-07-13', tags=['Posters']),
    dict(src='Brand Identities/sa-productoons.jpg', ratio='16:9', title='SA Productions',
         tags=['Brand identity'], page='sa-productions.html'),

    dict(src='Posters/7-6-2026-Ulul-Albab.jpg', ratio='4:5',
         title='Ulul Albab', date='2026-07-06', tags=['Posters']),
    dict(src='Posters/7-6-2026-Suhbat.jpg', ratio='4:5',
         title='Suhbat', date='2026-07-06', tags=['Posters']),
    dict(src='Brand Identities/Explore/Explore-wintercamp.jpg', ratio='16:9',
         title='Explore 4.0', slug='explore-wintercamp',
         tags=['Brand identity'], page='explore-4.html'),
    dict(src='Posters/6-29-2026-The-Forerunners.jpg', ratio='4:5',
         title='The Forerunners', date='2026-06-29', tags=['Posters']),

    dict(src='Posters/4-29-2026-Spiritual-Talk.jpg', ratio='4:5',
         title='Spiritual Talk', date='2026-04-29', tags=['Posters']),
    # These two are 3:4, not 4:5 — checked, not assumed from the folder name.
    dict(src='Posters/4-20-2026-Spiritual-Talk-V2.jpg', ratio='3:4',
         title='Spiritual Talk — V2', date='2026-04-20', tags=['Posters']),
    dict(src='Posters/4-6-2026-The-Mind-of-A-Believer.jpg', ratio='3:4',
         title='The Mind of a Believer', date='2026-04-06', tags=['Posters']),
    # Filenames read "Sipritual Tslk" — displayed titles are spelled correctly.
    dict(src='Posters/1-19-2026-Sipritual-Tslk--Yasin-Asad-2.jpg', ratio='4:5',
         title='Spiritual Talk — Yasin Asad (II)', date='2026-01-19',
         tags=['Posters']),
    dict(src='Posters/Sipritual-Tslk--Yasin-Asad.jpg', ratio='4:5',
         title='Spiritual Talk — Yasin Asad', tags=['Posters']),

    # ── earlier posters ──
    dict(src='Posters/AGAINST-THE-WORLD.jpg', ratio='4:5', title='Against the World',
         tags=['Posters', 'Naseeha']),
    dict(src='Posters/2-24-2026-Beyond-the-race-of-life-v3.jpg', ratio='4:5',
         title='Beyond the Race of Life', date='2026-02-24',
         slug='beyond-the-race-of-life', tags=['Posters', 'Naseeha']),
    dict(src='Posters/Discourse.jpg', ratio='4:5', title='Discourse',
         tags=['Posters', 'Naseeha']),
    dict(src='Posters/Duroose-Zindagi.jpg', ratio='4:5', title='Duroose Zindagi',
         tags=['Posters', 'Naseeha']),
    dict(src='Posters/From-Dust-to-Destiny.jpg', ratio='4:5',
         title='From Dust to Destiny', tags=['Posters', 'Naseeha']),
    dict(src='Posters/The-Night-that-Changed-History.jpg', ratio='4:5',
         title='The Night That Changed History', tags=['Posters', 'Naseeha']),

    # ── Instagram link only: poster pulled from Instagram at page load ──
    dict(url='https://www.instagram.com/p/Db3beNNCT2b/?utm_source=ig_web_copy_link&igsh=MzRlODBiNWFlZA==',
         ratio='4:5', title='Instagram post', tags=['Posters']),

    # ── YouTube thumbnails: video id only, always 16:9 ──
    dict(yt='paHVmW5uXe8', title='Welcoming Ramadan',           tags=['Thumbnails']),
    dict(yt='myxgN9EisdQ', title='Ikhlas',                      tags=['Thumbnails']),
    dict(yt='zLRAM0aCFLU', title='Shaping the Next Generation',  tags=['Thumbnails']),
    dict(yt='IA-AXsMOvFo', title='Navigating Life',             tags=['Thumbnails']),
    dict(yt='d1Al6McEJtc', title='Rethinking Life',             tags=['Thumbnails']),
    dict(yt='6o4xXe7IFUo', title='Ikhlas — Part 2',             tags=['Thumbnails']),
    dict(yt='mkUhvSOU3Po', title='Addressing Porn Addiction',   tags=['Thumbnails']),
]

# ════════════════════════════════════════════════════════════════════
#  AUTO-DISCOVERY — drop files in a folder, that's it
# ════════════════════════════════════════════════════════════════════
# Any image in these folders that is NOT already listed in WORK above gets
# added automatically:
#
#   • ratio  — measured from the actual pixels, never assumed
#   • date   — read from a leading  M-D-YYYY  in the filename
#   • title  — the rest of the filename, tidied and title-cased
#
# So to add work: save the file into the folder and run `python build.py`.
# Nothing to edit at all.
#
# Anything you DO list in WORK wins, so add an entry there whenever you want
# a specific title, extra tags or an Instagram link on a piece.
AUTO_FOLDERS = [
    dict(path='Posters',      tags=['Posters']),
    # carousel=True: each SUBFOLDER is one piece of work, and the images inside
    # it are its slides in filename order. The grid shows one card; opening it
    # scrolls through every slide.
    dict(path='Carousels',    tags=['Carousels'], carousel=True),
    dict(path='Reel Covers',  tags=['Reel covers']),
    dict(path='Thumbanails',  tags=['Thumbnails']),
    # Same subfolder-is-one-piece rule as Carousels: each brand project folder
    # becomes ONE card, and opening it scrolls the whole system — poster, story,
    # web and mobile covers, the logo mark. A brand identity reads as a set, and
    # 59 separate cards of near-identical crops would bury the posters.
    dict(path='Brand Identities', tags=['Brand identity'], carousel=True),
    # mark=True: a logo is a wide or square mark, not a poster. It is placed
    # whole inside a square card instead of being cropped to fit one, so it is
    # never sliced — and a mark whose shape matches no card ratio is no longer
    # dropped. Two of these were being skipped for exactly that reason.
    dict(path='Brand Logos',  tags=['Logos'], mark=True),
    # 'Trust Brand Logos' is deliberately NOT here — those are client marks for
    # the about page, not pieces of work for the grid.
]

# Applied word-by-word to auto-derived titles, so a filename typo doesn't
# reach the page. Add pairs as you find them.
TITLE_FIXES = {
    'Sipritual': 'Spiritual',
    'Tslk': 'Talk',
    'Psuchology': 'Psychology',
    'Strenth': 'Strength',
    'Tounge': 'Tongue',
    'cheepest': 'cheapest',
    'Recieve': 'Receive',
    'Seperate': 'Separate',
    'Ambesider': 'Ambassador',
    'Hilights': 'Highlights',
    'Hamble': 'Hanbal',
    'Umer': 'Umar',
    'Saviours': 'Saviours',
}

# ════════════════════════════════════════════════════════════════════
#  ABOUT PAGE
# ════════════════════════════════════════════════════════════════════

# Your photo, shown full-frame at its own ratio.
PORTRAIT = [
    dict(slug='sheraz', src='My Photo/Sheraz Ali.jpg', ratio='4:5', title='Sheraz Ali'),
]

# Client marks for the "Brands I've designed for" row on the about page.
# recolour=True for white-on-transparent artwork, which would otherwise be
# invisible on a light background.
CLIENT_LOGOS = [
    dict(slug='naseeha',            src='Trust Brand Logos/naseeha.png',
         name='Naseeha',            recolour=True),
    dict(slug='naseeha-institute',  src='Trust Brand Logos/naseehainstitute.png',
         name='Naseeha Institute',  recolour=True),
    dict(slug='naseeha-foundation', src='Trust Brand Logos/naseehafoundation.png',
         name='Naseeha Foundation', recolour=True),
    dict(slug='maljha',             src='Trust Brand Logos/maljha.png',
         name='Maljha',             recolour=True),
    dict(slug='insights',           src='Trust Brand Logos/Insights.png',
         name='Insights',           recolour=True),
    dict(slug='virtue',             src='Trust Brand Logos/virtue.png',
         name='Virtue',             recolour=True),
    dict(slug='system',             src='Trust Brand Logos/system.png',
         name='System',             recolour=True),
]

# ════════════════════════════════════════════════════════════════════
#  CASE STUDIES — one dict per project page
# ════════════════════════════════════════════════════════════════════
# `hero` is the slug of the WORK entry whose image heads the page.
# Add a dict here (and a matching WORK entry with page='your-file.html')
# and the page is generated for you.
CASE_STUDIES = [
    dict(
        file='sa-productions.html',
        eyebrow='Brand identity · 2025',
        title='SA Productions',
        lede='A complete brand identity system for a media and content production '
             'house — from the logotype through to motion guidelines, built so every '
             'touchpoint reads as the same company.',
        pills=['Delivered 2025', 'Brand identity', 'Motion · Print · Digital'],
        hero='sa-productoons',
        hero_cap='SA Productions · primary hero visual · 2025',
        brief_head='One system, broadcast to signage.',
        brief=[
            'SA Productions needed a visual identity that could carry weight across '
            'both <strong>digital media and physical print</strong> — from social '
            'reels to broadcast overlays to event signage.',
            'The challenge was building something that felt <strong>premium yet '
            'approachable</strong>: rooted in the world of production, but sharp '
            'enough to stand next to global media brands.',
            'The result is built around a <strong>bold logotype, a disciplined '
            'typographic hierarchy</strong> and a colour language that commands '
            'attention without shouting.',
        ],
        stats=[('1', 'Identity delivered'), ('5', 'Deliverables'),
               ('2025', 'Year'), ('∞', 'Scalable system')],
        deliverables=[
            ('layers', '01 · Logo system',
             'Primary mark, monogram and responsive lockup variations for every placement size.'),
            ('palette', '02 · Colour palette',
             'Primary, secondary and neutral brand colours, with usage rules for light and dark placements.'),
            ('type', '03 · Typography scale',
             'Display, body and mono hierarchy defined once and applied across all touchpoints.'),
            ('film', '04 · Motion guidelines',
             'Logo animation principles for intro and outro sequences, timing included.'),
            ('phone', '05 · Social templates',
             'Reel covers, story frames and a thumbnail system the team can run without a designer.'),
            ('book', 'Guidelines document',
             'Everything above collected into one file, so the system survives handover.'),
        ],
        next='explore-4.html',
    ),
    dict(
        file='explore-4.html',
        eyebrow='Campaign identity · 2025',
        title='Explore 4.0',
        lede='Campaign design for a youth winter outdoor camp — event identity, print '
             'collateral, social creatives and motion, all cohesive under one umbrella.',
        pills=['Delivered 2025', 'Event campaign', 'Print · Digital · Motion'],
        hero='explore-wintercamp',
        hero_cap='Explore 4.0 · winter camp campaign · 2025',
        brief_head='Big enough to match the event.',
        brief=[
            'Explore 4.0 is a winter outdoor camp for youth, and it needed an identity '
            'that could match the <strong>scale and ambition of the event itself</strong>.',
            'The campaign ran from <strong>event posters and registration flyers</strong> '
            'through to social creatives, reel covers and motion intro sequences — every '
            'piece traceable to the same source.',
            'The design language leans on <strong>high contrast, raw typography and '
            'cold-toned accents</strong> to carry the winter setting and the adventurous '
            'spirit of the camp.',
        ],
        stats=[('4.0', 'Edition'), ('5', 'Deliverables'),
               ('2025', 'Year'), ('Camp', 'Campaign type')],
        deliverables=[
            ('layers', '01 · Event identity',
             'Logo mark, wordmark and a badge system built specifically for Explore 4.0.'),
            ('image', '02 · Poster series',
             'A2 event posters plus announcement and speaker posters, printed and digital.'),
            ('phone', '03 · Social campaign',
             'Instagram posts, stories, countdown frames and reel covers on one grid.'),
            ('doc', '04 · Registration kit',
             'Flyers, brochures and informational print collateral for sign-up.'),
            ('film', '05 · Motion intro',
             "Animated intro and outro sequences for the event's reels and recaps."),
            ('grid', 'One grid throughout',
             'A single layout system so a banner, a poster and a feed post stay related.'),
        ],
        next='sa-productions.html',
    ),
]

# ════════════════════════════════════════════════════════════════════
#  SITE DETAILS
# ════════════════════════════════════════════════════════════════════
SITE = dict(
    name='Sheraz Ali',
    # Your mark. The letterforms in it are transparent cut-outs, not white ink,
    # so whatever sits behind them shows through — which is why the rail slot no
    # longer paints a blue square behind it. Delete this line and the rail falls
    # back to logo_text.
    logo_img='My Logo/Asset 3@4x.png',
    logo_text='SA',            # fallback, and the alt text for the mark
    role='Graphic designer',
    blurb='Brand identity and social design for Islamic education '
          'and non-profit media.',
    email='alisherazchaudhary@gmail.com',
    instagram='https://www.instagram.com/imsheraaaz/',
    facebook='https://www.facebook.com/SherazaliChaudhary/',
    base='https://sheerazalichaudhary.github.io/',
)

# Chip order. Any tag used above but not listed here is appended
# automatically, so you can invent a tag without editing this.
CHIP_ORDER = ['Posters', 'Carousels', 'Reel covers', 'Thumbnails', 'Logos',
              'Brand identity', 'Naseeha']

# The image each page shows when its link is pasted into WhatsApp, LinkedIn,
# Slack, X. Those crawlers still drop WebP, so these — and ONLY these — also get
# a JPEG twin. Both build.py (writes the tag) and optimize.py (emits the file)
# read this, so a tag can never point at a file that was never made.
SOCIAL = {
    'index':   'work-against-the-world',
    'about':   'portrait-sheraz',
    'contact': 'portrait-sheraz',
}


# ════════════════════════════════════════════════════════════════════
#  helpers used by build.py / optimize.py — no need to edit below here
# ════════════════════════════════════════════════════════════════════
import os
import re

# ratio -> (css class, width, height) used for the card box and <img> dims
# How far an image's real shape may sit from a card shape before it counts as a
# different shape. ONE number, used by discover.py (deciding which card an image
# gets) and optimize.py (warning when a declared ratio is wrong). They used to
# hold 6% and 4% separately, so an image 5% off was filed as 3:4 by one and then
# reported as a crop risk by the other.
RATIO_TOLERANCE = 0.04

RATIOS = {
    '4:5':  ('4x5',  900, 1125),
    '3:4':  ('3x4',  900, 1200),
    '9:16': ('9x16', 720, 1280),
    '1:1':  ('1x1',  800, 800),
    '16:9': ('16x9', 1600, 900),
}


def social_jpegs():
    """Every file that needs a JPEG twin: the per-page previews above plus each
    case study's hero, which its own page uses as its preview."""
    return set(SOCIAL.values()) | {'work-' + cs['hero'] for cs in CASE_STUDIES}


def slug_of(item):
    """Stable output name: explicit slug, else derived from the filename."""
    if item.get('slug'):
        return item['slug']
    if item.get('yt'):
        return 'yt-' + item['yt']
    base = item.get('src') or item.get('url') or item.get('title') or 'item'
    base = os.path.splitext(os.path.basename(base.rstrip('/')))[0]
    return re.sub(r'[^a-z0-9]+', '-', base.lower()).strip('-')


def ratio_of(item):
    """Declared ratio, defaulting YouTube thumbnails to 16:9."""
    if item.get('yt'):
        return '16:9'
    return item.get('ratio', '4:5')


def kind_of(item):
    """local = we own the file · yt = YouTube CDN · live = fetched from Instagram."""
    if item.get('yt'):
        return 'yt'
    if item.get('src'):
        return 'local'
    return 'live'


def clean_url(url):
    """Strip Instagram's tracking parameters from a copied link.

    '...instagram.com/p/Db3beNNCT2b/?utm_source=ig_web_copy_link&igsh=Mz...'
    -> '...instagram.com/p/Db3beNNCT2b/'
    """
    if not url:
        return None
    url = url.split('?')[0].split('#')[0]
    if not url.endswith('/') and 'watch' not in url:
        url += '/'
    return url


def platform_of(url):
    if not url:
        return None
    if 'instagram.com' in url:
        return 'Instagram'
    if 'youtube.com' in url or 'youtu.be' in url:
        return 'YouTube'
    if 'facebook.com' in url:
        return 'Facebook'
    return 'the original'


def all_local(work=None):
    """Everything with a local source file, for the image optimizer.

    `work` is the resolved list (WORK plus anything auto-discovered); it
    defaults to the hand-written WORK for standalone runs."""
    out = []
    for it in (WORK if work is None else work):
        if it.get('src'):
            out.append({**it, 'slug': slug_of(it), 'ratio': ratio_of(it),
                        'group': 'work'})
        # A carousel's cover is its first slide; every slide needs optimizing.
        for sl in it.get('slides', []):
            # `slide` tells optimize.py to skip the @sm variant: slides are only
            # ever shown full-size in the viewer, so a phone copy would ship
            # unused — and one more per slide with every carousel added.
            out.append({'src': sl['src'], 'slug': sl['slug'],
                        'ratio': ratio_of(it), 'group': 'work', 'slide': True})
    for it in PORTRAIT:
        out.append({**it, 'group': 'portrait'})
    for it in CLIENT_LOGOS:
        out.append({**it, 'ratio': '1:1', 'group': 'logo'})
    if SITE.get('logo_img'):
        # Group 'brand' keeps its own alpha and skips the client-logo recolour —
        # this mark is already the right colour and must not be repainted grey.
        out.append({'src': SITE['logo_img'], 'slug': 'mark',
                    'ratio': '1:1', 'group': 'brand'})
    return out


def chips(work=None):
    """Every tag actually in use, in CHIP_ORDER first, then any newcomers."""
    used = []
    for it in (WORK if work is None else work):
        for t in it.get('tags', []):
            if t not in used:
                used.append(t)
    ordered = [t for t in CHIP_ORDER if t in used]
    ordered += [t for t in used if t not in ordered]
    return ordered
