# animated-profile-radar

A hand-built **animated SVG "opportunity radar"** for your GitHub profile README. Your projects show up as radar *contacts* that the sweep locks onto, one at a time. No templates, no badge soup, no third-party widgets, no tracking — one Python script, two SVGs.

![preview](examples/preview.png)

## Why
Most profile READMEs reach for the same stat cards and badges. This renders a single bespoke banner where **every glyph is a vector path** (so it looks identical on every machine, with zero font dependency) and the only motion is cheap CSS + SMIL — no per-frame filters, ~100 KB per file.

## Quickstart
```bash
pip install fonttools cairosvg
python radar.py        # -> out/hero-dark.svg + out/hero-light.svg
```
Drop the two SVGs in your profile repo (e.g. `assets/`) and reference them from `README.md`:
```html
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg">
  <img alt="your name — opportunity radar" src="assets/hero-light.svg" width="100%">
</picture>
```
GitHub auto-swaps light/dark.

## Make it yours
Edit the `CONFIG` block at the top of `radar.py`:

| key | what it is |
|---|---|
| `name` | the big wordmark (lowercase reads well) |
| `contacts` | your projects as short labels — auto-arranged around the scope |
| `tracked` | the project under the spinning target-lock |
| `eyebrow` / `tagline` / `meta` | the text on the left |
| `coords` / `hud_label` | the HUD readout |

Colours live in the `TH` dict (dark + light). That's it.

## How it works
- **Type → paths** with `fonttools`, so there are no web fonts to load or break.
- The **sweep** rotates with SMIL; each contact **blips** and the **lock snaps** to it in sync with the beam, using a CSS `animation-delay` computed from the contact's bearing.
- Rendered/validated with `cairosvg`. Respects `prefers-reduced-motion` (composed still frame).

## Extras
`extras/` has the other banners from my profile you can adapt: a signal/oscilloscope strip (`signal.py`), project cards (`cards.py`), and a space→ocean scene (`scene.py`).

> Note: font lookup expects **Liberation** fonts (free, metric-compatible with Arial). Install them, or point `ff()` at any sans/mono you like.

## License
MIT — © 2026 David Russell. Built with [davidrussell.co](https://davidrussell.co).
