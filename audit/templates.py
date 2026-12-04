"""Rebuild the pages of a server-rendered site from its templates (no template engine, regular expressions only).

In an EJS, Jinja, Twig, Nunjucks, Handlebars or PHP project, a file under views/ is rarely a page on its own: the
page is a template plus the header and footer it includes, or the layout it extends. Measured file by file, the
header partial looks like a 19-element page and the real pages have no <html> tag at all. So the includes are
expanded here, and only the result is treated as a page:

- EJS:        <%- include("partials/header") %>, <% include partials/header %>
- Jinja, Nunjucks, Twig, Django: {% include "nav.html" %}, {% extends "base.html" %} with {% block x %}
- Handlebars: {{> header}}, and the layout views/layouts/main.hbs around the page ({{{body}}})
- PHP:        include / require (_once) "header.php"

A file that another one includes or extends is a part, not a page. Loops are kept as written: an element inside
a forEach counts once, so the result is a lower bound, like the rest of the static EcoIndex.
"""
from __future__ import annotations

import posixpath
import re
from dataclasses import dataclass, field
from pathlib import PurePosixPath

from .inventory import FileInfo, Inventory

EXTS = (".ejs", ".html", ".htm", ".njk", ".twig", ".jinja", ".jinja2", ".j2", ".hbs", ".handlebars", ".php")
MAX_DEPTH = 8

_EJS = re.compile(r"<%[-=_]?\s*include\(\s*(['\"])([^'\"]+)\1[^%]*%>|<%[-_]?\s*include\s+([^\s%]+)\s*[-_]?%>")
_JINJA = re.compile(r"\{%-?\s*include\s+(['\"])([^'\"]+)\1[^%]*-?%\}")
_EXTENDS = re.compile(r"\{%-?\s*extends\s+(['\"])([^'\"]+)\1\s*-?%\}")
_BLOCK = re.compile(r"\{%-?\s*block\s+(\w+)\s*-?%\}(.*?)\{%-?\s*endblock(?:\s+\w+)?\s*-?%\}", re.S)
_HBS = re.compile(r"\{\{>\s*['\"]?([\w./-]+)['\"]?[^}]*\}\}")
_PHP = re.compile(r"\b(?:include|require)(?:_once)?\s*\(?\s*(?:__DIR__\s*\.\s*)?(['\"])([^'\"]+\.(?:php|html?))\1")
_HTML = re.compile(r"<html[\s>]", re.I)


@dataclass
class Page:
    file: FileInfo
    text: str                                       # the page with its includes expanded
    parts: list[str] = field(default_factory=list)  # files included, extended or used as layout


def _find(inv: Inventory, frm: FileInfo, name: str) -> FileInfo | None:
    """The file a template refers to: next to it, then from each folder above it (views/, templates/, root)."""
    name = name.strip().lstrip("/")
    names = [name] if PurePosixPath(name).suffix in EXTS else [name + e for e in (frm.ext, *EXTS)]
    here = PurePosixPath(frm.path).parent
    bases = [here, *here.parents]
    for base in bases:
        for sub in ("", "partials"):
            for n in names:
                rel = posixpath.normpath(posixpath.join(str(base), sub, n))  # "." base: "./x" -> "x"
                hit = None if rel.startswith("..") else inv.get(rel)
                if hit and hit.path != frm.path:
                    return hit
    return None


def _layout(inv: Inventory, fi: FileInfo) -> FileInfo | None:
    """express-handlebars: views/layouts/main.hbs wraps every page that has no <html> of its own."""
    for f in inv.files:
        p = PurePosixPath(f.path)
        if p.parent.name == "layouts" and p.stem == "main" and p.suffix == fi.ext:
            return f
    return None


def expand(inv: Inventory, fi: FileInfo, depth: int = 0, seen: tuple = ()) -> tuple[str, list[str]]:
    """The text of fi with its includes expanded, and the files used."""
    text = fi.text() or ""
    if depth >= MAX_DEPTH or fi.path in seen:
        return text, []
    seen = (*seen, fi.path)
    parts: list[str] = []

    def sub(m: re.Match, name: str) -> str:
        hit = _find(inv, fi, name)
        if not hit:
            return m.group(0)
        inner, more = expand(inv, hit, depth + 1, seen)
        parts.extend([hit.path, *more])
        return inner

    text = _EJS.sub(lambda m: sub(m, m.group(2) or m.group(3)), text)
    text = _JINJA.sub(lambda m: sub(m, m.group(2)), text)
    text = _HBS.sub(lambda m: sub(m, m.group(1)), text)
    text = _PHP.sub(lambda m: sub(m, m.group(2)), text)
    ext = _EXTENDS.search(text)
    if ext:
        parent = _find(inv, fi, ext.group(2))
        if parent:
            base, more = expand(inv, parent, depth + 1, seen)
            parts.extend([parent.path, *more])
            blocks = {m.group(1): m.group(2) for m in _BLOCK.finditer(text)}
            text = _BLOCK.sub(lambda m: blocks.get(m.group(1), m.group(2)), base)
    elif depth == 0 and fi.ext in (".hbs", ".handlebars") and not _HTML.search(text):
        lay = _layout(inv, fi)
        if lay and lay.path != fi.path:
            base, more = expand(inv, lay, depth + 1, seen)
            if "{{{body}}}" in base:
                parts.extend([lay.path, *more])
                text = base.replace("{{{body}}}", text)
    return text, list(dict.fromkeys(parts))


def pages(inv: Inventory) -> list[Page]:
    """Every page of the repo, includes expanded. Files used as parts of other templates are not pages."""
    cached = getattr(inv, "_pages", None)
    if cached is not None:
        return cached
    built, used = [], set()
    for fi in inv.by_kind("markup"):
        if fi.minified or not fi.text():
            continue
        text, parts = expand(inv, fi)
        used.update(parts)
        built.append(Page(fi, text, parts))
    out = [p for p in built if p.file.path not in used and _HTML.search(p.text)]
    inv._pages = out
    return out
