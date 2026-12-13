# Zhen-Bo Su — academic homepage

English academic website built with Franklin.jl, starting from its MIT-licensed basic template. Visual references: Ricardo Rosa and Circuitscape. No assets or text copied from those sites.

## Preview

```julia
using Pkg
Pkg.activate(".")
Pkg.instantiate()
using Franklin
serve()
```

## Build

```julia
using Franklin
optimize(prerender=false, minify=false)
```

Output: `__site/`. Content lives in `index.md`, `research.md`, `publications.md`, and `cv.md`; layout in `_layout/`; styles in `_css/basic.css`.

Before public release: add the user's selected portrait, email, verified publication list, scholar/ADS links and optional PDF CV. Review research text with the user. Current name format is Zhen-Bo Su.

## Update publications

Edit `_assets/publications/publications.json`, then run `python3 scripts/render_publications.py` from the site directory. This regenerates `publications.md` with structured HTML; avoid editing generated entries by hand. Author lists truncated in the supplied export remain truncated.

## Typography

English body text uses Source Serif 4 through Google Fonts. Navigation and captions use Inter through its official rsms.me stylesheet. Webfont loading requires network access; fallbacks are provided. Chinese text uses the locally installed 喜鹊宋体简体版 via `local()`. No font files are currently bundled.

## GitHub Pages

The workflow `.github/workflows/pages.yml` builds the Franklin source and deploys `__site/`. In the repository's Settings → Pages, set Source to **GitHub Actions** (not Deploy from a branch). Pushing Markdown source alone does not render a Franklin website through GitHub's default Jekyll publishing.
