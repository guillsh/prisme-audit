"""Pages assembled from templates, default page background, patches applied together, grouped references and
whole fixer explanations."""
import shutil
import subprocess

import pytest

from audit import coverage, proof, references, templates
from audit.findings import Finding
from audit.inventory import build_inventory
from audit.rules import a11y, ecoindex
from audit.util import clip_sentences


def tree(root, files: dict):
    for rel, text in files.items():
        p = root / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(text.encode("utf-8"))
    return build_inventory(root)


EJS = {
    "views/partials/entete.ejs": '<!DOCTYPE html>\n<html lang="fr">\n<head><title>T</title>'
                                 '<link rel="stylesheet" href="/public/style.css"></head>\n<body>\n',
    "views/partials/pied.ejs": "<footer>pied</footer>\n</body>\n</html>\n",
    "views/index.ejs": '<%- include("partials/entete") %>\n<main><h1>Accueil</h1>\n'
                       '<% trajets.forEach(function (t) { %><img src="/public/avatars/<%= t.avatar %>" alt="">'
                       '<p class="details"><%= t.prix %></p><% }) %>\n'
                       '<img src="/public/campus.png" alt="Campus"></main>\n<%- include("partials/pied") %>\n',
    "views/trajet.ejs": "<% include partials/entete %>\n<main><h1>Trajet</h1></main>\n<% include partials/pied %>\n",
    "public/style.css": "body { margin: 0; }\n.details { color: #a8a8a8; }\n",
    "public/campus.png": "x" * 50_000,
}


# ------------------------------------------------------------------ 5. pages assembled from templates
def test_ejs_pages_are_assembled_and_partials_are_not_pages(tmp_path):
    inv = tree(tmp_path, EJS)
    pages = {p.file.path: p for p in templates.pages(inv)}
    assert set(pages) == {"views/index.ejs", "views/trajet.ejs"}      # entete.ejs has <html> but is a part
    assert pages["views/index.ejs"].parts == ["views/partials/entete.ejs", "views/partials/pied.ejs"]
    (idx,) = [p for p in ecoindex.run(inv)[0] if p["page"] == "views/index.ejs"]
    assert idx["size_kb"] > 48 and idx["dynamic"] == 1 and idx["external"] == 0   # campus.png weighed, avatar not
    assert coverage.compute(inv, {}, {}, ["green"], {})["elements"]["HTML pages"] == 2


def test_jinja_extends_and_handlebars_layout(tmp_path):
    inv = tree(tmp_path, {
        "templates/base.html": "<!DOCTYPE html><html><body>{% block content %}default{% endblock %}"
                               "{% include 'nav.html' %}</body></html>",
        "templates/nav.html": "<nav><a href='/'>Accueil</a></nav>",
        "templates/home.html": "{% extends 'base.html' %}{% block content %}<h1>Home</h1>{% endblock %}",
        "views/layouts/main.hbs": "<html><body>{{> header}}{{{body}}}</body></html>",
        "views/partials/header.hbs": "<header>H</header>",
        "views/about.hbs": "<h1>About</h1>",
    })
    pages = {p.file.path: p for p in templates.pages(inv)}
    assert set(pages) == {"templates/home.html", "views/about.hbs"}
    home = pages["templates/home.html"].text
    assert "<h1>Home</h1>" in home and "default" not in home and "<nav>" in home
    assert "<header>H</header><h1>About</h1>" in pages["views/about.hbs"].text


# ------------------------------------------------------------------ 6. default page background
def test_text_with_no_background_anywhere_is_checked_on_white(tmp_path):
    inv = tree(tmp_path, EJS)
    (f,) = [x for x in a11y.run(inv) if x.rule == "a11y.contrast"]
    assert f.file == "public/style.css" and f.line == 2 and f.confidence == "medium"
    assert "on rgb(255, 255, 255) (browser default white" in f.detail and "2.38:1" in f.detail


def test_a_framework_background_class_is_not_guessed(tmp_path):
    inv = tree(tmp_path, {"index.html": '<html><body class="bg-dark"><p class="note">x</p></body></html>',
                          "style.css": ".note { color: #eeeeee; }"})
    assert not [x for x in a11y.run(inv) if x.rule == "a11y.contrast"]


# ------------------------------------------------------------------ 7. patches applied together
def patch(inv, path, first, last, fixed, line, severity="major"):
    f = Finding(axis="accessibility", rule="a11y.input-label", title=f"fix {line}", file=path, line=line,
                snippet="x", severity=severity, fix="")
    assert proof.attach_diff(f, inv.get(path), first, last, fixed, (1, 20))
    f.patch_status = "proven: test"
    return f


def test_overlapping_patches_are_left_out_and_the_others_combined(tmp_path):
    inv = tree(tmp_path / "repo", {"page.html": "".join(f"line {i}\n" for i in range(1, 11))})
    one = patch(inv, "page.html", 2, 2, "line 2 fixed", 2)
    both = patch(inv, "page.html", 2, 3, "line 2 fixed\nline 3 fixed", 3)   # wider: kept
    far = patch(inv, "page.html", 8, 8, "line 8 fixed\nline 8b added", 8)
    out = tmp_path / "out"
    res = proof.write_combined([one, both, far], out)
    assert res == {"left_out": [one.id], "proven": 2, "all": 2}
    assert one.patch_checks and both.id in one.patch_checks[0]
    if shutil.which("git"):
        repo = tmp_path / "repo"
        subprocess.run(["git", "apply", str(out / "patches" / "all.diff")], cwd=repo, check=True)
        assert (repo / "page.html").read_text(encoding="utf-8").split("\n")[1:9] == [
            "line 2 fixed", "line 3 fixed", "line 4", "line 5", "line 6", "line 7", "line 8 fixed", "line 8b added"]


def test_a_patch_with_a_failed_check_stays_out_of_the_combined_diffs(tmp_path):
    inv = tree(tmp_path, {"page.html": "a\nb\nc\n"})
    bad = patch(inv, "page.html", 1, 1, "A", 1)
    bad.patch_checks = ["the page at x:1 sends ..."]
    assert proof.write_combined([bad], tmp_path / "out") == {}


# ------------------------------------------------------------------ 8. grouped rows
def test_a_row_of_several_packages_has_a_generic_title_and_advisories_per_package():
    def dep(name, ver, ids):
        return Finding(axis="security", rule="sec.dependency", title=f"Vulnerable dependency: {name} {ver}",
                       file="package.json", line=3, snippet="", severity="major", fix=f"Upgrade {name}",
                       references=["OWASP A03:2025 Software Supply Chain Failures", *ids])
    title, refs, fix = references.group_summary([dep("express", "4.17.1", ["CVE-2024-29041"]),
                                                 dep("moment", "2.29.3", ["CVE-2022-31129"])])
    assert title == "Vulnerable dependency" and "express" not in fix
    assert refs == ("OWASP A03:2025 Software Supply Chain Failures; express: CVE-2024-29041; "
                    "moment: CVE-2022-31129")


# ------------------------------------------------------------------ 9. explanations
@pytest.mark.parametrize("text,n,expected", [
    ("I added a label. It has a name now. Two other things I noticed. First, the select. Second, the button.", 80,
     "I added a label. It has a name now. [...]"),
    ("Fix the route. You also need to change two files: 1. the view, 2. the CSS.", 60, "Fix the route. [...]"),
    ("Short and whole.", 600, "Short and whole."),
])
def test_explanations_are_never_cut_on_a_sentence_that_announces_more(text, n, expected):
    assert clip_sentences(text, n) == expected
