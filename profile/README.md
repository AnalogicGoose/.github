<div align="center">

<a href="#apps">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="../assets/apple/hero-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="../assets/apple/hero-light.svg" />
    <img src="../assets/apple/hero-light.svg" alt="AnalogicGoose. A group of friends building software together. Desktop apps, a GPU glass library and games." width="100%" />
  </picture>
</a>

<p>
  <a href="https://github.com/AnalogicGoose/GoosicReborn/releases/latest"><img src="https://img.shields.io/github/v/release/AnalogicGoose/GoosicReborn?style=flat&label=GoosicReborn&labelColor=1D1D1F&color=0071E3" alt="GoosicReborn latest release" /></a>
  <a href="https://github.com/AnalogicGoose/Glint/releases/latest"><img src="https://img.shields.io/github/v/release/AnalogicGoose/Glint?style=flat&label=Glint&labelColor=1D1D1F&color=0071E3" alt="Glint latest release" /></a>
  <a href="https://github.com/AnalogicGoose/SparkGlass/releases/latest"><img src="https://img.shields.io/github/v/release/AnalogicGoose/SparkGlass?style=flat&label=SparkGlass&labelColor=1D1D1F&color=0071E3" alt="SparkGlass latest release" /></a>
</p>

<p>
  <a href="#who-we-are">Who we are</a>&nbsp;&nbsp;·&nbsp;&nbsp;<a href="#apps">Our apps</a>&nbsp;&nbsp;·&nbsp;&nbsp;<a href="#library">The library</a>&nbsp;&nbsp;·&nbsp;&nbsp;<a href="#side-quests">Side quests</a>&nbsp;&nbsp;·&nbsp;&nbsp;<a href="#toolkit">Toolkit</a>&nbsp;&nbsp;·&nbsp;&nbsp;<a href="#flock">The flock</a>
</p>

</div>

<br />

<a id="who-we-are"></a>
<p>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/apple/section-who-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="../assets/apple/section-who-light.svg" />
  <img src="../assets/apple/section-who-light.svg" alt="Who we are. How our projects start." width="100%" />
</picture>
</p>

