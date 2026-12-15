#!/usr/bin/env python3
"""Dependency-free structural guard for the portfolio's static front door.

This intentionally does not infer deployed freshness, visual quality,
cross-repository promises, accessibility conformance, or release readiness.
"""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit
import sys
import json
import re

ROOT = Path(__file__).resolve().parents[1]


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.ids = set()
        self.fragments = []
        self.assets = []
        self.errors = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a:
            if a["id"] in self.ids:
                self.errors.append(f"duplicate element id: {a['id']}")
            self.ids.add(a["id"])
        if tag == "img":
            if not a.get("alt") and a.get("alt") != "":
                self.errors.append(f"image missing alt attribute: {a.get('src')}")
            if not a.get("src"):
                self.errors.append("image missing src")
            else:
                self.assets.append(a["src"])
        if tag == "a":
            href = a.get("href", "")
            if not href:
                self.errors.append("anchor has no href")
            elif href.startswith("#") and len(href) > 1:
                self.fragments.append(href[1:])
            else:
                self.assets.append(href)
        if tag in ("link", "script") and (a.get("href") or a.get("src")):
            self.assets.append(a.get("href") or a.get("src"))


def check():
    problems = []
    for rel in ("README.md", "README.zh-CN.md",
                "docs/PUBLIC-PRESENTATION.md",
                "docs/PUBLIC-PRESENTATION.zh-CN.md"):
        if not (ROOT / rel).is_file():
            problems.append(f"required entry point missing: {rel}")
    for rel in ("index.html", "books/index.html", "software/index.html", "articles/index.html"):
        if not (ROOT / rel).is_file():
            problems.append(f"missing page: {rel}")
            continue
        problems.extend(check_page(rel))
    for file, needle in (("README.md", "PUBLIC-PRESENTATION.md"),
                         ("README.zh-CN.md", "PUBLIC-PRESENTATION.zh-CN.md")):
        if needle not in (ROOT / file).read_text(encoding="utf-8"):
            problems.append(f"{file} does not link to the public presentation standard")
    if problems:
        for p in problems:
            print("ERROR:", p, file=sys.stderr)
        return 1
    print("OK: homepage, books, software and article fallback checked")
    print("NOTE: external links, rendered layout and deployed bytes still need manual review")
    return 0


def check_page(rel):
    problems = []
    html = (ROOT / rel).read_text(encoding="utf-8")
    page = Page()
    page.feed(html)
    page.close()
    problems.extend(page.errors)
    nav = re.search(r'<nav class="kit-nav-links"[^>]*>(.*?)</nav>', html, re.S)
    if rel != "index.html" and (not nav or any(f'href="{route}"' not in nav.group(1) for route in ("/software/", "/books/", "/articles/")) or 'href="/#wechat"' in nav.group(1)):
        problems.append("missing primary navigation routes")
    if "<html" not in html or not page.ids:
        problems.append("main page is missing expected semantic structure")
    for fragment in page.fragments:
        if unquote(fragment) not in page.ids:
            problems.append(f"unresolved in-page fragment: #{fragment}")
    for link in page.assets:
        parts = urlsplit(link)
        if parts.scheme or parts.netloc or link.startswith(("mailto:", "tel:", "data:", "/")):
            continue  # External live URLs need separate deployment/release validation.
        path = unquote(parts.path)
        if not path or path.startswith("#"):
            continue
        target = (ROOT / rel).parent.joinpath(path).resolve()
        if not target.is_relative_to(ROOT) or not target.is_file():
            problems.append(f"missing or unsafe local asset/link: {link}")
    match = re.search(r'<script type="application/json" id="kit-i18n">(.*?)</script>', html, re.S)
    if not match:
        problems.append("missing localization dictionary")
    else:
        try:
            dictionaries = json.loads(match.group(1))
            for key in set(re.findall(r'data-i18n="([^"]+)"', html)):
                for lang in ("zh", "en"):
                    if not dictionaries.get(lang, {}).get(key):
                        problems.append(f"missing {lang} translation: {key}")
        except (ValueError, AttributeError) as exc:
            problems.append(f"invalid localization dictionary: {exc}")
    if rel == "index.html":
        if nav:
            problems.append("homepage repeats destination navigation")
        if html.count('class="home-work"') != 2 or html.count('class="home-platform"') != 7:
            problems.append("homepage must have two work destinations and seven platform entries")
        if '/books/' not in page.assets:
            problems.append("homepage does not link to books catalog")
        for asset in ("assets/img/wechat-qr.jpg", "assets/img/wechat-channels-qr.webp"):
            if asset not in page.assets or not (ROOT / asset).is_file():
                problems.append(f"missing WeChat scan asset: {asset}")
        channels_qr = ROOT / "assets/img/wechat-channels-qr.webp"
        if channels_qr.is_file():
            header = channels_qr.read_bytes()[:12]
            if header[:4] != b"RIFF" or header[8:] != b"WEBP":
                problems.append("WeChat Channels image is not a WebP file")
        if "wechat" not in page.ids:
            problems.append("missing stable follow section anchor")
    elif rel == "books/index.html":
        if "/" not in page.assets:
            problems.append("books catalog has no homepage link")
        book_links = re.findall(r'<a href="([^"]+)" class="product-card"', html)
        if not book_links or len(book_links) != len(set(book_links)):
            problems.append("empty catalog or duplicate book links")
    if rel == "index.html":
        for href in ("/software/", "/articles/", "https://x.com/turlamai", "https://space.bilibili.com/18394970", "https://www.youtube.com/channel/UCTWl3VJcrcWV74DxSeQDCQg"):
            if href not in page.assets:
                problems.append(f"missing creator route: {href}")
    if rel == "software/index.html" and (not {"works", "oss"}.issubset(page.ids) or "/" not in page.assets):
        problems.append("software catalog missing sections or homepage route")
    return [f"{rel}: {p}" for p in problems]


if __name__ == "__main__":
    raise SystemExit(check())
