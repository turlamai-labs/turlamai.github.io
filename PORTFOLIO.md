# TurLamAI product portfolio — delivery before monetization

**English** · [简体中文](PORTFOLIO.zh-CN.md)

**Decision revision: 2026-11-25-portfolio-revision.** Amends the 2026-11-23-payback-delist decision: MoveBit stays in commercialization with its narrowed macOS + Windows scope; Taskly, Booklight and PodLens re-line from rivet to glaze; Fulcrum stays quality-first as the three-platform flagship.

**Decision revision: 2026-12-02-fileboundary-internal.** Amends the current rule: FileBoundary joins the portfolio as an internal-only product — owner-use Windows security research tooling (transparent file-encryption resilience: inventory, verified offline recovery, adversarial research). Not sold, not publicly distributed, no commercial workstream; its keys and update channel are managed in the family vault like every other product.

**Decision revision: 2026-12-02-pitboard-paid-journal.** Amends the current rule: Pitboard moves from the free community tools group to Publishing as a hosted paid weekly journal (¥199/year, single SKU, one-time Alipay Vibe Pay web collection, manual renewal). Authorized by the repo's [`2026-12-paid-journal-1`](https://github.com/turlamai-labs/pitboard/blob/main/AGENTS.md) decision, which supersedes its 2026-10 free-reading authorization; the repo's ROADMAP owns the launch gates.

