# sheerazalichaudhary.github.io

Portfolio of **Sheraz Ali** — graphic designer, brand identity and social design
for Islamic education and non-profit media.

Live at <https://sheerazalichaudhary.github.io/>

## What is in this repo

Only the published site — about 13 MB. The original artwork stays on my machine:
every piece already has a small optimized copy in `assets/img/`, and that is what
the pages load. See `.gitignore`.

```
index.html            the masonry grid of the work
about.html            portrait, intro, tools, clients
contact.html
sa-productions.html   case study
explore-4.html        case study

assets/styles.css     the design system
assets/main.js         behaviour: filter chips, viewer, eased scroll
assets/img/            optimized WebP + the four social-preview JPEGs
assets/favicon.png

content.py            the only file edited by hand
build.py              run after editing content.py
optimize.py           image engine
discover.py           finds work not listed by hand
icons.py              inline SVG icon sprite
casepage.py           case-study page template
```

## Rebuilding

Needs Python with Pillow (`pip install pillow`), and the source artwork folders
present locally.

```
python build.py
```

It re-optimizes the images and regenerates every page. `assets/img/_sizes.json`
and `_manifest.json` are committed so the site can be rebuilt even with the
originals archived off this repo.

## Why .nojekyll

GitHub Pages runs Jekyll by default, which skips files and folders beginning with
an underscore. This site is plain HTML and needs serving exactly as committed, so
`.nojekyll` turns that processing off.
