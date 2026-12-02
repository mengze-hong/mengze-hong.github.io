# mengzehong.com

Mengze Hong's academic homepage. Fully static HTML, CSS and vanilla JavaScript; no framework, build step or Jekyll is required.

## V5 design

The actual Tango reference is https://tango-preview.18-88-152-180.sslip.io/ . This revision follows its transparent, centered desktop navigation and compact floating bar on scroll, while excluding every pink/rose accent. The palette uses light blue, pale orange and light purple. The sunglasses mark is black and white with a restrained hover motion. The original portrait is preserved at 1280 × 1641.

The homepage contains research, seven selected papers and work experience. Each publication is a separate card with a 16px gap. The complete publication record has 22 papers and CCF/Preprint filters. Google Scholar profile metrics are 169 citations, h-index 8 and i10-index 7, as supplied by the owner on 2 December 2026.

## Files

`index.html` is the homepage; `publications/index.html` is the complete publication list; `404.html` is the error page. `assets/css/main.css` is the single design system, with light/dark tokens at the top. `assets/js/main.js` handles themes, navigation, menu, restrained motion and BibTeX copy. Images and icons are under `assets/img/`; the CV is `assets/Mengze_Hong_CV.pdf`.

## Preview locally

From this directory, run:

```bash
python3 -m http.server 8000
```

Then open http://localhost:8000/ .

## Editing

Edit the homepage's selected papers, experience and footer directly in `index.html`. Edit the complete publication data and template in `scripts/build_pubs.py`, then run:

```bash
python3 scripts/build_pubs.py
```

The generator derives filter counts and year groups. Do not hand-edit its output. Replace the portrait JPG/WebP without stretching or altering the subject. The share image is `assets/img/og.jpg` (1200 × 630); the monochrome SVG favicon and Apple touch icon sit beside it.

## GitHub Pages

This site publishes from the root of the `master` branch in `mengze-hong/mengze-hong.github.io`. Keep `CNAME` (`mengzehong.com`) and `.nojekyll`. The old Jekyll layouts and configuration are not used by this version. V5 deployment was authorized by the owner on 3 December 2026. Legacy files and Google verification are preserved for existing links; the static homepage does not depend on them.
