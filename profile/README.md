<div align="center">

  <a href="https://github.com/AnalogicGoose">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="../assets/banner-dark.svg" />
      <source media="(prefers-color-scheme: light)" srcset="../assets/banner-light.svg" />
      <img src="../assets/banner-dark.svg" alt="AnalogicGoose — Friends building random stuff: apps, AI, shaders &amp; games." width="100%" />
    </picture>
  </a>

  <br /><br />

  <p>
    <strong>An organization of friends who just enjoy building random software together.</strong><br />
    <sub>A native music player, an AI desktop companion, a GPU Liquid Glass engine, or a random game — if it sounds fun to build, we try it.</sub>
  </p>

  <p>
    <a href="https://github.com/AnalogicGoose/GoosicReborn/releases/latest"><img src="https://img.shields.io/github/v/release/AnalogicGoose/GoosicReborn?style=flat-square&logo=github&color=38A1FF&label=GoosicReborn" alt="GoosicReborn Latest Release" /></a>
    <a href="https://github.com/AnalogicGoose/SparkGlass/releases/latest"><img src="https://img.shields.io/github/v/release/AnalogicGoose/SparkGlass?style=flat-square&logo=rust&color=38BDF8&label=SparkGlass" alt="SparkGlass Latest Release" /></a>
    <a href="https://github.com/orgs/AnalogicGoose/repositories"><img src="https://img.shields.io/badge/Public%20Repos-17-2563EB?style=flat-square&logo=github&logoColor=white" alt="17 Public Repositories" /></a>
    <img src="https://img.shields.io/badge/Craft-Rust%20%C2%B7%20Swift%20%C2%B7%20C%23%20%C2%B7%20JS%20%C2%B7%20Python-1E293B?style=flat-square" alt="Languages" />
    <img src="https://img.shields.io/badge/Game%20Playgrounds-UEFN%20%C2%B7%20Unreal%20%C2%B7%20Roblox%20%C2%B7%20Godot-478CBF?style=flat-square" alt="Game Engines" />
  </p>

  <p>
    <a href="#who-we-are">Who We Are</a> ·
    <a href="#flagship">Flagship &amp; Featured</a> ·
    <a href="#side-projects">Side Projects</a> ·
    <a href="#craft">Craft &amp; Playgrounds</a> ·
    <a href="#flock">The Flock</a>
  </p>

</div>

<br />

<a id="who-we-are"></a>
<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="../assets/sections/section-who-we-are-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="../assets/sections/section-who-we-are-light.svg" />
    <img src="../assets/sections/section-who-we-are-dark.svg" alt="01 // Who We Are" width="100%" />
  </picture>
</p>

**AnalogicGoose** isn't a company or a rigid product studio — we're a group of friends who love building random projects just to see what we can make work. One month that means writing a native desktop music player with a Rust audio core; another month it's an animated AI companion on your desktop, a GPU Liquid Glass material engine, or a game prototype.

