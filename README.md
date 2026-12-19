# Sheraz Ali Chaudhary — portfolio

Live: <https://sheerazalichaudhary.github.io/>  ·  design: violet / saffron gold / coral on midnight and chalk, League Gothic + Outfit.

## How the site is made

The pages in the repository root are **generated**. Do not edit the HTML by hand; change the generator and rebuild.

| Path | What it is |
|---|---|
| `tools/build.py` | Generator. Writes `index.html`, `work.html`, `about.html`, `contact.html`, `sa-productions.html`, `explore-4.html`. Run `python tools/build.py`. |
| `data/pieces.json` | The Work archive: one entry per piece (`cat`, `title`, `src`, `sm`, `w`, `h`, `sub`). |
| `assets/site.css`, `assets/site.js` | Design system and behaviour (palette variables at the top of the CSS). |
| `assets/img/` | Optimised images the pages load (WebP, with `@sm.webp` small versions). |
| `legacy/` | The previous design's scripts and notes. Kept for reference only. Running them from here will not work; they expect to sit in the repo root and would write old-design pages. |

Original artwork folders (`Posters/`, `Carousels/`, ...) stay on this computer and are ignored by git.

## Adding a piece to the Work archive

1. Export an optimised WebP into `assets/img/` and a small version named `<same-name>@sm.webp` (about 450 px wide).
2. Add an entry at the top of `data/pieces.json`.
3. `python tools/build.py`, then check it in a browser (`python -m http.server 5173` in this folder).

## Publishing

Use GitHub Desktop (see `PUBLISH.md`). Commit the changed pages and assets, then **Push origin**.
The old design is saved on GitHub as the tag `old-design-backup`.
