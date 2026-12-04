#!/usr/bin/env python3
"""Assemble the static site.

Each page body lives in src/pages/<name>.html and starts with one meta comment:

    <!--meta {"title": "...", "description": "...", "nav": "services", "css": "pages/x.css"} -->

The script wraps the body with the shared <head>, header and footer and writes
<name>.html to the project root. Run:  python3 build.py
"""
import html
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent
SRC = ROOT / "src"
HEADER = (SRC / "partials" / "header.html").read_text(encoding="utf-8")
FOOTER = (SRC / "partials" / "footer.html").read_text(encoding="utf-8")
HERO_RE = re.compile(r'\s*(<!--.*?-->\s*)*<section[^>]*>\s*<div class="panel panel--dark', re.S)
META_RE = re.compile(r"^\s*<!--meta\s+(\{.*?\})\s*-->\s*", re.S)

HEAD = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{description}">
<meta name="theme-color" content="#f5f7f7">
<link rel="icon" href="assets/5b6bd.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Geist:wght@400;500;600;700&family=Geist+Mono:wght@400;500&display=swap">
<link rel="stylesheet" href="css/site.css">{page_css}
<script>(function(d){{d.classList.add("js");if(!matchMedia("(prefers-reduced-motion: reduce)").matches){{d.classList.add("motion");setTimeout(function(){{if(!window.NRS_MOTION)d.classList.remove("motion")}},2500)}}}})(document.documentElement)</script>
<script src="js/vendor/gsap.min.js" defer></script>
<script src="js/vendor/ScrollTrigger.min.js" defer></script>
<script src="js/vendor/SplitText.min.js" defer></script>
<script src="js/site.js" defer></script>
</head>
<body{body_attr}>
"""


def mark_current(header: str, name: str, nav: str) -> str:
    out = header
    # aria-current on every link to this page (menus and mobile nav)
    out = out.replace(f'href="{name}.html"', f'href="{name}.html" aria-current="page"')
    if nav:
        out = out.replace(f'class="nav__item" data-menu data-nav="{nav}"',
                          f'class="nav__item is-current" data-menu data-nav="{nav}"')
        out = out.replace(f'class="nav__item" data-nav="{nav}"',
                          f'class="nav__item is-current" data-nav="{nav}"')
    return out


def build() -> list:
    built = []
    for src in sorted((SRC / "pages").glob("*.html")):
        text = src.read_text(encoding="utf-8")
        m = META_RE.match(text)
        if not m:
            raise SystemExit(f"{src.name}: missing <!--meta {{...}} --> header")
        meta = json.loads(m.group(1))
        body = text[m.end():].strip("\n")
        name = src.stem
        page_css = ""
        for css in ([meta["css"]] if isinstance(meta.get("css"), str) else meta.get("css", [])):
            page_css += f'\n<link rel="stylesheet" href="css/{css}">'
        classes = [meta["bodyClass"]] if meta.get("bodyClass") else []
        # Pages that open with a dark banner: the banner runs up behind the menu
        if HERO_RE.match(body):
            classes.append("has-hero")
        body_attr = f' class="{" ".join(classes)}"' if classes else ""
        doc = HEAD.format(
            title=html.escape(meta["title"]),
            description=html.escape(meta.get("description", "")),
            page_css=page_css,
            body_attr=body_attr,
        )
        doc += mark_current(HEADER, name, meta.get("nav", ""))
        doc += '\n<main id="main">\n' + body + "\n</main>\n\n" + FOOTER + "</body>\n</html>\n"
        (ROOT / f"{name}.html").write_text(doc, encoding="utf-8")
        built.append(f"{name}.html")
    return built


if __name__ == "__main__":
    for f in build():
        print("built", f)
