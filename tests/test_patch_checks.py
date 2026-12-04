"""Patches that silence a rule but break the app, masked snippets, duplicate model findings, dependencies without
a lock file. The small app below reproduces what the audit of a real Express project ran into."""
import json

import pytest

from audit import contracts, proof, tools_ext
from audit.agents.verifier import anchor
from audit.findings import Finding, dedupe, merge_related, prefer_osv
from audit.inventory import build_inventory
from audit.util import redact_line

APP = {
    "server.js": (
        'const express = require("express");\n'
        'const app = express();\n'
        'app.use(express.static(__dirname));\n'
        'app.use(require("express-session")({\n'
        '  secret: process.env.SESSION_SECRET || "covoit-beaulieu-2024",\n'
        '}));\n'
    ),
    "routes/compte.js": (
        'const crypto = require("crypto");\n'
        '\n'
        'function hacher(mdp) {\n'
        '  return crypto.createHash("sha1").update(mdp).digest("hex");\n'
        '}\n'
        '\n'
        'router.post("/connexion", function (req, res) {\n'
        '  db.get("SELECT * FROM membres WHERE email = ? AND mot_de_passe = ?", [req.body.email, hacher(req.body.mdp)],\n'
        '    function (err, membre) {\n'
        '      if (!membre) return res.render("index", { trajets: [], erreur: true });\n'
        '    });\n'
        '});\n'
    ),
    "routes/trajets.js": (
        'router.get("/", function (req, res) {\n'
        '  let liste = lignes;\n'
        '  if (req.query.filtre) {\n'
        '    liste = lignes.filter(function (trajet) { return eval(req.query.filtre); });\n'
        '  }\n'
        '  res.render("index", { trajets: liste });\n'
        '});\n'
    ),
    "views/index.ejs": (
        '<link rel="stylesheet" href="/public/css/style.css">\n'
        '<form action="/" method="get">\n'
        '  <select name="filtre">\n'
        '    <option value="">Tous</option>\n'
        '    <option value="trajet.prix <= 3">3 euros ou moins</option>\n'
        '  </select>\n'
        '</form>\n'
        '<% if (typeof erreur !== "undefined" && erreur) { %>\n'
        '  <p class="message-erreur"></p>\n'
        '<% } %>\n'
    ),
    "public/css/style.css": "body { color: #222; }\n",
}


@pytest.fixture()
def app(tmp_path):
    for rel, text in APP.items():
        p = tmp_path / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(text.encode("utf-8"))
    return build_inventory(tmp_path)


def patched(inv, path, first, last, new_lines):
    old = inv.get(path).text()
    lines = old.split("\n")
    return old, "\n".join(lines[: first - 1] + new_lines + lines[last:])


# ------------------------------------------------------------------ 1. what a patch must keep working
def test_changed_function_with_unchanged_callers_is_reported(app):
    old, new = patched(app, "routes/compte.js", 3, 5, [
        "function hacher(mdp) {",
        "  const sel = crypto.randomBytes(16).toString(\"hex\");",
        "  return sel + \"$\" + crypto.scryptSync(mdp, sel, 64).toString(\"hex\");",
        "}",
        "",
        "function verifier(mdp, stocke) {",
        "  return stocke === mdp;",
        "}",
    ])
    problems = contracts.check(app, "routes/compte.js", old, new, 3, 5)
    assert any(p.startswith("hacher() now returns something else") and "routes/compte.js:8 " in p for p in problems)
    assert "the patch adds verifier() but nothing calls it" in problems


def test_patch_that_rejects_the_values_a_page_sends(app):
    old, new = patched(app, "routes/trajets.js", 4, 4, [
        "    const c = JSON.parse(req.query.filtre);",
        "    liste = lignes.filter(function (t) { return t.prix === c.prix; });",
    ])
    (p,) = contracts.check(app, "routes/trajets.js", old, new, 4, 4)
    assert "views/index.ejs:3" in p and "trajet.prix <= 3" in p and "not JSON" in p


