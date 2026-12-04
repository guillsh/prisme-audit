"""What a patch must keep working, read from the code with regular expressions (no model call).

Four kinds of facts link the patched lines to the rest of the repo:
- callers: the functions defined in the patched lines and where they are called;
- inputs: the request parameters read there (req.query.x, request.form["x"]...) and the pages that send them;
- static files: the URLs the pages load and the folders express.static serves;
- template values: what the server passes to a template (res.render("view", { x: ... })).

They are used twice. Before the fix, as context for the fixer, so that it sees the form that sends a parameter or
the line that calls the function it changes. After the fix, to check the patched copy: a patch can only be called
"proven" when none of these checks fails. The checks are deliberately narrow; each one names the file and the line
a person has to look at.
"""
from __future__ import annotations

import json
import posixpath
import re
from pathlib import PurePosixPath

from .inventory import FileInfo, Inventory
from .util import redact_line

CODE_EXT = (".js", ".mjs", ".cjs", ".ts", ".mts", ".cts", ".jsx", ".tsx", ".py")
TEMPLATE_EXT = (".html", ".htm", ".ejs", ".hbs", ".handlebars", ".njk", ".twig", ".jinja", ".jinja2", ".j2",
                ".vue", ".svelte", ".php", ".erb", ".pug")

_DEF = re.compile(r"^\s*(?:export\s+)?(?:async\s+)?function\s*\*?\s*([A-Za-z_$][\w$]*)\s*\("
                  r"|^\s*(?:export\s+)?(?:const|let|var)\s+([A-Za-z_$][\w$]*)\s*=\s*(?:async\s+)?"
                  r"(?:function\b|\([^)]*\)\s*=>|[A-Za-z_$][\w$]*\s*=>)"
                  r"|^\s*(?:async\s+)?def\s+([A-Za-z_]\w*)\s*\(")
_PARAM = re.compile(r"\breq(?:uest)?\.(?:query|body|params)\.([A-Za-z_$][\w$]*)"
                    r"|\breq(?:uest)?\.(?:query|body|params)\[\s*['\"]([^'\"]+)['\"]\s*\]"
                    r"|\brequest\.(?:args|form|values|GET|POST)(?:\.get\(\s*|\[\s*)['\"]([^'\"]+)['\"]")
_FIELD = re.compile(r"<(input|select|textarea|button)\b[^>]*\bname\s*=\s*['\"]([^'\"]+)['\"][^>]*>", re.I)
_OPTION = re.compile(r"<option\b[^>]*\bvalue\s*=\s*(['\"])(.*?)\1", re.I)
_VALUE = re.compile(r"\bvalue\s*=\s*(['\"])(.*?)\1", re.I)
_STATIC = re.compile(r"\.use\(\s*(?:(['\"`])(?P<mount>[^'\"`]*)\1\s*,\s*)?(?:express\.)?static\((?P<arg>[^;]*?)\)\s*\)")
_STR = re.compile(r"(['\"`])([^'\"`]*)\1")
_URL = re.compile(r"\b(?:src|href|action|data-src)\s*=\s*(['\"])(/[^'\"]*)\1", re.I)
_RENDER = re.compile(r"\.render\(\s*(['\"`])([^'\"`]+)\1\s*,?\s*(\{[^;]*)?")
_OUTPUT = re.compile(r"<%[=-]\s*([A-Za-z_$][\w$]*)\s*%>|\{\{\s*([A-Za-z_]\w*)\s*\}\}")
_LITERAL = r"\b{name}\s*:\s*(true|false|null|undefined|-?\d+(?:\.\d+)?)\b"
_RETURN = re.compile(r"\breturn\b")


def _code_files(inv: Inventory) -> list[FileInfo]:
    return [f for f in inv.files if f.is_text and not f.minified and f.path.endswith(CODE_EXT + TEMPLATE_EXT)]


def _clip(s: str, n: int = 110) -> str:
    """A line of the audited code, secrets masked, shortened: it goes into a prompt and into the report."""
    s = redact_line(s).strip()
    return s if len(s) <= n else s[: n - 3] + "..."


def definitions(lines: list[str], a: int = 1, b: int | None = None) -> dict[str, int]:
    """Functions defined in lines a..b (1-based): name -> line."""
    out: dict[str, int] = {}
    for i in range(max(1, a), min(len(lines), b or len(lines)) + 1):
        m = _DEF.search(lines[i - 1])
        if m:
            out.setdefault(next(g for g in m.groups() if g), i)
    return out


