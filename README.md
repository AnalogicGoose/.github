# AnalogicGoose `.github`

Organization-wide community health files, visual assets, and the GitHub Organization Profile README for **[AnalogicGoose](https://github.com/AnalogicGoose)**.

## Structure

```text
.github/
├── AGENTS.md                 # Instructions and invariants for AI agents and contributors
├── README.md                 # This repository overview
├── assets/
│   ├── apple/                # Generated light/dark SVGs: hero, section titles, tiles, cards, footer
│   ├── goose-emblem.svg      # Original AnalogicGoose vector emblem
│   ├── goose-{light,dark}.png   # Homepage icons for each GitHub theme
│   └── projects/             # Local media synced from AnalogicGoose public repositories
├── scripts/
│   └── generate-assets.py    # Regenerates everything in assets/apple/
└── profile/
    └── README.md             # Rendered at https://github.com/AnalogicGoose
```

## Editing the profile visuals

The SVGs in `assets/apple/` are generated. Change the copy or design tokens in `scripts/generate-assets.py`, then run:

```bash
python3 scripts/generate-assets.py
xmllint --noout assets/apple/*.svg
```
