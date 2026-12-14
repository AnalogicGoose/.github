# AGENTS.md

Instructions for AI coding agents and contributors editing this `.github` repository.

## 1. Repository Purpose

This repository hosts the public organization profile (`profile/README.md`) and shared visual assets (`assets/`) for **AnalogicGoose**.

## 2. Non-Negotiable Rules

1. **Zero Fabrication.** Never add repositories, members, release numbers, stars, or links that do not exist publicly under `https://github.com/AnalogicGoose`. Keep private org membership and private repos out of `profile/README.md`.
2. **Relative Asset Paths.** `profile/README.md` renders from the `profile/` directory on GitHub, so local assets must be referenced as `../assets/...` (never `/assets/...` or broken raw branch URLs).
3. **GitHub Theme Parity.** Any custom SVG hero, section banner, or footer that uses theme-specific surfaces must provide both `*-dark.svg` and `*-light.svg` variants inside `<picture>` (`prefers-color-scheme`) tags so GitHub never renders duplicates.
4. **GitHub CSP-Safe SVGs.** Do not embed `<script>`, `<foreignObject>`, or external `@import` fonts in `.svg` files; GitHub's image proxy (`camo`) blocks them. Validate every SVG with `xmllint --noout assets/*.svg`.
