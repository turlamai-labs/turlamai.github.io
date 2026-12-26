# TurLamAI

**TurLamAI · 图兰智** — [jrtx.site](https://jrtx.site) is the author's personal website, with software and books as works and the blog alongside other publishing platforms. Build useful software; explain complex technology clearly.

[Software and libraries](https://jrtx.site/software/) · [Books](https://jrtx.site/books/) · [Personal blog](https://jrtx.site/blog/)

**English** · [中文](README.zh-CN.md)

---

## Product directory

Most applications remain development previews. Each page and paired user guide describes actual releases, installation, data and support.

| Product | Purpose |
|---|---|
| [Taskly](https://taskly.jrtx.site/) | A local task manager for lists, quick capture and scheduled reminders. |
| [Fulcrum](https://fulcrum.jrtx.site/) | Launch apps, search and use keyboard tools from one native command window. |
| [Booklight](https://booklight.jrtx.site/) | Read PDF and EPUB files, annotate them and optionally ask your own AI provider about a document. |
| [gPTP Studio](https://gptp-studio.jrtx.site/) | Inspect and debug gPTP / IEEE 802.1AS behavior on a Linux workstation. |
| [Autarx](https://autarx.jrtx.site/) | Inspect, compare and trace AUTOSAR delivery data before making a reviewed change. |
| [Crucible](https://crucible.jrtx.site/) | Validate declarative ECU flash plans with a deterministic engine, CLI/MCP and native desktop hosts. |
| [Vernier](https://vernier.jrtx.site/) | Calibrate an ECU over XCP from its A2L description: change values on a working page, stream measurements, check and burn to flash. |
| [Chassis](https://chassis.jrtx.site/) | Open source automotive base software stack for MCUs in C99: CAN, LIN, Ethernet, diagnostics, memory, cybersecurity and secure flashing. |
| [Powertrain](https://powertrain.jrtx.site/) | Open source automotive base software stack for SoCs in C: execution management, SOME/IP, IPC, persistency, diagnostics, cybersecurity and OTA. |
| [Casting](https://casting.jrtx.site/) | Validate one textual ECU configuration and generate readable C configuration files for Chassis, from the CLI, Racket or MCP. |
| [Dispatch](https://dispatch.jrtx.site/) | Roll out signed software packages batch by batch and proxy SOVD remote diagnostics from one automotive backend. |
| [Machining](https://machining.jrtx.site/) | Validate one application configuration and generate the C configuration files and service interface code of Powertrain, and sign packages for Dispatch. |
| [Netsmith](https://netsmith.jrtx.site/) | Debug the device at the other end of a network cable: TFTP / FTP file servers, TCP / UDP endpoints, interface and port lookups, port scanning and capture; port scanning works today. |
| [Iris](https://iris.jrtx.site/) | Screen capture for people and agents: list monitors and windows, capture a window, monitor, region or the whole desktop as a PNG with exact geometry; Windows works today. |
| [HackDigest](https://hackdigest.jrtx.site/) | Read Hacker News with on-demand title translation, article digests and thread summaries. |
| [Amber](https://amber.jrtx.site/) | Archive of classic blogs and essays; the first collection is the historical archive of Wang Yin's blog. |
| [Jig](https://jig.jrtx.site/) | Drive Code Composer Studio, IAR and Keil through one operation table: build, flash, attach and read memory from the CLI or MCP. |
| [Canal](https://canal.jrtx.site/) | Observe and simulate a CAN bus: trace, signals, adapters and restbus stimulation in one workbench. |
| [Troupe](https://troupe.jrtx.site/) | A self-hosted team of long-lived AI agents that keep working on schedules and hand work to each other. |
| [Burin](https://burin.jrtx.site/) | A cross-platform, extensible text editor with a Racket core and Racket extensions. |
| [Publy](https://publy.jrtx.site/) | Turn Markdown into WeChat article drafts and image-post cards, with local preview and a self-hosted delivery server. |
| [PodLens](https://podlens.jrtx.site/) | Listen to podcasts and optionally create sentence-aligned transcripts, translations and summaries with your own model key. |
| [MoveBit](https://movebit.jrtx.site/) | Configure work-break and water reminders with local activity history. |
| [Patchbay](https://patchbay.jrtx.site/) | Connect to hosts over SSH in a real terminal, with an AI assistant that drafts commands and explains output using your own model key. |
| [Threadly](https://threadly.jrtx.site/) | Read and search the Racket community forum in a native desktop window. |
| [SyncPilot](https://syncpilot.jrtx.site/) | Manage the official Resilio Sync daemon from a Linux desktop window. |
| [Bitsmith](https://bitsmith.jrtx.site/) | Prototype workbench for inspecting and safely editing HEX, S19 and BIN firmware images; no production installer. |
| [FileBoundary](https://fileboundary.jrtx.site/) | Get back files locked by enterprise transparent encryption: see which files are encrypted, decrypt them offline with your own key material, and check each one against the original; Windows, no installer yet. |

[Books](https://jrtx.site/books/) — the complete catalog of Chinese technical books, including published works and works in progress.

[About and privacy](docs/ABOUT.md). Chinese books and third-party archives retain the original content language.

## Features

- **Bilingual** — full Chinese / English toggle with automatic browser-language detection
- **Light & dark themes** — follows the system preference, manually switchable, remembered across visits
- **Outcome-first catalog** — products by everyday tasks, reading, engineering and community; writing and developer libraries have separate sections
- **Shared design tokens** — consistent typography, spacing, and light/dark contrast without third-party styling services
- **Zero dependencies** — hand-written HTML/CSS with a small vanilla-JS i18n layer; no build step
- **Responsive** — lays out cleanly from desktop down to mobile

## Tech Stack

| Layer | Choice |
|-------|--------|
| Markup | Hand-written HTML5 |
| Styling | Plain CSS with custom properties (light / dark themes) |
| Scripting | Vanilla JS — i18n, theme toggle, localStorage persistence |
| Typography | Self-hosted variable font (Inter) — no Google Fonts |
| Hosting | GitHub Pages + custom domain (`jrtx.site`) |

## Quick Start

### 1. Clone

```bash
git clone https://github.com/turlamai-labs/turlamai.github.io.git
cd turlamai.github.io
```

### 2. Run

There is no build step or dependency installation. Open `index.html` directly, or serve the directory using Python:

```bash
python -m http.server 8000
```

Then open http://localhost:8000.

## Project Structure

```
turlamai.github.io/
├── index.html              Homepage — markup, inline i18n strings, theme & language logic
├── CNAME                   Custom domain (jrtx.site) for GitHub Pages
├── README.md               English readme (this file)
├── README.zh-CN.md         Chinese readme
└── assets/
    ├── css/
    │   └── main.css        Design system: tokens, layout, components, themes
    └── img/
        └── wechat-qr.jpg   WeChat official-account QR (shown to zh visitors)
```

## Custom Domain

`CNAME` points GitHub Pages at `jrtx.site`. At your DNS provider, add A records pointing to the GitHub Pages IPs:

```
185.199.108.153
185.199.109.153
185.199.110.153
185.199.111.153
```

## Maintainer map

Product investment and commercial categories live in [PORTFOLIO.md](PORTFOLIO.md). The [delivery standard](docs/PRODUCT-STANDARD.md) and [homepage brief](docs/HOME-PAGE-PLAN.md) route architecture and product work to its owning repository.

Publisher accounts, deferred purchase timing, signing boundaries and every product's initial channel candidate: [distribution policy](docs/DISTRIBUTION.md) · [中文规范](docs/DISTRIBUTION.zh-CN.md). These are maintainer decisions, not a claim of Store availability or verified production signatures.

Documentation languages: [English policy](docs/DOCUMENTATION-LANGUAGES.md) · [中文规范](docs/DOCUMENTATION-LANGUAGES.zh-CN.md). Portfolio: [English](PORTFOLIO.md) · [简体中文](PORTFOLIO.zh-CN.md).


## Public presentation and screenshot freshness

Our [public presentation standard](docs/PUBLIC-PRESENTATION.md) explains how to keep product pages, bilingual READMEs, user guides and release claims aligned without screenshot-only tutorials. It also defines screenshot provenance and the release-bound documentation review. [中文规范](docs/PUBLIC-PRESENTATION.zh-CN.md). Progress: [portfolio documentation issue #5](https://github.com/turlamai-labs/turlamai.github.io/issues/5). This is a standard, not a claim that all sites have passed it.

Racket packages have a separate [package README / Scribble / tests standard](docs/RACKET-PACKAGE-STANDARD.md) ([简体中文](docs/RACKET-PACKAGE-STANDARD.zh-CN.md)) and [tracking issue #7](https://github.com/turlamai-labs/turlamai.github.io/issues/7). Libraries do **not** need customer-facing product homepages.