def test_static_folder_change_that_drops_the_urls_the_pages_load(app):
    old, new = patched(app, "server.js", 3, 3, ['app.use(express.static(require("path").join(__dirname, "public")));'])
    (p,) = contracts.check(app, "server.js", old, new, 3, 3)
    assert p.startswith("/public/css/style.css (views/index.ejs:1) is no longer served")
    ok_old, ok_new = patched(app, "server.js", 3, 3,
                             ['app.use("/public", express.static(require("path").join(__dirname, "public")));'])
    assert contracts.check(app, "server.js", ok_old, ok_new, 3, 3) == []


def test_template_printing_a_value_the_server_passes_as_true(app):
    old, new = patched(app, "views/index.ejs", 9, 9, ['  <p class="message-erreur" role="alert"><%= erreur %></p>'])
    (p,) = contracts.check(app, "views/index.ejs", old, new, 9, 9)
    assert "routes/compte.js:10 passes erreur: true" in p


def test_fixer_context_shows_the_values_the_pages_send_and_the_urls(app):
    ctx = contracts.for_fix(app, app.get("routes/trajets.js"), 1, 7)
    assert 'The parameter "filtre" is sent by the field at views/index.ejs:3' in ctx and "trajet.prix <= 3" in ctx
    ctx = contracts.for_fix(app, app.get("server.js"), 1, 6)
    assert "/public/css/style.css" in ctx
    ctx = contracts.for_fix(app, app.get("views/index.ejs"), 1, 10)
    assert "routes/compte.js:10" in ctx and "erreur: true" in ctx


def test_patch_that_silences_the_rule_but_breaks_a_caller_is_not_proven(app):
    from audit.rules import security
    (f,) = [x for x in security.run(app) if x.file == "routes/compte.js" and x.line == 4]
    assert proof.attach_diff(f, app.get(f.file), 3, 5, (
        "function hacher(mdp) {\n"
        "  const sel = crypto.randomBytes(16).toString(\"hex\");\n"
        "  return sel + \"$\" + crypto.scryptSync(mdp, sel, 64).toString(\"hex\");\n"
        "}"), (1, 12))
    proof.prove([f], app)
    assert f.patch_status.startswith("proposed: the rule no longer fires, but")
    assert any("hacher()" in c for c in f.patch_checks)


def test_patch_that_leaves_the_flagged_line_alone_is_not_proven(tmp_path):
    (tmp_path / ".env").write_text("PORT=8080\nSESSION_SECRET=covoit-beaulieu-2024\n", encoding="utf-8")
    inv = build_inventory(tmp_path)
    from audit.rules import security
    (f,) = [x for x in security.run(inv) if x.rule == "sec.secret-file"]
    assert proof.attach_diff(f, inv.get(".env"), 2, 2, "SESSION_SECRET=", (1, 2))
    proof.prove([f], inv)
    assert f.patch_status == "proposed: the patch does not change the flagged line"


def test_diff_keeps_crlf_line_endings_of_the_audited_file(tmp_path):
    (tmp_path / "a.js").write_bytes(b"var a = 1;\r\nvar b = eval(x);\r\n")
    inv = build_inventory(tmp_path)
    f = Finding(axis="security", rule="sec.eval", title="t", file="a.js", line=2, snippet="eval(x)",
                severity="critical", fix="")
    assert proof.attach_diff(f, inv.get("a.js"), 2, 2, "var b = JSON.parse(x);", (1, 2))
    assert "-var b = eval(x);\r\n+var b = JSON.parse(x);\r\n" in f.patch_diff


# ------------------------------------------------------------------ 2. masked snippets
def test_environment_variable_names_are_not_masked():
    line = '  secret: process.env.SESSION_SECRET || "covoit-beaulieu-2024",'
    assert redact_line(line) == '  secret: process.env.SESSION_SECRET || "covo************",'
    assert redact_line("password = hunter2hunter2") == "password = hunt**********"  # real values still masked


@pytest.mark.parametrize("snippet", ['secret: process.env.SESSION_SECRET || "covo************",',
                                     'secret: proc************ || "covo************",'])
def test_a_snippet_quoted_with_its_secret_masked_is_found(app, snippet):
    f = Finding(axis="security", rule="sec.secret", title="Hard-coded fallback session secret", file="server.js",
                line=6, snippet=snippet, severity="major", fix="", source="llm:opus")
    assert anchor(f, app) and f.line == 5 and f.status == "kept"


