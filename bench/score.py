"""Score a Prisme report against a hand-made list of real defects.

usage: python score.py <expected.json> <repo dir> <report dir> [--list]
Match: same axis (any axis for ids starting with F), same file, line within 3 of the motif's line,
or the whole file when motif is null. A dependency defect also matches a finding whose title names the package.
"""
import json
import re
import sys
from collections import Counter
from pathlib import Path

AX = {"accessibility": "accessibilite", "security": "securite", "green": "greenit"}
TOL = 3

exp_path, root, rep = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
show = "--list" in sys.argv
spec = json.loads(exp_path.read_text(encoding="utf-8"))
exp = spec["defects"]
data = json.loads((rep / "findings.json").read_text(encoding="utf-8"))
kept = data["findings"]
tbc = data.get("to_confirm", [])
run = json.loads((rep / "run.json").read_text(encoding="utf-8")) if (rep / "run.json").exists() else {}

for e in exp:
    e["ligne"] = None
    if e["motif"]:
        p = root / e["fichier"]
        lines = p.read_text(encoding="utf-8", errors="replace").splitlines() if p.exists() else []
        e["ligne"] = next((i for i, l in enumerate(lines, 1) if e["motif"] in l), -99)
        if e["ligne"] == -99:
            print("! motif introuvable", e["id"], e["motif"])


def pkg(e):
    m = re.match(r'"([@\w./-]+)"', e["motif"] or "")
    return m.group(1) if m and e["fichier"].endswith("package.json") else None


def matches(e, f):
    if not e["id"].startswith("F") and AX.get(f["axis"]) != e["axe"]:
        return False
    if f["file"] != e["fichier"]:
        if e["fichier"].startswith("public/img/avatars/") and f["file"].startswith("public/img/avatars/"):
            return True
        return False
    name = pkg(e)
    if name and name.lower() in (f["title"] + " " + f.get("snippet", "")).lower():
        return True
    if e["ligne"] is None:
        return True
    return bool(f.get("line")) and abs(f["line"] - e["ligne"]) <= TOL


def score(findings):
    hit = {e["id"] for e in exp if any(matches(e, f) for f in findings)}
    return hit


hit_k = score(kept)
hit_all = score(kept + tbc)
must = [e for e in exp if not e.get("optionnel")]
tot = Counter(e["axe"] for e in must)
got = Counter(e["axe"] for e in must if e["id"] in hit_k)
out_list = [f for f in kept if not any(matches(e, f) for e in exp)]
traps = []
for t in spec.get("pieges", []):
    for f in kept:
        if f["file"] == t["fichier"] and (not t.get("motif") or t["motif"] in (f.get("snippet") or "")):
            traps.append((t["desc"], f))

eng = run.get("engine") or run.get("backend") or "?"
fp = run.get("footprint", {})
print(f"== {rep.name}  ({eng})")
print(f"   findings kept {len(kept)}, to confirm {len(tbc)}, rejected {len(data.get('rejected', []))}")
print("   recall (required defects, kept findings): " + ", ".join(f"{a} {got[a]}/{tot[a]}" for a in tot)
      + f", total {sum(got.values())}/{len(must)}")
opt = [e["id"] for e in exp if e.get("optionnel") and e["id"] in hit_k]
print(f"   optional defects found: {opt}")
print(f"   only in to_confirm: {sorted(hit_all - hit_k)}")
print(f"   outside the list: {len(out_list)}   traps hit (false positives): {len(traps)}")
if fp:
    print(f"   footprint: {fp.get('llm_calls')} calls, {fp.get('total_wh', 0):.2f} Wh, {run.get('duration_s', fp.get('duration_s', '?'))} s")
if show:
    print("   missed:")
    for e in must:
        if e["id"] not in hit_k:
            print(f"     {e['id']} {e['severite']:9} {e['fichier']}:{e['ligne']}  {e['desc']}")
    print("   traps hit:")
    for d, f in traps:
        print(f"     {f['severity']:8} {f['file']}:{f['line']} {f['rule']} [{f['source']}] {f['title'][:60]}  <- {d}")
    print("   outside the list:")
    for f in out_list:
        print(f"     {f['severity']:8} {f['file']}:{f['line']} {f['rule']} [{f['source']}] {f['title'][:70]}")
