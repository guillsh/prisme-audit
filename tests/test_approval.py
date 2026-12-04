"""Changes that need a person's approval, and clickable references."""
from audit import approval, references
from audit.findings import Finding


def _f(**kw):
    base = dict(axis="security", rule="sec.xss", file="views/a.ejs", line=3, title="t", severity="major",
                snippet="x", fix="", patch_diff="--- a\n+++ b\n")
    base.update(kw)
    return Finding(**base)


def test_safe_patch_is_not_gated():
    f = _f()
    assert approval.gate([f]) == [] and f.approval == []


def test_dependency_secret_config_and_password_patches_are_gated():
    fs = [_f(rule="sec.dependency", file="package.json", title="Vulnerable dependency: ejs 3.1.6",
             detail="ejs 3.1.6: 2 known vulnerabilities. Version 3.1.10 fixes all of them."),
          _f(rule="sec.secret-file", file=".env"),
          _f(rule="sec.misc", file=".gitignore"),
          _f(rule="sec.weak-hash", file="routes/compte.js", title="Weak hash algorithm for passwords"),
          _f(patch_checks=["routes/b.js calls this function with two arguments"])]
    assert approval.gate(fs) == fs
    assert all(f.approval for f in fs)


def test_overlap_alone_does_not_need_approval():
    f = _f(patch_checks=["it changes the same lines as patch abc (x): apply one of the two"])
    assert approval.gate([f]) == []


def test_dependency_card_groups_a_manifest():
    fs = [_f(rule="sec.dependency", file="package.json", title="Vulnerable dependency: express 4.17.1",
             detail="Version 4.20.0 fixes all of them.", patch_diff=""),
          _f(rule="sec.dependency", file="package.json", title="Vulnerable dependency: qs 6.5.5",
             detail="Version 6.14.1 fixes all of them. Transitive dependency, brought in by express.", patch_diff="")]
    cards = approval.cards(fs)
    assert len(cards) == 1
    c = cards[0]
    assert "npm install express@^4.20.0" in c["commands"]
    assert any(x.startswith("npm ls qs") for x in c["commands"])
    assert c["rollback"].startswith("git checkout -- package.json")


def test_gated_patch_is_left_out_of_combined_diffs(tmp_path):
    from audit import proof
    f = _f(rule="sec.dependency", file="package.json", status="kept")
    f._original_text, f._replaced = "a\n", (1, 1)
    f.patch_status = "proven: ok"
    approval.gate([f])
    assert proof.write_combined([f], tmp_path) == {}


def test_references_become_links():
    md = references.linkify("CWE-89, WCAG 1.4.3 (AA), RGAA 3.2, GHSA-fjxv-7rqg-78g4")
    assert "[CWE-89](https://cwe.mitre.org/data/definitions/89.html)" in md
    assert "(https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum)" in md
    assert "criteres-et-tests/#3.2)" in md
    assert "(https://github.com/advisories/GHSA-fjxv-7rqg-78g4)" in md
    html = references.linkify("CVE-2022-29078", "html")
    assert html == '<a href="https://nvd.nist.gov/vuln/detail/CVE-2022-29078">CVE-2022-29078</a>'
    assert references.linkify("express 4.17.1") == "express 4.17.1"  # a version is not a WCAG criterion


def test_example_env_file_gets_no_secret_card():
    f = _f(rule="sec.secret", file=".env.example", patch_diff="")
    assert approval.cards([f]) == []