**Decision revision: 2026-12-25-burin-portfolio.** Amends the product table: Burin joins the portfolio as a quality-first developer tool in a new Developer tools group. It is a cross-platform, extensible text editor with a Racket core on the Glaze line, learning from Emacs and Vim without their baggage. It is in the spike stage (keystroke latency verification, [burin#1](https://github.com/turlamai-labs/burin/issues/1)), has no release yet and no commercialization workstream; it follows the same product pipeline as every other product.

**Decision revision: 2026-12-25-fileboundary-product.** Reverses `2026-12-02-fileboundary-internal`: FileBoundary leaves Internal tools and ships like every other product. It is the Windows tool that restores files locked by enterprise transparent-encryption DLP (minifilter drivers) — identify what is encrypted, decrypt offline with key material the user already holds, verify each restored file against the original. Free for personal use on machines the user owns; no commercialization workstream. The repo's research invariants still hold, but they now scope research material (real samples, key material, recovered output, bypass tooling), not the product itself. It has an installer: an MSI and a portable zip ship on GitHub Releases with every tagged release (v0.8.9 is the current line, checksums in `SHA256SUMS.txt`; the MSI carries no Authenticode signature yet, so SmartScreen warns on first run), while the CLI runs from source; the product README owns maturity and the portal card carries a download CTA.

**Decision revision: 2026-12-25-lemma-portfolio.** Amends the product table and the shared libraries list: Lemma joins the portfolio as a quality-first library — algorithms and data structures in idiomatic Racket, where every public function carries a contract, a written invariant, a stated cost and executed examples, and property tests check the invariant. It is a product in its own right rather than a teaching repository: the positioning decision is to exceed the reference that motivated it (TheAlgorithms/C, which the README names) on documentation and API quality instead of algorithm count, and never to translate its GPL-3.0 code. Lemma is in the preview stage, is distributed only through the Racket package catalog, has no release yet and no commercialization workstream; it follows the same product pipeline as every other product.

**Decision revision: 2026-12-25-troupe-homepages.** Amends the product table: Troupe joins the portfolio as a quality-first developer tool — a self-hosted team of long-lived AI agents (Racket Core, Glaze desktop shell, browser, CLI and MCP); project skeleton, no release yet, no commercialization workstream. Troupe, Jig and Burin get their `jrtx.site` homepages, portal cards and family.json entries (they had been registered without a site). Libraries do not get homepages: their documentation lives in the repository (bilingual README and package docs), and the portal lists them with GitHub links. Libraries that already have a homepage keep it; new ones do not create one.

**Decision revision: 2026-12-25-automotive-stack-products.** Amends the product table and the homepage rule: Chassis, Powertrain, Casting and Dispatch join the Automotive group as open-source products under Apache-2.0, moved to `turlamai-labs` and made public by owner decision. Chassis is the MCU base software stack (C99) and Powertrain its SoC counterpart (C); Casting configures Chassis and Dispatch is the OTA and remote-diagnostics backend (both Racket). All four are in stage 1 with host tests only and no commercialization workstream; their value is production use and feedback. They are an explicit exception to "libraries do not get a homepage": each has a `jrtx.site` homepage, a portal card and a family.json entry.

**Decision revision: 2026-12-26-machining-portfolio.** Amends the previous entry: Machining joins the same group on the same terms — moved to `turlamai-labs`, public under Apache-2.0, with a homepage, a portal card and a family.json entry. It is the configuration and interface code generator of Powertrain (Racket) and signs the packages Dispatch distributes; it is in stage 3 with host tests only and no commercialization workstream.

## Current rule

**Publy, MoveBit and Pitboard are the products with active commercialization workstreams** (Pitboard added 2026-12-02). Each validates a distinct commercial path; Publy and MoveBit ship no purchase flow until their own PRICING decisions land, while Pitboard's offer is already authorized by its repo decision:

- **Publy** — hosted publishing service; its pricing gates are already defined.
- **MoveBit** — desktop commercial product; validates the macOS desktop payment flow first.
- **Pitboard** — hosted paid weekly journal; ¥199/year, single SKU, one-time Alipay Vibe Pay web collection with manual renewal (repo decision [`2026-12-paid-journal-1`](https://github.com/turlamai-labs/pitboard/blob/main/AGENTS.md)).

Every other product is in quality-first development: no purchase prompts, checkout, trial expiry, paid feature restrictions, subscriptions, monetization tasks or app-level Permit/Commerce integrations. Do not plan a future paid tier as part of a current feature or release task. Improve a real user journey and verify installation, recovery, privacy and accessibility first.

This is **not** a promise that every future edition will be free forever. Any future monetization beyond Publy, MoveBit and Pitboard needs a new explicit owner decision after the product is useful and tested. No previous target price or entitlement policy remains approved. Do not present historical prices as offers.

**Legal boundary:** This decision does not retroactively change any repository's `LICENSE`, BUSL terms or previously granted source rights. Update-signing, release authenticity, publisher accounts and user-provided AI API keys are security/distribution concerns, not commercial entitlements. Do not remove those safeguards.

## Products and publication status

| Group | Products | Current scope |
| --- | --- | --- |
| Everyday tools | Taskly, Fulcrum, MoveBit, Patchbay, Netsmith, Iris, FileBoundary | Product polish and verified desktop workflows; MoveBit is entering commercialization with a narrowed platform scope — see the shipped changes below |
| Developer tools | Troupe, Burin, Lemma | Troupe: self-hosted team of long-lived AI agents on one Racket Core (desktop, browser, CLI, MCP); project skeleton, no release yet, no commercialization. Burin: cross-platform extensible editor with a Racket core (Glaze line); spike stage, no release yet, no commercialization. Lemma: algorithms library in idiomatic Racket; preview stage, published to the Racket package catalog, no commercialization |
| Reading | Booklight, PodLens, HackDigest, **Amber** | Reading/listening quality, BYOK privacy and recovery; no hosted paid Pro plans. Amber: an archive of classic blogs and essays, first collection is the frozen yinwang.org snapshot |
| Automotive | Autarx, Crucible, Vernier, Jig, gPTP Studio, Bitsmith, Canal, Chassis, Powertrain, Casting, Dispatch, Machining | Semantic correctness, device/hardware evidence and secure engineering tools; no commercial licensing. Chassis, Powertrain, Casting, Dispatch and Machining are the open-source vehicle software stack (MCU, SoC, configuration, update backend) under Apache-2.0 |
| Community and free tools | Threadly, SyncPilot | Free community tools, accurately labeled; no paywalls |
| Publishing | **Publy**, **Pitboard** | Active commercial exceptions: Publy under its PRICING decision's gates and open work; Pitboard as the paid automotive weekly journal under repo decision `2026-12-paid-journal-1` |
| Books | Racket Programming, Fundamentals, Schematics, Mechanical Design, UI Fundamentals, Motors | Free online books built with Folio; writing follows the book pipeline; publication and attribution, not products to paywall |

Bitsmith is **an early-stage product in direct development**, not a verified packaged installer. Canal's **P1 observe loop and P2 simulate core are delivered and measured** — the virtual-bus engine, DBC full chain, the four-view workbench (trace/signals/adapters/simulate), record/replay, the headless CLI, the SocketCAN leg (real vcan kernel legs in CI) and restbus mute control with the stimulus write path all carry measured evidence (real-window acceptance at 8k msg/s); no installers yet, with diagnostics next. Vernier's **P0 calibration loop is delivered and measured** — A2L parsing, the XCP codec and master, a virtual ECU with working/reference/flash pages and DAQ, the workbench first screen, the real-WebView acceptance script and the CLI/MCP agent faces; no real-ECU transport and no installer yet. Netsmith is a **project skeleton with its first use case delivered** — the engine's use-case table, the TCP port-scan use case with its CLI face and contract tests on three platforms; file servers, endpoints, host network tools and capture are planned, with no installer. Iris is a **development preview** — one screen-capture engine (monitors, windows, region or desktop PNG with exact geometry) behind a CLI and an MCP server, working on Windows with a first desktop host; macOS is planned and there is no installer. FileBoundary is a **development preview** — one Racket engine behind read-only encrypted-file inventory, keyed offline decryption and byte-level verification, called by a Windows desktop host and a CLI run from source; the desktop host ships as an MSI plus a portable zip, the CLI has no packaging of its own yet. Never use a "Download" CTA for a product without a real tested artifact. Each product owns its accurate maturity, platform, privacy, feedback and release details; the portal is an index, not runtime acceptance evidence.

## Platform and line changes — shipped (2026-11-19 decision, landed 2026-11-23)

- **MoveBit** narrowed to macOS + Windows (Linux dropped, [movebit#169](https://github.com/turlamai-labs/movebit/issues/169)) and entered commercialization as the desktop commercial product, validating the macOS payment flow first (its own PRICING decision pending). Reset release `v0.1.0` ships macOS arm64/x64 + Windows x64 artifacts only; the portal card now claims macOS + Windows.
- **Fulcrum** stays quality-first on all three desktop platforms (macOS / Windows / Linux) — the family's only product supporting all three simultaneously, and that breadth is its identity. Reaching a stable three-platform experience remains its open challenge.
- **Taskly / Booklight / PodLens** re-lined from rivet to glaze: engines, schemas and data formats survived; the UI is a single web implementation on the glaze carrier ([taskly#141](https://github.com/turlamai-labs/taskly/issues/141), [booklight#75](https://github.com/turlamai-labs/booklight/issues/75), [podlens#63](https://github.com/turlamai-labs/podlens/issues/63)). Each shipped its version reset: Taskly `v0.1.0`, Booklight `v0.1.0`, PodLens `v0.1.1` — all three with macOS arm64/x64, Windows x64 and Linux x64/arm64 artifacts and a signed update feed.
- Portal platform claims and Download CTAs were updated only after each reset release actually published (the "no Download CTA without a real tested artifact" rule held throughout). The portal cards now label Taskly / Booklight / PodLens as Glaze and MoveBit as macOS + Windows.

Amber (formerly InkVault / yinwang-archive) returned to the active portfolio by owner decision on 2026-12-25 as an archive of classic blogs and essays. The Wang Yin collection stays frozen (no crawl); its materials are kept subject to copyright and correction/removal requests. New collections need an owner-confirmed source and rights note before anything is collected.

## Shared libraries

Rivet, Glaze, Keel, Loom, Folio and the protocol/tool libraries remain infrastructure. Lemma is a standalone MIT library that depends on none of them and is consumed by none of them. Permit and Commerce remain valid general-purpose libraries and may support Publy and Pitboard; halt product-family licensing rollouts to other apps. Preserve the libraries' licenses, security fixtures, cryptographic verification and compatibility tests. Do not delete legitimate Publy dependencies or confuse source licensing with commercial access gates.

**Homepages:** every product and every book has a `<name>.jrtx.site` homepage, a family.json entry, a DNS record and a portal card; the nightly check reports any product that lacks one. Libraries do not get a homepage — their documentation is the bilingual README and the package docs in the repository, and the portal's library section links to GitHub. Existing library homepages (Rivet, Glaze, Keel, Loom, Permit, Commerce, Folio, Lemma, Crucible, Autarx, gPTP Studio) are kept; a library only gets a homepage when it becomes a product with its own decision entry above.

## Delivery gates across all products

1. **First success:** documented user task completed without speculative functionality.
2. **Product quality:** keyboard/accessibility, interaction consistency, errors and cancellation across claimed platforms.
3. **Trust:** local data location, backup/restore, API-key security, privacy, no unrequested telemetry.
4. **Distribution:** exact published artifacts, clean install, signed/update verification and rollback/recovery evidence.
5. **Public presence:** matching English/Chinese README, accurate landing page and jrtx.site entry; avoid stale screenshots, dead links and sales copy.

See the [product delivery standard](docs/PRODUCT-STANDARD.md), [public presentation standard](docs/PUBLIC-PRESENTATION.md), and [site catalog](README.md). Product implementation details and test evidence stay in their repositories. This policy does not imply the listed work is already complete.

## How to apply this decision

- Close monetization-only issues on non-commercial products (anything outside Publy, MoveBit, Pitboard) as **not planned**, leaving the issue history auditable.
- Rescope mixed quality/monetization issues to the quality work instead of discarding valuable engineering tasks.
- Remove stale customer-facing pricing and purchase copy in non-commercial READMEs and sites (anything outside Publy, MoveBit, Pitboard). Do not claim a paid tier is about to launch.
- Do not delete security signing, existing source license conditions, or the shared libraries Publy uses.
- Keep Publy billing and commercial readiness under [Publy's own decision](https://github.com/turlamai-labs/publy/blob/main/PRICING.md).