def spans(lines: list[str], path: str) -> dict[str, tuple[int, int]]:
    """Every function of the file: name -> (first line, last line), 1-based."""
    from .context import _def_end_js, _def_end_py
    end = _def_end_py if path.endswith(".py") else _def_end_js
    return {name: (n, end(lines, n - 1) + 1) for name, n in definitions(lines).items()}


def touched(lines: list[str], path: str, first: int, last: int) -> dict[str, tuple[int, int]]:
    """Functions whose body overlaps lines first..last."""
    return {k: (a, b) for k, (a, b) in spans(lines, path).items() if a <= last and b >= first}


def calls(inv: Inventory, name: str, texts: dict[str, list[str]] | None = None,
          skip: tuple[str, int, int] | None = None, limit: int = 6) -> list[tuple[str, int, str]]:
    """Lines that call name(...), outside its definition and outside the skipped range (file, a, b)."""
    pat = re.compile(r"(?<![\w$.])" + re.escape(name) + r"\s*\(|\.\s*" + re.escape(name) + r"\s*\(")
    out = []
    for fi in _code_files(inv):
        lines = (texts or {}).get(fi.path) or fi.lines()
        for i, line in enumerate(lines, 1):
            if skip and fi.path == skip[0] and skip[1] <= i <= skip[2]:
                continue
            if pat.search(line) and not _DEF.search(line):
                out.append((fi.path, i, _clip(line)))
                if len(out) >= limit:
                    return out
    return out


def referenced(inv: Inventory, name: str, texts: dict[str, list[str]] | None = None) -> bool:
    """name is used somewhere outside its definition: called, or passed by reference
    (router.get("/admin", requireAdmin, ...), app.use(checkAuth), auth.requireAdmin in another file)."""
    pat = re.compile(r"(?<![\w$])" + re.escape(name) + r"(?![\w$])")
    for fi in _code_files(inv):
        for line in (texts or {}).get(fi.path) or fi.lines():
            if pat.search(line) and not _DEF.search(line):
                return True
    return False


def params(text: str) -> list[str]:
    """Request parameters read in this code."""
    return list(dict.fromkeys(next(g for g in m.groups() if g) for m in _PARAM.finditer(text)))


def senders(inv: Inventory, name: str, limit: int = 4) -> list[tuple[str, int, list[str]]]:
    """Form fields named name in the pages, with the literal values they can send (select options, value=)."""
    out = []
    for fi in inv.files:
        if not (fi.is_text and fi.path.endswith(TEMPLATE_EXT)):
            continue
        text = fi.text()
        for m in _FIELD.finditer(text):
            if m.group(2) != name:
                continue
            values: list[str] = []
            if m.group(1).lower() == "select":
                end = text.lower().find("</select>", m.end())
                values = [v for _, v in _OPTION.findall(text[m.end(): end if end > 0 else m.end() + 2000])]
            else:
                v = _VALUE.search(m.group(0))
                if v and "<%" not in v.group(2) and "{{" not in v.group(2):
                    values = [v.group(2)]
            out.append((fi.path, text.count("\n", 0, m.start()) + 1, values))
            if len(out) >= limit:
                return out
    return out


# ------------------------------------------------------------------ static files (Express)
def static_mounts(path: str, text: str) -> list[tuple[str, str]]:
    """(URL prefix, folder relative to the repo root) for each express.static of this file."""
    here = posixpath.dirname(path)
    out = []
    for m in _STATIC.finditer(text):
        arg = re.sub(r"\brequire\([^)]*\)", "", m.group("arg"))  # require("path").join(...): "path" is no folder
        parts = [s for _, s in _STR.findall(arg)]
        if "__dirname" in arg or "import.meta" in arg:
            folder = posixpath.normpath(posixpath.join(here, *parts)) if parts else (here or ".")
        elif parts:
            folder = posixpath.normpath(parts[0])  # relative to the directory the server is started from
        else:
            continue
        out.append(("/" + (m.group("mount") or "").strip("/"), "" if folder == "." else folder))
    return out