We’re **AnalogicGoose**, a group of friends who build software we want to use. Sometimes a single idea grows into the foundation for everything else: the Liquid Glass library we built for [GoosicReborn](#apps), [SparkGlass](#library), now powers both GoosicReborn and [Glint](#glint) — our second deployed desktop app.

We also make game prototypes in **UEFN**, **Unreal Engine** and **Roblox Studio**. In [ag-blackout](https://github.com/AnalogicGoose/ag-blackout), we even run a fictional operating system company.

<br />

<a id="apps"></a>
<p>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/apple/section-apps-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="../assets/apple/section-apps-light.svg" />
  <img src="../assets/apple/section-apps-light.svg" alt="Our apps. Shipped for your desktop." width="100%" />
</picture>
</p>

<div align="center">

<a href="https://github.com/AnalogicGoose/GoosicReborn">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="../assets/apple/product-goosic-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="../assets/apple/product-goosic-light.svg" />
    <img src="../assets/apple/product-goosic-light.svg" alt="GoosicReborn. Your YouTube Music, at home on your desktop." width="100%" />
  </picture>
</a>

<a href="https://github.com/AnalogicGoose/GoosicReborn">Learn more ›</a>&nbsp;&nbsp;&nbsp;&nbsp;<a href="https://github.com/AnalogicGoose/GoosicReborn/releases/latest">Download ›</a>&nbsp;&nbsp;&nbsp;&nbsp;<a href="#library">Powered by SparkGlass ›</a>

<br />

<a href="https://github.com/AnalogicGoose/GoosicReborn"><img src="../assets/projects/goosic-macos-player.jpg" alt="GoosicReborn full player with synchronized lyrics on macOS" width="100%" /></a>

<p>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/apple/spec-goosic-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="../assets/apple/spec-goosic-light.svg" />
  <img src="../assets/apple/spec-goosic-light.svg" alt="macOS: GPUI, wgpu and system glass, universal build, macOS 14+. Windows: GPUI, wgpu and SparkGlass, setup and portable ZIP. Linux: GPUI, wgpu and SparkGlass, experimental AppImage." width="100%" />
</picture>
</p>

</div>

GoosicReborn plays YouTube Music through one shared Rust playback authority, synchronized kinetic lyrics and system media controls. New development runs on a unified **GPUI + wgpu** desktop interface across macOS, Windows and Linux (including a Linux AppImage), **Powered by [SparkGlass](https://github.com/AnalogicGoose/SparkGlass)** for Liquid Glass on Windows and Linux (and native system glass on newer macOS), while earlier stable releases shipped SwiftUI and WinUI 3 shells.

[Licensing](https://github.com/AnalogicGoose/GoosicReborn#licensing) · Licensed under `GPL-3.0-or-later`.

<br />

<a id="glint"></a>
<div align="center">

<a href="https://github.com/AnalogicGoose/Glint">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="../assets/apple/product-glint-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="../assets/apple/product-glint-light.svg" />
    <img src="../assets/apple/product-glint-light.svg" alt="Glint. A fast little launcher for Windows 11, made of glass." width="100%" />
  </picture>
</a>

<a href="https://github.com/AnalogicGoose/Glint">Learn more ›</a>&nbsp;&nbsp;&nbsp;&nbsp;<a href="https://github.com/AnalogicGoose/Glint/releases/latest">Download ›</a>&nbsp;&nbsp;&nbsp;&nbsp;<a href="#library">Powered by SparkGlass ›</a>

<br />

<a href="https://github.com/AnalogicGoose/Glint"><img src="../assets/projects/glint-demo.webp" alt="Glint on Windows 11: glass chips melting into the search bar and opening into panels" width="100%" /></a>

<p>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/apple/spec-glint-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="../assets/apple/spec-glint-light.svg" />
  <img src="../assets/apple/spec-glint-light.svg" alt="Alt + Space: apps, files and clipboard, forgiving search and custom words. Direct3D 11: powered by SparkGlass, live refraction and melting glass. Out of the way: ~15 MB idle on Windows 11, zero telemetry, releases GPU." width="100%" />
</picture>
</p>

</div>

Our second deployed desktop app: press `Alt+Space`, type a few letters, and launch apps, jump to recent files, paste from clipboard history, toggle PC controls, or open grouped workspaces with one custom word. Built in Rust with `windows-rs` and **Powered by [SparkGlass](https://github.com/AnalogicGoose/SparkGlass)** over Direct3D 11 for real live refraction and melting `MorphShape` transitions — with zero telemetry and roughly 15 MB of memory while hidden.

[License](https://github.com/AnalogicGoose/Glint/blob/main/LICENSE) · Proprietary freeware, free to download and use.

<br />

<a id="library"></a>
<p>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/apple/section-library-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="../assets/apple/section-library-light.svg" />
  <img src="../assets/apple/section-library-light.svg" alt="The library. The glass behind our apps." width="100%" />
</picture>
</p>

<div align="center">

<a href="https://github.com/AnalogicGoose/SparkGlass">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="../assets/apple/product-sparkglass-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="../assets/apple/product-sparkglass-light.svg" />
    <img src="../assets/apple/product-sparkglass-light.svg" alt="SparkGlass. Liquid Glass in Rust. Powering GoosicReborn and Glint." width="100%" />
  </picture>
</a>

<a href="https://github.com/AnalogicGoose/SparkGlass">Learn more ›</a>&nbsp;&nbsp;&nbsp;&nbsp;<a href="https://github.com/AnalogicGoose/SparkGlass/releases/latest">Releases ›</a>

<br />

<a href="https://github.com/AnalogicGoose/SparkGlass"><img src="../assets/projects/sparkglass-d3d11.jpg" alt="SparkGlass Direct3D 11 renders in light and dark showing melting drops, a growing bar, and a glass-on-glass panel" width="100%" /></a>

<p>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/apple/spec-sparkglass-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="../assets/apple/spec-sparkglass-light.svg" />
  <img src="../assets/apple/spec-sparkglass-light.svg" alt="Core (CPU): glam only, GlassScene, 13 presets and MorphShape. wgpu (default): D3D12, Vulkan and Metal, powers GoosicReborn. Direct3D 11: Windows premultiplied BGRA, powers Glint." width="100%" />
</picture>
</p>

</div>

SparkGlass has consolidated into a pure-Rust GPU Liquid Glass library that reads the frame your app has already drawn while you keep full control of your window, input and render loop. It ships a pure-CPU core (`glam`, 13 presets, `MorphShape` SDFs), a default cross-platform **wgpu** renderer (Direct3D 12, Vulkan, Metal — powering [GoosicReborn](#apps)), and an optional Windows **Direct3D 11** renderer with melting shapes and glass-on-glass stacking (powering [Glint](#glint)). The archived OpenGL / C ABI series remains available on earlier tags.

Dual-licensed: [GPL-3.0-only](https://github.com/AnalogicGoose/SparkGlass/blob/main/LICENSE) for open source · [Commercial license](https://github.com/AnalogicGoose/SparkGlass/blob/main/LICENSE-COMMERCIAL.md) for proprietary use.

<br />

<a id="side-quests"></a>
<p>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/apple/section-side-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="../assets/apple/section-side-light.svg" />
  <img src="../assets/apple/section-side-light.svg" alt="Side quests. Built for fun, and for learning." width="100%" />
</picture>
</p>

<p align="center">
  <a href="https://github.com/AnalogicGoose/GooseFeather"><picture><source media="(prefers-color-scheme: dark)" srcset="../assets/apple/card-goosefeather-dark.svg" /><img src="../assets/apple/card-goosefeather-light.svg" alt="GooseFeather. Godot 4 palette and shader tinting addon." width="49%" /></picture></a>
  <a href="https://github.com/AnalogicGoose/dialogue-flow"><picture><source media="(prefers-color-scheme: dark)" srcset="../assets/apple/card-dialogue-flow-dark.svg" /><img src="../assets/apple/card-dialogue-flow-light.svg" alt="dialogue-flow. Graph-based conversation framework for Godot 4 in Rust." width="49%" /></picture></a>
  <a href="https://github.com/AnalogicGoose/ag-blackout"><picture><source media="(prefers-color-scheme: dark)" srcset="../assets/apple/card-ag-blackout-dark.svg" /><img src="../assets/apple/card-ag-blackout-light.svg" alt="ag-blackout. Terminal hacking simulator running AG Linux." width="49%" /></picture></a>
  <a href="https://github.com/AnalogicGoose/tuf-controls"><picture><source media="(prefers-color-scheme: dark)" srcset="../assets/apple/card-tuf-controls-dark.svg" /><img src="../assets/apple/card-tuf-controls-light.svg" alt="tuf-controls. Lightweight ASUS laptop control for Linux, with a CLI, TUI and desktop GUI." width="49%" /></picture></a>
  <a href="https://github.com/AnalogicGoose/BarbAI"><picture><source media="(prefers-color-scheme: dark)" srcset="../assets/apple/card-barbai-dark.svg" /><img src="../assets/apple/card-barbai-light.svg" alt="BarbAI. Local-first AI assistant with an agentic tool loop." width="49%" /></picture></a>
</p>

<details>
<summary><strong>The archive.</strong> Forks, predecessors and lab experiments (11 more public repositories).</summary>

<br />

| Repository | What it is | Stack | Notes |
| :--- | :--- | :--- | :--- |
| **[Stella](https://github.com/AnalogicGoose/Stella)** | Animated Windows desktop AI companion with `"Hey Stella"` wake-word voice chat, local transcription, opt-in memory and PC helpers. | `Electron` `JavaScript` `Python` | On hold / archived — may or may not resume |
| **[tuf-f15-controls](https://github.com/AnalogicGoose/tuf-f15-controls)** | macOS fan, temp, power limit, charge limit and keyboard backlight controls for the ASUS TUF Dash F15 (`FX517ZM`). | `ASL` `C++` `Swift` | Port of `thanhnndev/ga403wm-hackintosh` (`BSD-3-Clause-Clear`) |
| **[Goosic](https://github.com/AnalogicGoose/Goosic)** | The original YouTube Music desktop client, using InnerTube and a persistent WebPlayer. | `TypeScript` `Rust` | `GPL-3.0` · Predecessor to GoosicReborn |
| **[CapriGPT-OLD-](https://github.com/AnalogicGoose/CapriGPT-OLD-)** | Early local Windows desktop companion prototype (Ollama/Qwen + voice dictation). | `JavaScript` `Python` | Derived from Capri; precursor to Stella |
| **[Jarvis](https://github.com/AnalogicGoose/Jarvis)** | Fork of desktop AI sidekick creatures for macOS and Windows. | `JavaScript` `Rust` `Swift` | Fork of `KenKaiii/Jarvis` (`AGPL-3.0`) |
| **[FortniteHeliosMaterial](https://github.com/AnalogicGoose/FortniteHeliosMaterial)** | Chapter 5 and Remix Chapter 2 terrain materials for Fortnite Creative / UEFN. | `UEFN` | Public UEFN asset share |
| **[BarbAI-3M4](https://github.com/AnalogicGoose/BarbAI-3M4)** | Early multimodal Streamlit chat and image-analysis interface for Barb AI. | `Jupyter` `Python` | Early prototype |
| **[Starlinked](https://github.com/AnalogicGoose/Starlinked)** | Experimental `barbaistarlinekd` Python project. | `Python` | `MIT` · Archive |
| **[HTMLPlayground](https://github.com/AnalogicGoose/HTMLPlayground)** | Collaborative HTML, CSS and JavaScript practice sandbox. | `HTML` `CSS` `JS` | `MIT` · Learning sandbox |
| **[FunctionPro](https://github.com/AnalogicGoose/FunctionPro)** | Early crew repo (*"somos las meras cabras"*). | `Misc` | Crew archive |
| **[Hi-C-Te-Mod](https://github.com/AnalogicGoose/Hi-C-Te-Mod)** | Early Java mod experiment (`1.0` – `1.1`). | `Java` | Archive |

</details>

<br />

<a id="toolkit"></a>
<p>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/apple/section-toolkit-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="../assets/apple/section-toolkit-light.svg" />
  <img src="../assets/apple/section-toolkit-light.svg" alt="The toolkit. What we reach for." width="100%" />
</picture>
</p>

<p>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/apple/toolkit-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="../assets/apple/toolkit-light.svg" />
  <img src="../assets/apple/toolkit-light.svg" alt="Native apps and systems: Rust, GPUI, wgpu and Direct3D 11, WGSL / HLSL / GLSL, SwiftUI and WinUI 3. Desktop AI and tooling: Python, llama.cpp, Electron and JavaScript, Multi-OS CI. Games and worlds: UEFN, Unreal Engine, Roblox Studio, Godot 4." width="100%" />
</picture>
</p>

<br /><br />

<a id="flock"></a>
<p>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/apple/section-flock-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="../assets/apple/section-flock-light.svg" />
  <img src="../assets/apple/section-flock-light.svg" alt="The flock. The friends behind it all." width="100%" />
</picture>
</p>

<table>
  <tr>
    <td align="center" width="33%" valign="top">
      <a href="https://github.com/osgamerxd">
        <img src="https://avatars.githubusercontent.com/u/107735762?v=4&s=160" width="88" height="88" alt="osgamerxd" /><br />
        <strong>osgamerxd</strong>
      </a><br />
      <sub>Oscar Mantilla</sub><br /><br />
      <sub>GoosicReborn · Goosic · tuf-f15-controls · FortniteHeliosMaterial</sub>
    </td>
    <td align="center" width="34%" valign="top">
      <a href="https://github.com/B1structor">
        <img src="https://avatars.githubusercontent.com/u/126987866?v=4&s=160" width="88" height="88" alt="B1structor" /><br />
        <strong>B1structor</strong>
      </a><br />
      <sub>Bismarck Flores</sub><br /><br />
      <sub>SparkGlass · GoosicReborn · Glint · tuf-controls · ag-blackout · BarbAI · Godot side quests</sub>
    </td>
    <td align="center" width="33%" valign="top">
      <a href="https://github.com/Chocoyito01">
        <img src="https://avatars.githubusercontent.com/u/225608224?v=4&s=160" width="88" height="88" alt="Chocoyito01" /><br />
        <strong>Chocoyito01</strong>
      </a><br />
      <sub>Coco (<a href="https://github.com/Chocoyito1">Chocoyito1</a>)</sub><br /><br />
      <sub>Glint · Stella · CapriGPT-OLD-</sub>
    </td>
  </tr>
</table>

<p align="center">
  <sub>Also building with the crew: <a href="https://github.com/vaaeeee">vaaeeee</a> (Starlinked, BarbAI-3M4, FunctionPro) · <a href="https://github.com/LuaDev3">LuaDev3</a> (HTMLPlayground)</sub>
</p>

<p align="center">
  <sub>Upstream credits: CapriGPT-OLD- and Stella build on <a href="https://github.com/mochiiwuff">mochiiwuff</a>'s Capri base. Goosic includes early contributions from <a href="https://github.com/NUber-dev">NUber-dev</a>. Jarvis is forked from <a href="https://github.com/KenKaiii/Jarvis">KenKaiii/Jarvis</a>. tuf-f15-controls ports <a href="https://github.com/thanhnndev/ga403wm-hackintosh">thanhnndev/ga403wm-hackintosh</a>.</sub>
</p>

<br />

<p>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/apple/footer-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="../assets/apple/footer-light.svg" />
  <img src="../assets/apple/footer-light.svg" alt="AnalogicGoose. Friends making random things. Honk when it compiles." width="100%" />
</picture>
</p>
