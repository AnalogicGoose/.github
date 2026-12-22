<div align="center">

<a href="#flagship">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="../assets/apple/hero-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="../assets/apple/hero-light.svg" />
    <img src="../assets/apple/hero-light.svg" alt="AnalogicGoose. Friends building random software, together. Apps. AI. Shaders. Games." width="100%" />
  </picture>
</a>

<p>
  <a href="https://github.com/AnalogicGoose/GoosicReborn/releases/latest"><img src="https://img.shields.io/github/v/release/AnalogicGoose/GoosicReborn?style=flat&label=GoosicReborn&labelColor=1D1D1F&color=0071E3" alt="GoosicReborn latest release" /></a>
  <a href="https://github.com/AnalogicGoose/SparkGlass/releases/latest"><img src="https://img.shields.io/github/v/release/AnalogicGoose/SparkGlass?style=flat&label=SparkGlass&labelColor=1D1D1F&color=0071E3" alt="SparkGlass latest release" /></a>
</p>

<p>
  <a href="#who-we-are">Who we are</a>&nbsp;&nbsp;·&nbsp;&nbsp;<a href="#flagship">Flagship</a>&nbsp;&nbsp;·&nbsp;&nbsp;<a href="#lineup">Lineup</a>&nbsp;&nbsp;·&nbsp;&nbsp;<a href="#side-quests">Side quests</a>&nbsp;&nbsp;·&nbsp;&nbsp;<a href="#toolkit">Toolkit</a>&nbsp;&nbsp;·&nbsp;&nbsp;<a href="#flock">The flock</a>
</p>

</div>

<br />

<a id="who-we-are"></a>
<p>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/apple/section-who-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="../assets/apple/section-who-light.svg" />
  <img src="../assets/apple/section-who-light.svg" alt="Who we are. Friends, not a studio." width="100%" />
</picture>
</p>

**AnalogicGoose** isn't a company or a product studio. We're a group of friends who build random projects just to see what we can make work. One month that's a native music player with a Rust audio core. The next, it's an animated AI companion, a GPU Liquid Glass engine, a Linux control app for ASUS laptops, or a game prototype.

We've also spent plenty of time in **UEFN**, **Unreal Engine** and **Roblox Studio**. Most of those experiments never went public, but they shaped how we think about tools, shaders and worlds. *(And yes, we're also the fictional OS vendor behind **AG Linux** in `ag-blackout`.)*

<br />

<a id="flagship"></a>
<p>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/apple/section-flagship-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="../assets/apple/section-flagship-light.svg" />
  <img src="../assets/apple/section-flagship-light.svg" alt="The flagship. Our main release, out in the wild." width="100%" />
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

<a href="https://github.com/AnalogicGoose/GoosicReborn">Learn more ›</a>&nbsp;&nbsp;&nbsp;&nbsp;<a href="https://github.com/AnalogicGoose/GoosicReborn/releases/latest">Download ›</a>

<br />

<a href="https://github.com/AnalogicGoose/GoosicReborn"><img src="../assets/projects/goosic-macos-player.jpg" alt="GoosicReborn full player with synchronized lyrics on macOS" width="100%" /></a>

<p>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/apple/spec-goosic-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="../assets/apple/spec-goosic-light.svg" />
  <img src="../assets/apple/spec-goosic-light.svg" alt="macOS: SwiftUI and AppKit, universal build, macOS 14+. Windows: WinUI 3 and C#, installer and portable ZIP. Linux: GTK 4, Rust and SparkGlass, experimental Flatpak." width="100%" />
</picture>
</p>

</div>

GoosicReborn plays YouTube Music with a shared Rust playback service, synchronised lyrics and system media controls. The builds above use platform-specific interfaces. A new GPUI interface is in development for all three desktops.

[Licensing](https://github.com/AnalogicGoose/GoosicReborn#licensing) · GPL-3.0 for the combined application, MIT for the original Rust workspace.

<br />

<a id="lineup"></a>
<p>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/apple/section-lineup-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="../assets/apple/section-lineup-light.svg" />
  <img src="../assets/apple/section-lineup-light.svg" alt="Also in the lineup. The engine and the companion." width="100%" />
</picture>
</p>

<div align="center">

<a href="https://github.com/AnalogicGoose/SparkGlass">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="../assets/apple/product-sparkglass-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="../assets/apple/product-sparkglass-light.svg" />
    <img src="../assets/apple/product-sparkglass-light.svg" alt="SparkGlass. Liquid Glass, rendered on the GPU. In Rust." width="100%" />
  </picture>
</a>

<a href="https://github.com/AnalogicGoose/SparkGlass">Learn more ›</a>&nbsp;&nbsp;&nbsp;&nbsp;<a href="https://github.com/AnalogicGoose/SparkGlass/releases/latest">Download ›</a>

<br />

<a href="https://github.com/AnalogicGoose/SparkGlass"><img src="../assets/projects/sparkglass-showcase.jpg" alt="SparkGlass frosted panel and refractive pill over photography" width="100%" /></a>

</div>

SparkGlass draws frosted sidebars, clear controls and floating players over an app’s own content. The [wgpu renderer in development](https://github.com/AnalogicGoose/SparkGlass/tree/develop) brings Goosic’s light and dark tint controls to Direct3D 12, Vulkan and Metal. [MIT](https://github.com/AnalogicGoose/SparkGlass/blob/main/LICENSE).

<br />

<div align="center">

<a href="https://github.com/AnalogicGoose/Stella">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="../assets/apple/product-stella-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="../assets/apple/product-stella-light.svg" />
    <img src="../assets/apple/product-stella-light.svg" alt="Stella. Most assistants wait in a tab. Stella lives on your desktop." width="100%" />
  </picture>
</a>

<a href="https://github.com/AnalogicGoose/Stella">Learn more ›</a>

<br />

<a href="https://github.com/AnalogicGoose/Stella"><img src="../assets/projects/stella-states.png" alt="Stella animated states: idle, listening, thinking, speaking" width="100%" /></a>

</div>

An animated original character for Windows, with `"Hey Stella"` wake-word voice chat, local transcription, opt-in memory and PC helpers. Built with Electron, JavaScript and Python.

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
<summary><strong>The archive.</strong> Forks, predecessors and lab experiments (10 more public repositories).</summary>

<br />

| Repository | What it is | Stack | Notes |
| :--- | :--- | :--- | :--- |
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
  <img src="../assets/apple/toolkit-light.svg" alt="Native apps and systems: Rust, SwiftUI and AppKit, WinUI 3 and C#, GTK 4, GPUI, wgpu and GLSL. Desktop AI and tooling: Electron, JavaScript, Python, multi-OS CI. Games and worlds: UEFN, Unreal Engine, Roblox Studio, Godot 4." width="100%" />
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
      <sub>SparkGlass · GoosicReborn · tuf-controls · ag-blackout · BarbAI · Godot side quests</sub>
    </td>
    <td align="center" width="33%" valign="top">
      <a href="https://github.com/Chocoyito01">
        <img src="https://avatars.githubusercontent.com/u/225608224?v=4&s=160" width="88" height="88" alt="Chocoyito01" /><br />
        <strong>Chocoyito01</strong>
      </a><br />
      <sub>Coco (<a href="https://github.com/Chocoyito1">Chocoyito1</a>)</sub><br /><br />
      <sub>Stella · CapriGPT-OLD-</sub>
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