def _served(inv: Inventory, url: str, mounts: list[tuple[str, str]], dirs: set[str]) -> bool:
    for mount, folder in mounts:
        prefix = mount.rstrip("/") + "/"
        if url.startswith(prefix) or url == mount:
            rest = url[len(prefix):] if url.startswith(prefix) else ""
            rel = posixpath.normpath(posixpath.join(folder, rest)) if (folder or rest) else ""
            rel = rel.strip("/")
            if rel in ("", ".") or inv.get(rel) or rel in dirs:
                return True
    return False


def page_urls(inv: Inventory) -> list[tuple[str, int, str]]:
    """Local URLs loaded by the pages (src, href...): up to a template tag, without query or fragment."""
    out = []
    for fi in inv.files:
        if not (fi.is_text and fi.path.endswith(TEMPLATE_EXT + (".css",))):
            continue
        for i, line in enumerate(fi.lines(), 1):
            for _, url in _URL.findall(line):
                url = re.split(r"<%|\{\{|\$\{|[?#]", url)[0]
                if url.startswith("//") or url in ("", "/"):
                    continue
                out.append((fi.path, i, url))
    return out


def _all_dirs(inv: Inventory) -> set[str]:
    out = set()
    for f in inv.files:
        p = PurePosixPath(f.path).parent
        while str(p) not in (".", ""):
            out.add(str(p))
            p = p.parent
    return out


# ------------------------------------------------------------------ template values
def view_name(path: str) -> str | None:
    """'views/partials/entete.ejs' -> 'partials/entete' (the name passed to res.render)."""
    p = PurePosixPath(path)
    if p.suffix not in TEMPLATE_EXT:
        return None
    parts = p.with_suffix("").parts
    for root in ("views", "templates"):
        if root in parts:
            return "/".join(parts[parts.index(root) + 1:])
    return p.stem


def render_values(inv: Inventory, view: str, var: str) -> list[tuple[str, int, str]]:
    """Places where the server renders this view with var set to a literal that is not text (true, 3...)."""
    pat = re.compile(_LITERAL.format(name=re.escape(var)))
    out = []
    for fi in _code_files(inv):
        if fi.path.endswith(TEMPLATE_EXT):
            continue
        for i, line in enumerate(fi.lines(), 1):
            m = _RENDER.search(line)
            if m and m.group(2).lstrip("/") == view and m.group(3):
                v = pat.search(m.group(3))
                if v:
                    out.append((fi.path, i, v.group(1)))
    return out


def renders(inv: Inventory, view: str, limit: int = 4) -> list[tuple[str, int, str]]:
    out = []
    for fi in _code_files(inv):
        if fi.path.endswith(TEMPLATE_EXT):
            continue
        for i, line in enumerate(fi.lines(), 1):
            m = _RENDER.search(line)
            if m and m.group(2).lstrip("/") == view:
                out.append((fi.path, i, _clip(line)))
                if len(out) >= limit:
                    return out
    return out


# ------------------------------------------------------------------ context for the fixer
def for_fix(inv: Inventory, fi: FileInfo, a: int, b: int, budget: int = 1500) -> str:
    """What the fixer must keep working, as short numbered facts. Empty when there is nothing to say."""
    lines = fi.lines()
    window = "\n".join(lines[a - 1: b])
    facts: list[str] = []
    for name in definitions(lines, a, b):
        cs = calls(inv, name, skip=(fi.path, a, b), limit=4)
        if cs:
            facts.append(f"{name}() is called elsewhere: " + "; ".join(f"{p}:{n} `{t}`" for p, n, t in cs))
    for p in params(window):
        for path, n, values in senders(inv, p):
            facts.append(f"The parameter \"{p}\" is sent by the field at {path}:{n}"
                         + (f", with the values {json.dumps(values[:6], ensure_ascii=False)}" if values else ""))
    if _STATIC.search(window):
        mounts, dirs = static_mounts(fi.path, fi.text()), _all_dirs(inv)
        urls = [u for u in page_urls(inv) if _served(inv, u[2], mounts, dirs)]  # files, not routes
        if urls:
            sample = list(dict.fromkeys(u for _, _, u in urls))[:6]
            facts.append("The pages load these local URLs, which must still be served: "
                         + ", ".join(sample) + f" (e.g. {urls[0][0]}:{urls[0][1]})")
    view = view_name(fi.path) if fi.path.endswith(TEMPLATE_EXT) else None
    if view:
        rs = renders(inv, view)
        if rs:
            facts.append("The server renders this view at: " + "; ".join(f"{p}:{n} `{t}`" for p, n, t in rs))
    out = ""
    for f in facts:
        if len(out) + len(f) + 3 > budget:
            break
        out += f"- {f}\n"
    return out.rstrip()


