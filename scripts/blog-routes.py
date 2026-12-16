"""Map Postly's built-in blog subtree to the public /blog/ mount."""
from html import escape
from pathlib import Path
import re
import shutil
import sys
from urllib.parse import quote

root = Path(sys.argv[1])
legacy = Path(sys.argv[2])
origin = "https://jrtx.site"


def redirect(path, url):
    path.parent.mkdir(parents=True, exist_ok=True)
    target = escape(url, quote=True)
    path.write_text(
        '<!doctype html><meta charset="utf-8"><title>Blog</title>'
        f'<link rel="canonical" href="{origin}{target}">'
        f'<meta http-equiv="refresh" content="0;url={target}">'
        f'<a href="{target}">博客 / Blog</a>\n', encoding="utf-8")


def route(match):
    return match[1] + "/blog/" + (match[2] or "archive/")


# Postly always adds blog/ below the configured mount. Keep the archive
# distinct from the recent-posts page and flatten dated permalinks.
archive = root / "archive"
archive.mkdir()
nested = root / "blog"
(nested / "index.html").rename(archive / "index.html")
for child in nested.iterdir():
    dest = root / child.name
    if dest.exists() or not re.fullmatch(r"[0-9]{4}", child.name):
        raise ValueError(f"Unexpected Postly path: {child}")
    child.rename(dest)
nested.rmdir()

for path in root.rglob("index.html"):
    rel = path.relative_to(root)
    url = "/blog/" + quote(rel.as_posix().removesuffix("index.html"))
    html = path.read_text(encoding="utf-8")
    html = re.sub(r'((?:href|src)="(?:https://jrtx\.site)?)/blog/blog/([0-9]{4}/)?', route, html)
    html = html.replace("</head>", f'<link rel="canonical" href="{origin}{url}"></head>', 1)
    path.write_text(html, encoding="utf-8")
    old = {"index.html": "index.html", "archive/index.html": "blog/index.html"}.get(
        rel.as_posix(), "blog/" + rel.as_posix())
    redirect(legacy / old, url)

for name in ("feed.xml", "sitemap.xml"):
    path = root / name
    xml = path.read_text(encoding="utf-8")
    xml = re.sub(r"(<(?:link|guid|loc)>https://jrtx\.site)/blog/blog/([0-9]{4}/)?", route, xml)
    path.write_text(xml, encoding="utf-8")
    shutil.copyfile(path, legacy / name)
for name in ("assets", "static"):
    if (root / name).is_dir():
        shutil.copytree(root / name, legacy / name)