# ------------------------------------------------------------------ 3. one problem reported twice
def llm(title, file, line, cwe=None, status="kept", severity="major", detail=""):
    return Finding(axis="security", rule="sec.llm", title=title, file=file, line=line, snippet="x",
                   severity=severity, fix="", references=[cwe] if cwe else [], source="llm:opus",
                   status=status, detail=detail)


def test_the_same_model_finding_on_two_neighbour_lines_is_merged():
    a = llm("Profile update trusts URL id, not session", "routes/compte.js", 30, "CWE-862", severity="critical")
    b = llm("Profile update lacks ownership check (IDOR)", "routes/compte.js", 29, "CWE-862")
    c = llm("Full member row stored in session", "routes/compte.js", 31, "CWE-200")  # other weakness, kept
    out = merge_related([b, a, c])
    assert [f.title for f in out if f.status == "kept"] == [a.title, c.title]


def test_a_finding_to_confirm_that_repeats_a_confirmed_one_is_dropped():
    kept = llm("Driver phone numbers shown to anonymous visitors", "views/index.ejs", 28, "CWE-200",
               detail="The public GET / route in routes/trajets.js (line 17) selects m.telephone.")
    dup = llm("Public listing exposes drivers' phone and email", "routes/trajets.js", 17, "CWE-200",
              status="to_confirm")
    other = llm("Raw SQL fragments sent as filter parameter", "views/index.ejs", 12, "CWE-89", status="to_confirm")
    out = merge_related([kept, dup, other])
    assert dup.status == "rejected" and dup.reject_reason.startswith(f"duplicate: same problem as {kept.id}")
    assert other.status == "to_confirm" and len(out) == 3


# ------------------------------------------------------------------ 4. dependencies without a lock file
def test_package_json_without_a_lock_file_is_listed(tmp_path):
    (tmp_path / "package.json").write_text("{}", encoding="utf-8")
    (tmp_path / "web").mkdir()
    (tmp_path / "web" / "package.json").write_text("{}", encoding="utf-8")
    (tmp_path / "web" / "package-lock.json").write_text("{}", encoding="utf-8")
    assert tools_ext.npm_without_lock(build_inventory(tmp_path)) == ["package.json"]


def test_osv_results_on_a_generated_lock_file_point_to_package_json(tmp_path):
    repo, gen = tmp_path / "repo", tmp_path / "gen"
    repo.mkdir(), gen.mkdir()
    (repo / "package.json").write_text('{\n  "dependencies": {\n    "express": "4.17.1"\n  }\n}\n', encoding="utf-8")
    (gen / "package-lock.json").write_text(json.dumps({"packages": {
        "": {"dependencies": {"express": "4.17.1"}},
        "node_modules/express": {"dependencies": {"body-parser": "1.19.0"}},
        "node_modules/body-parser": {}}}), encoding="utf-8")

    def pkg(name, ver, ghsa):
        return {"package": {"name": name, "version": ver}, "groups": [{"max_severity": "7.5"}],
                "vulnerabilities": [{"id": ghsa, "affected": [{"ranges": [{"events": [{"fixed": "9.9.9"}]}]}]}]}
    data = {"results": [{"source": {"path": str(gen / "package-lock.json")},
                         "packages": [pkg("express", "4.17.1", "GHSA-1"), pkg("body-parser", "1.19.0", "GHSA-2")]}]}
    inv = build_inventory(repo)
    direct, trans = sorted(tools_ext._osv_findings(data, inv, gen, generated=True), key=lambda f: -f.line)
    assert (direct.file, direct.line) == ("package.json", 3) and "resolved by npm" in direct.detail
    assert trans.line == 1 and "brought in by express" in trans.detail and "overrides" in trans.fix
    table = Finding(axis="security", rule="sec.dependency", title="Vulnerable dependency: express 4.17.1",
                    file="package.json", line=3, snippet='"express": "4.17.1"', severity="major", fix="4.19.2")
    out = dedupe(prefer_osv([table, direct, trans]))
    assert len(out) == 2 and all(f.source == "osv-scanner" for f in out)  # one finding per package