Alongside the apps and tools you see here, we also have hands-on experience building in **UEFN**, **Unreal Engine**, and **Roblox Studio** — most of those experiments never saw the light of day publicly, though they shaped how we think about tools, shaders, and worlds. *(And yes, we're also the fictional OS vendor behind **AG Linux** in `ag-blackout`.)*

<br />

<a id="flagship"></a>
<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="../assets/sections/section-flagship-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="../assets/sections/section-flagship-light.svg" />
    <img src="../assets/sections/section-flagship-dark.svg" alt="02 // Flagship &amp; Featured" width="100%" />
  </picture>
</p>

### 🏆 Released Flagship: [GoosicReborn](https://github.com/AnalogicGoose/GoosicReborn)

> **Our main released project out in the wild.** *Your YouTube Music, at home on your desktop.*

<table>
  <tr>
    <td width="48%" valign="top">
      <a href="https://github.com/AnalogicGoose/GoosicReborn">
        <img src="../assets/projects/goosic-macos-player.jpg" alt="GoosicReborn full player and synchronized lyrics on macOS" width="100%" />
      </a>
    </td>
    <td width="52%" valign="top">
      <p>
        <img src="../assets/projects/goosic-icon.svg" width="20" height="20" alt="" />
        <strong><a href="https://github.com/AnalogicGoose/GoosicReborn">GoosicReborn</a></strong> — A native, open-source YouTube Music desktop client built around a single <code>goosic-core</code> Rust playback authority paired with true native shells:
      </p>
      <ul>
        <li><strong>macOS:</strong> SwiftUI &amp; AppKit (universal build, macOS 14+)</li>
        <li><strong>Windows:</strong> WinUI 3 / C# (installer &amp; portable ZIP)</li>
        <li><strong>Linux:</strong> GTK 4 in Rust powered by <a href="https://github.com/AnalogicGoose/SparkGlass">SparkGlass</a> (alpha Flatpak)</li>
      </ul>
      <p>
        Features live InnerTube catalog browsing, synchronized lyrics, system media controls, and multi-OS CI releases (<code>0.4.x</code>, <code>MIT</code>).
      </p>
    </td>
  </tr>
</table>

### ✨ Production Engine & Active Spotlight

<table>
  <tr>
    <td width="50%" valign="top">
      <h4>✦ <a href="https://github.com/AnalogicGoose/Stella">Stella</a> — Desktop AI Companion</h4>
      <a href="https://github.com/AnalogicGoose/Stella">
        <img src="../assets/projects/stella-states.png" alt="Stella animated states: idle, listening, thinking, speaking" width="100%" />
      </a>
      <p>
        <em>Most assistants live in a browser tab and wait. Stella lives on your desktop.</em><br />
        A living Windows desktop AI companion (Electron + JS + Python) featuring an animated original character, <code>"Hey Stella"</code> wake-word voice chat, local microphone transcription, opt-in memory, and PC automation helpers.
      </p>
    </td>
    <td width="50%" valign="top">
      <h4><img src="../assets/projects/sparkglass-icon.svg" width="20" height="20" alt="" /> <a href="https://github.com/AnalogicGoose/SparkGlass">SparkGlass</a> — GPU Liquid Glass Engine (<code>v0.1.0</code>)</h4>
      <a href="https://github.com/AnalogicGoose/SparkGlass">
        <img src="../assets/projects/sparkglass-showcase.jpg" alt="SparkGlass Regular frosted panel and Control refractive pill over photography" width="100%" />
      </a>
      <p>
        <em>"Visual fidelity is the product. Everything else is infrastructure."</em><br />
        A production, windowless <strong>Rust + GLSL</strong> GPU material engine reproducing Apple's <strong>Liquid Glass</strong> — <code>IOR 1.5</code> refraction, frost, chromatic dispersion, edge lighting, and shadow — powering <strong>GoosicReborn</strong>'s Linux GTK 4 shell and standalone native apps via a panic-safe <code>extern "C"</code> ABI (12 presets, Linux GTK 4 / EGL verified, <code>MIT</code>).
      </p>
    </td>
  </tr>
</table>

<br />

<a id="side-projects"></a>
<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="../assets/sections/section-side-projects-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="../assets/sections/section-side-projects-light.svg" />
    <img src="../assets/sections/section-side-projects-dark.svg" alt="03 // Side Projects &amp; Lab" width="100%" />
  </picture>
</p>

Personal side quests, tool experiments, and prototypes we build for fun and learning:

| Project | What It Is | Stack | Status |
| :--- | :--- | :--- | :--- |
| <img src="../assets/projects/goose-feather.svg" width="16" height="16" alt="" /> **[GooseFeather](https://github.com/AnalogicGoose/GooseFeather)** | Side project: modular palette extraction, index picking, and zero-disk runtime shader tinting addon for Godot 4. | `GDScript` `GDShader` | `MIT` · Side Project |
| 💬 **[dialogue-flow](https://github.com/AnalogicGoose/dialogue-flow)** | Side project: reusable directed-graph conversation framework for Godot 4 built with Rust via `godot-rust`. | `GDScript` `Rust` | Early Dev |
| 🖥️ **[ag-blackout](https://github.com/AnalogicGoose/ag-blackout)** | Terminal/TUI hacking simulator simulating fictional **AG Linux** (`VirtualFS`, `sudo`/`su`, pipes, `AGPKG`, and playable contracts). | `Rust` `Ratatui` | `MIT` · Playable Slices |
| 🧠 **[BarbAI](https://github.com/AnalogicGoose/BarbAI)** | Local-first AI assistant &amp; agentic tool loop via `llama-cpp-python` with OpenAI/Anthropic-compatible endpoints. | `Python` `llama.cpp` | Dev Experiment |

<details>
<summary><strong>📦 Forks, Predecessors &amp; Lab Archive (10 more public repositories)</strong></summary>

<br />

| Repository | Description | Stack | Notes |
| :--- | :--- | :--- | :--- |
| **[tuf-f15-controls](https://github.com/AnalogicGoose/tuf-f15-controls)** | macOS fan, temp, power limit, charge limit, and keyboard backlight controls for the ASUS TUF Dash F15 (`FX517ZM`). | `ASL` `C++` `Swift` | Port/fork of `thanhnndev/ga403wm-hackintosh` (`BSD-3-Clause-Clear`) |
| **[Goosic](https://github.com/AnalogicGoose/Goosic)** | Original YouTube Music desktop client using InnerTube and a persistent WebPlayer. | `TypeScript` `Rust` | `GPL-3.0` · Predecessor to `GoosicReborn` |
| **[CapriGPT-OLD-](https://github.com/AnalogicGoose/CapriGPT-OLD-)** | Early local Windows desktop companion prototype (Ollama/Qwen + voice dictation). | `JavaScript` `Python` | Derived from `Capri`; precursor to `Stella` |
| **[Jarvis](https://github.com/AnalogicGoose/Jarvis)** | Fork of desktop AI sidekick creatures for macOS and Windows. | `JavaScript` `Rust` `Swift` | Fork of `KenKaiii/Jarvis` (`AGPL-3.0`) |
| **[FortniteHeliosMaterial](https://github.com/AnalogicGoose/FortniteHeliosMaterial)** | Chapter 5 &amp; Remix Chapter 2 terrain material assets for Fortnite Creative / UEFN. | `UEFN` | 2 forks · Public UEFN asset share |
| **[BarbAI-3M4](https://github.com/AnalogicGoose/BarbAI-3M4)** | Early multimodal Streamlit chat &amp; image-analysis interface for Barb AI. | `Jupyter` `Python` | Early prototype |
| **[Starlinked](https://github.com/AnalogicGoose/Starlinked)** | Experimental `barbaistarlinekd` Python project. | `Python` | `MIT` · Archive |
| **[HTMLPlayground](https://github.com/AnalogicGoose/HTMLPlayground)** | Collaborative HTML, CSS, and JavaScript practice sandbox. | `HTML` `CSS` `JS` | `MIT` · Learning sandbox |
| **[FunctionPro](https://github.com/AnalogicGoose/FunctionPro)** | Early crew repo (*"somos las meras cabras"*). | `Misc` | Crew archive |
| **[Hi-C-Te-Mod](https://github.com/AnalogicGoose/Hi-C-Te-Mod)** | Early Java mod experiment (`1.0` – `1.1`). | `Java` | Archive |

</details>

<br />

<a id="craft"></a>
<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="../assets/sections/section-craft-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="../assets/sections/section-craft-light.svg" />
    <img src="../assets/sections/section-craft-dark.svg" alt="04 // Craft &amp; Playgrounds" width="100%" />
  </picture>
</p>

Across shipped apps, GPU engines, and private game prototypes, this is the toolkit we reach for:

| Area | Tech &amp; Engines |
| :--- | :--- |
| **Native Apps &amp; Systems** | ![Rust](https://img.shields.io/badge/Rust-000000?style=flat-square&logo=rust&logoColor=white) ![Swift](https://img.shields.io/badge/SwiftUI%20%2F%20AppKit-F05138?style=flat-square&logo=swift&logoColor=white) ![C#](https://img.shields.io/badge/WinUI%203%20%2F%20C%23-512BD4?style=flat-square&logo=dotnet&logoColor=white) ![GTK](https://img.shields.io/badge/GTK%204-7FE719?style=flat-square&logo=gtk&logoColor=black) ![C](https://img.shields.io/badge/C%20ABI-A8B9CC?style=flat-square&logo=c&logoColor=black) ![GLSL](https://img.shields.io/badge/GLSL%20%2F%20OpenGL-5586A4?style=flat-square&logo=opengl&logoColor=white) |
| **Desktop AI &amp; Tooling** | ![Electron](https://img.shields.io/badge/Electron-47848F?style=flat-square&logo=electron&logoColor=white) ![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=flat-square&logo=javascript&logoColor=black) ![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white) ![GitHub Actions](https://img.shields.io/badge/Multi--OS%20CI-2088FF?style=flat-square&logo=githubactions&logoColor=white) |
| **Game Dev &amp; Unreleased Worlds** | ![UEFN](https://img.shields.io/badge/UEFN-0E1128?style=flat-square&logo=epicgames&logoColor=white) ![Unreal Engine](https://img.shields.io/badge/Unreal%20Engine-0E1128?style=flat-square&logo=unrealengine&logoColor=white) ![Roblox Studio](https://img.shields.io/badge/Roblox%20Studio-00A2FF?style=flat-square&logo=roblox&logoColor=white) ![Godot](https://img.shields.io/badge/Godot%204-478CBF?style=flat-square&logo=godotengine&logoColor=white) |

<br />

<a id="flock"></a>
<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="../assets/sections/section-flock-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="../assets/sections/section-flock-light.svg" />
    <img src="../assets/sections/section-flock-dark.svg" alt="05 // The Flock" width="100%" />
  </picture>
</p>

> *Organization member visibility is private on GitHub — these are the friends behind AnalogicGoose's original public repositories.*

<table>
  <tr>
    <td align="center" width="33%" valign="top">
      <a href="https://github.com/osgamerxd">
        <img src="https://avatars.githubusercontent.com/u/107735762?v=4&s=96" width="72" height="72" alt="osgamerxd" /><br />
        <strong>osgamerxd</strong>
      </a><br />
      <sub>Oscar Mantilla</sub><br />
      <sub><code>GoosicReborn</code> · <code>Goosic</code> · <code>tuf-f15-controls</code> · <code>FortniteHeliosMaterial</code></sub>
    </td>
    <td align="center" width="34%" valign="top">
      <a href="https://github.com/B1structor">
        <img src="https://avatars.githubusercontent.com/u/126987866?v=4&s=96" width="72" height="72" alt="B1structor" /><br />
        <strong>B1structor</strong>
      </a><br />
      <sub>Bismarck Flores</sub><br />
      <sub><code>SparkGlass</code> · <code>GoosicReborn</code> · <code>ag-blackout</code> · <code>BarbAI</code> · Godot side quests</sub>
    </td>
    <td align="center" width="33%" valign="top">
      <a href="https://github.com/Chocoyito01">
        <img src="https://avatars.githubusercontent.com/u/225608224?v=4&s=96" width="72" height="72" alt="Chocoyito01" /><br />
        <strong>Chocoyito01</strong>
      </a><br />
      <sub>Coco (<a href="https://github.com/Chocoyito1">Chocoyito1</a>)</sub><br />
      <sub><code>Stella</code> · <code>CapriGPT-OLD-</code></sub>
    </td>
  </tr>
</table>

<p align="center">
  Also building &amp; experimenting with the crew:
  <strong><a href="https://github.com/vaaeeee">vaaeeee</a></strong> (<code>Starlinked</code>, <code>BarbAI-3M4</code>, <code>FunctionPro</code>) ·
  <strong><a href="https://github.com/LuaDev3">LuaDev3</a></strong> (<code>HTMLPlayground</code>)
</p>

<p align="center">
  <sub>Upstream fork credits: <code>CapriGPT-OLD-</code> / <code>Stella</code> build on <a href="https://github.com/mochiiwuff">mochiiwuff</a>'s Capri base, <code>Goosic</code> includes early contributions from <a href="https://github.com/NUber-dev">NUber-dev</a>, <code>Jarvis</code> is forked from <a href="https://github.com/KenKaiii/Jarvis">KenKaiii/Jarvis</a>, and <code>tuf-f15-controls</code> ports <a href="https://github.com/thanhnndev/ga403wm-hackintosh">thanhnndev/ga403wm-hackintosh</a>.</sub>
</p>

<br />

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="../assets/footer-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="../assets/footer-light.svg" />
    <img src="../assets/footer-dark.svg" alt="AnalogicGoose — Friends making random things, honk when it compiles." width="100%" />
  </picture>
</div>
