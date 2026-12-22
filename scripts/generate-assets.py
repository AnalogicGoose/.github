"""Generate the Apple-style light/dark SVG assets for the AnalogicGoose org profile.

Usage: python3 scripts/generate-assets.py
Writes every file in assets/apple/. Edit the copy and tokens here, then re-run.
"""
import base64
import re
from pathlib import Path
from xml.sax.saxutils import escape

REPO = Path(__file__).resolve().parent.parent
OUT = REPO / "assets"

FONT = "-apple-system, BlinkMacSystemFont, 'SF Pro Display', 'SF Pro Text', 'Helvetica Neue', Helvetica, Arial, sans-serif"

THEMES = {
    "light": dict(
        tile="#F5F5F7", ink="#1D1D1F", sub="#6E6E73", link="#0066CC",
        accent="#0071E3", new="#BF4800", hair="#D2D2D7", card="#FFFFFF",
    ),
    "dark": dict(
        tile="#161617", ink="#F5F5F7", sub="#86868B", link="#2997FF",
        accent="#0071E3", new="#F56300", hair="#424245", card="#1D1D1F",
    ),
}

# The goose emblem is nested as an inner <svg> so its own defs and viewBox stay intact.
emblem = (OUT / "goose-emblem.svg").read_text()
emblem_inner = re.search(r"<svg[^>]*>(.*)</svg>", emblem, re.S).group(1)
logo_defs = ""


def logo(x, y, size):
    return (
        f'<svg x="{x:.1f}" y="{y:.1f}" width="{size}" height="{size * 282 / 289:.1f}" '
        f'viewBox="0 0 289 282">{emblem_inner}</svg>'
    )


def svg(w, h, body, defs=""):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none">\n'
        f"  <defs>{defs}</defs>\n{body}\n</svg>\n"
    )


def text(x, y, s, size, weight, fill, anchor="start", ls=None, extra=""):
    ls_attr = f' letter-spacing="{ls}"' if ls is not None else ""
    return (
        f'  <text x="{x}" y="{y}" text-anchor="{anchor}" font-family="{FONT}" font-size="{size}" '
        f'font-weight="{weight}"{ls_attr} fill="{fill}"{extra}>{escape(s)}</text>'
    )


def write(name, theme, content):
    path = OUT / f"{name}-{theme}.svg"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content)


