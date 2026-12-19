# AGENTS.md

Instructions for AI coding agents and contributors editing this `.github` repository.

## 1. Repository Purpose

This repository hosts the public organization profile (`profile/README.md`) and shared visual assets (`assets/`) for **AnalogicGoose**.

## 2. Non-Negotiable Rules

1. **Zero Fabrication.** Never add repositories, members, release numbers, stars, or links that do not exist publicly under `https://github.com/AnalogicGoose`. Keep private org membership and private repos out of `profile/README.md`.
2. **Relative Asset Paths.** `profile/README.md` renders from the `profile/` directory on GitHub, so local assets must be referenced as `../assets/...` (never `/assets/...` or broken raw branch URLs).
3. **GitHub Theme Parity.** Any custom SVG hero, section banner, or footer that uses theme-specific surfaces must provide both `*-dark.svg` and `*-light.svg` variants inside `<picture>` (`prefers-color-scheme`) tags so GitHub never renders duplicates.
4. **GitHub CSP-Safe SVGs.** Do not embed `<script>`, `<foreignObject>`, or external `@import` fonts in `.svg` files; GitHub's image proxy (`camo`) blocks them. Validate every SVG with `xmllint --noout assets/*.svg`.
5. **Generated Assets.** Never hand-edit files in `assets/apple/`. Change `scripts/generate-assets.py` and re-run it, so light and dark variants stay in sync.
6. **Wrap Every `<picture>`.** In `profile/README.md`, put each standalone `<picture>` inside `<p>` (or `<div>`/`<a>`). A bare `<picture>` gets its `<img>` wrapped in `<p>` by GitHub's markdown, which breaks dark/light switching.
7. **No Hardcoded Versions.** Don't bake release numbers into SVGs or prose. Use live `img.shields.io` release badges instead.

## 3. Design System

The profile follows an apple.com-inspired look: generous whitespace, flat rounded tiles, system SF type and no grids, glows or monospace labels.

| Token | Light | Dark | Use |
| :--- | :--- | :--- | :--- |
| `tile` | `#F5F5F7` | `#161617` | Tile and card backgrounds |
| `ink` | `#1D1D1F` | `#F5F5F7` | Headlines and body text |
| `sub` | `#6E6E73` | `#86868B` | Secondary text, second half of section titles |
| `link` | `#0066CC` | `#2997FF` | "Learn more ›" style links |
| `new` | `#BF4800` | `#F56300` | Eyebrow labels above product names |
| `hair` | `#D2D2D7` | `#424245` | Hairline dividers |

- **Type:** `-apple-system, BlinkMacSystemFont, 'SF Pro Display', ...`, semibold (600) headlines with slight negative letter-spacing.
- **Section titles:** two-tone, Apple Store style: `**Strong phrase.** Softer grey phrase.`
- **Radii:** 28px for full-width tiles, 24px for 2-up cards.
- **Links:** sentence case with a trailing ` ›`.