# ------------------------------------------------------------------ checks on the patched copy
def check(inv: Inventory, path: str, old_text: str, new_text: str, first: int, last: int) -> list[str]:
    """Problems the patch causes elsewhere. first..last are the replaced lines of the original file."""
    old, new = old_text.split("\n"), new_text.split("\n")
    shift = len(new) - len(old)
    new_last = last + shift
    old_win = "\n".join(old[first - 1: last])
    new_win = "\n".join(new[first - 1: new_last])
    texts = {path: new}
    problems: list[str] = []

    def where(p: str, n: int) -> str:
        """file:line as in the audited file (the person reads the original, not the patched copy)."""
        if p == path and n > new_last:
            return f"{p}:{n - shift}"
        return f"{p}:{n}" if p != path or n < first else f"{p}:{n} of the patched file"

    old_defs = touched(old, path, first, last)
    new_spans = spans(new, path)
    # 1. A function the patch removes or renames, still called.
    for name in old_defs:
        if name not in new_spans:
            cs = calls(inv, name, texts=texts, limit=3)
            if cs:
                problems.append(f"{name}() is removed by the patch but still called at "
                                + ", ".join(where(p, n) for p, n, _ in cs))
    # 2. A function whose returned value changes, called elsewhere: the callers were not checked.
    for name, (a, b) in old_defs.items():
        if name not in new_spans:
            continue
        na, nb = new_spans[name]
        old_ret = [l.strip() for l in old[a - 1: b] if _RETURN.search(l)]
        new_ret = [l.strip() for l in new[na - 1: nb] if _RETURN.search(l)]
        if old_ret != new_ret:
            cs = calls(inv, name, texts=texts, skip=(path, first, new_last), limit=3)
            if cs:
                problems.append(f"{name}() now returns something else, and its callers were not changed: "
                                + "; ".join(f"{where(p, n)} `{t}`" for p, n, t in cs))
    # 3. A function the patch adds that nothing calls.
    old_all = definitions(old)
    for name in definitions(new, first, new_last):
        if name not in old_all and not referenced(inv, name, texts=texts):
            problems.append(f"the patch adds {name}() but nothing calls it")
    # 4. Inputs: the new code parses a parameter as JSON, the page sends something else.
    for p in params(new_win):
        if not re.search(r"JSON\.parse\([^)]*\b" + re.escape(p) + r"\b", new_win):
            continue
        for spath, n, values in senders(inv, p):
            bad = []
            for v in values:
                if not v:
                    continue
                try:
                    json.loads(v)
                except ValueError:
                    bad.append(v)
            if bad:
                problems.append(f"the page at {spath}:{n} sends {p}={json.dumps(bad[0], ensure_ascii=False)}, "
                                f"which the new code rejects (not JSON)")
    # 5. Static files: URLs the pages load that the old configuration served and the new one does not.
    if _STATIC.search(old_win) or _STATIC.search(new_win):
        before, after = static_mounts(path, old_text), static_mounts(path, new_text)
        dirs = _all_dirs(inv)
        lost = [(p, n, u) for p, n, u in page_urls(inv)
                if _served(inv, u, before, dirs) and not _served(inv, u, after, dirs)]
        if lost:
            p, n, u = lost[0]
            more = len({x[2] for x in lost}) - 1
            problems.append(f"{u} ({p}:{n}) is no longer served" + (f", and {more} other URL(s)" if more > 0 else ""))
    # 6. Templates: a value now printed that the server passes as true/false/a number.
    view = view_name(path)
    if view:
        before_out = {next(g for g in m.groups() if g) for m in _OUTPUT.finditer(old_text)}
        for m in _OUTPUT.finditer(new_win):
            var = next(g for g in m.groups() if g)
            if var in before_out:
                continue
            for rp, rn, val in render_values(inv, view, var):
                problems.append(f"the page now prints {var}, but {rp}:{rn} passes {var}: {val}, "
                                f"so it would show \"{val}\"")
    return list(dict.fromkeys(problems))