for theme, c in THEMES.items():
    # ---- Hero -------------------------------------------------------------
    W, H = 1200, 500
    body = [
        f'  <rect width="{W}" height="{H}" rx="28" fill="{c["tile"]}" />',
        logo(W / 2 - 52, 64, 104),
        text(W / 2, 262, "AnalogicGoose", 76, 600, c["ink"], "middle", -1.6),
        text(W / 2, 314, "Friends building random software, together.", 28, 400, c["ink"], "middle", -0.3),
        text(W / 2, 360, "Apps. AI. Shaders. Games.", 21, 400, c["sub"], "middle", -0.1),
        text(W / 2, 424, "Explore the lineup \u203A", 21, 400, c["link"], "middle"),
    ]
    write("apple/hero", theme, svg(W, H, "\n".join(body), logo_defs))

    # ---- Section headlines (two-tone, Apple Store style) -----------------
    sections = {
        "who": ("Who we are.", "Friends, not a studio."),
        "flagship": ("The flagship.", "Our main release, out in the wild."),
        "lineup": ("Also in the lineup.", "The engine and the companion."),
        "side": ("Side quests.", "Built for fun, and for learning."),
        "toolkit": ("The toolkit.", "What we reach for."),
        "flock": ("The flock.", "The friends behind it all."),
    }
    for key, (strong, soft) in sections.items():
        body = (
            f'  <text x="0" y="52" font-family="{FONT}" font-size="40" font-weight="600" letter-spacing="-0.6">'
            f'<tspan fill="{c["ink"]}">{escape(strong)}</tspan>'
            f'<tspan fill="{c["sub"]}"> {escape(soft)}</tspan></text>'
        )
        write(f"apple/section-{key}", theme, svg(1200, 76, body))

    # ---- Product title tiles ---------------------------------------------
    products = {
        "goosic": ("Flagship", "GoosicReborn", "Your YouTube Music, at home on your desktop."),
        "sparkglass": ("Engine", "SparkGlass", "Liquid Glass, rendered on the GPU. In Rust."),
        "stella": ("Companion", "Stella", "Most assistants wait in a tab. Stella lives on your desktop."),
    }
    for key, (eyebrow, name, tagline) in products.items():
        W, H = 1200, 230
        body = [
            f'  <rect width="{W}" height="{H}" rx="28" fill="{c["tile"]}" />',
            text(W / 2, 68, eyebrow, 17, 600, c["new"], "middle", 0.2),
            text(W / 2, 136, name, 60, 600, c["ink"], "middle", -1.2),
            text(W / 2, 184, tagline, 24, 400, c["ink"], "middle", -0.2),
        ]
        if key == "sparkglass":
            icon = (OUT / "projects/sparkglass-icon.png").read_bytes()
            encoded = base64.b64encode(icon).decode("ascii")
            body.append(f'  <image x="90" y="43" width="144" height="144" href="data:image/png;base64,{encoded}" />')
        write(f"apple/product-{key}", theme, svg(W, H, "\n".join(body)))

    # ---- GoosicReborn platform spec strip ---------------------------------
    W, H = 1200, 180
    cols = [
        ("macOS", "SwiftUI & AppKit", "Universal build \u00B7 macOS 14+"),
        ("Windows", "WinUI 3 \u00B7 C#", "Installer & portable ZIP"),
        ("Linux", "GTK 4 \u00B7 Rust \u00B7 SparkGlass", "Experimental Flatpak"),
    ]
    body = [f'  <rect width="{W}" height="{H}" rx="28" fill="{c["tile"]}" />']
    for i, (os_, stack, note) in enumerate(cols):
        cx = 200 + i * 400
        body += [
            text(cx, 72, os_, 32, 600, c["ink"], "middle", -0.5),
            text(cx, 108, stack, 17, 400, c["ink"], "middle"),
            text(cx, 134, note, 15, 400, c["sub"], "middle"),
        ]
        if i:
            body.append(f'  <rect x="{cx - 200}" y="44" width="1" height="96" fill="{c["hair"]}" />')
    write("apple/spec-goosic", theme, svg(W, H, "\n".join(body)))

    # ---- Side-quest cards (2-up, each its own linked image) --------------
    cards = {
        "goosefeather": ("Godot 4 addon", "GooseFeather", ["Palette extraction and runtime", "shader tinting, zero disk writes."], "GDScript \u00B7 GDShader \u00B7 MIT"),
        "dialogue-flow": ("Godot 4 + Rust", "dialogue-flow", ["A reusable, graph-based", "conversation framework."], "Rust \u00B7 godot-rust \u00B7 Early dev"),
        "ag-blackout": ("Terminal game", "ag-blackout", ["A hacking simulator running", "the fictional AG Linux."], "Rust \u00B7 Ratatui \u00B7 MIT"),
        "tuf-controls": ("Linux app", "tuf-controls", ["ASUS laptop control: modes, battery", "limits, RGB and dGPU status."], "Rust \u00B7 CLI \u00B7 TUI \u00B7 Desktop GUI"),
        "barbai": ("Local AI", "BarbAI", ["Local-first assistant with an", "agentic tool loop."], "Python \u00B7 llama.cpp \u00B7 Experiment"),
    }
    for key, (eyebrow, name, lines, stack) in cards.items():
        W, H = 580, 300
        body = [
            f'  <rect width="{W}" height="{H}" rx="24" fill="{c["tile"]}" />',
            text(40, 62, eyebrow, 15, 600, c["new"], ls=0.2),
            text(40, 112, name, 40, 600, c["ink"], ls=-0.8),
            text(40, 158, lines[0], 20, 400, c["ink"], ls=-0.1),
            text(40, 186, lines[1], 20, 400, c["ink"], ls=-0.1),
            text(40, 238, stack, 15, 400, c["sub"]),
            text(40, 268, "Learn more \u203A", 17, 400, c["link"]),
        ]
        write(f"apple/card-{key}", theme, svg(W, H, "\n".join(body)))

    # ---- Toolkit ---------------------------------------------------------
    W, H = 1200, 330
    groups = [
        ("Native apps & systems", ["Rust", "SwiftUI / AppKit", "WinUI 3 / C#", "GTK 4", "GPUI", "wgpu / GLSL"]),
        ("Desktop AI & tooling", ["Electron", "JavaScript", "Python", "Multi-OS CI"]),
        ("Games & worlds", ["UEFN", "Unreal Engine", "Roblox Studio", "Godot 4"]),
    ]
    body = [f'  <rect width="{W}" height="{H}" rx="28" fill="{c["tile"]}" />']
    for i, (title, items) in enumerate(groups):
        x = 60 + i * 380
        body.append(text(x, 70, title, 21, 600, c["ink"], ls=-0.3))
        body.append(f'  <rect x="{x}" y="88" width="320" height="1" fill="{c["hair"]}" />')
        for j, item in enumerate(items):
            body.append(text(x, 126 + j * 31, item, 17, 400, c["sub"]))
    write("apple/toolkit", theme, svg(W, H, "\n".join(body)))

    # ---- Footer ----------------------------------------------------------
    W, H = 1200, 64
    body = [
        f'  <rect x="0" y="8" width="{W}" height="1" fill="{c["hair"]}" />',
        text(0, 44, "AnalogicGoose", 13, 600, c["sub"]),
        text(W, 44, "Friends making random things. Honk when it compiles.", 13, 400, c["sub"], "end"),
    ]
    write("apple/footer", theme, svg(W, H, "\n".join(body)))

print(f"Wrote assets to {OUT / 'apple'}")
