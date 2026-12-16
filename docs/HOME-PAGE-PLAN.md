# Portfolio and product front doors / 主站与产品主页规划

Status: implementation brief, 2026-10-23. Preserve the static, bilingual,
self-hosted-font architecture. Implement separately from active product work.

## jrtx.site information architecture

Owner direction, 2026-12-15: jrtx.site is the personal brand homepage, not a product storefront or an aggregated feed. A first-time visitor should understand who the author is, what he makes, and where he publishes. Use one editorial reading column, a short truthful author introduction, two work destinations (software including libraries, and books), and a single platform list (personal blog, X, Bilibili, YouTube, GitHub, WeChat official account and Channels). The blog is a first-party platform at /blog/ (migrated from /articles/ on 2026-12-16, with legacy article redirects and feed compatibility), not a third work catalog. QR codes expand on demand; retain the confirmed account names, existing QR assets and stable historical URLs/anchors. Do not duplicate homepage destinations in its header or footer. Catalog pages own the full inventories, and product pages own current availability. The generated blog links home and to its own archive and RSS, not back to the homepage's platform section. Preserve bilingual copy, theme switching, legal notices and self-hosted styling. This supersedes earlier homepage hierarchy and product-feature proposals; product-specific landing-page standards below remain in force.

## Customer information versus maintainer decisions

The /software/ catalog is the user-facing directory of the product family; jrtx.site is the personal introduction and entry point. Its navigation and footer must not link to PORTFOLIO, draft PRICING policies, agent handoffs or internal implementation plans. Keep those discoverable through the repository's maintainer map and AGENTS. A public repository does not make every document a customer journey.

The software catalog answers what a product does, who it serves, what is available and where to try it. Each product site owns the actual public offer: price, included rights, trial, renewal/cancellation and support when ready for sale. Before then, state current free/development availability and honest maturity. Do not add a portfolio-wide pricing center while product offers remain hypotheses. A public roadmap is optional and explains user outcomes rather than internal tasks.

## Product page template

1. Hero: audience + job + outcome, real screenshot, platform/maturity line,
   primary download/try CTA and secondary documentation/demo.
2. Three short task stories with real inputs/results; show the core workflow.
3. Platform and installation matrix: OS minimums, architecture, update behavior,
   first-launch trust status, current verified release link.
4. Privacy and AI: local data, what is transmitted, BYOK versus hosted, provider
   choice, key storage and estimated usage controls.
5. Commercial model: available Free/Pro differences, license/source link,
   trial/update-window/renewal/refund/support terms when actually offered.
   Before sales begin use current free availability and an honest roadmap;
   no numeric teaser prices or dead Buy buttons.
6. Trust footer: changelog, user guide, feedback, private security route,
   backup/export help and source/license as applicable.

Do not promise a support SLA without operational capacity. Do not copy
competitor claims, old stack descriptions, platform counts or feature lists
from previous rewrites. Every material claim has a source file/release/test
owner and last-checked SHA in the implementation issue.

## Visual and interaction rules

Retain the warm editorial identity and generous spacing. Use a strong type
hierarchy, concise labels, restrained motion and product-specific imagery.
Reduce dense paragraphs in cards. Support light/dark mode, visible keyboard
focus, semantic headings, meaningful image text, reduced motion, long Chinese
and English labels, 320/375/768/1440 px widths and 200% zoom. No external fonts,
analytics SDK, carousel, fake testimonial, fake usage counter or new framework
is needed. The maintainer documents are not navigation for ordinary customers.

## Release and verification

Compare four surfaces: main-site card, product page, product README and GitHub
About; current public release is the evidence anchor. Check both languages,
all CTA targets, asset/OS mapping, empty/latest-release failure, HTML balance,
keyboard navigation, overflow and image loading. Review representative mobile
and desktop screenshots, including dark mode. A successful Pages deployment
does not prove the content is correct; compare deployed HTML to the intended
source SHA. Preserve the last deployed commit for rollback.

First fix the observed gPTP Studio old GTK/WebView claims and source/license
wording conflicts. Then ship the main-site hierarchy,
then the commercial/consumer canary product pages, then the remaining catalog.
Keepsake and Moonbeam were confirmed deleted by the owner; Payback
was delisted and its repository deleted by owner decision on 2026-11-23. Remove their
remaining cards, progress CTAs, navigation and bilingual text from the main
site and current product catalog. Do not retain them as upcoming products or
create source-recovery work for them.
