#!/usr/bin/env python3
"""greenference data check. Exit 0 means every claim on the site has a source.

Origin: https://github.com/bboxy450/greenference (MIT). Keep the credit attached.
Policy: https://github.com/bboxy450/greenference/blob/main/ATTRIBUTION.md

  python3 check.py           structure: every fact cites a known source, no orphan sources
  python3 check.py --links   also fetch every source URL and report the ones that fail
"""
import json, sys, urllib.request, concurrent.futures as cf

d = json.load(open("site/data.json"))
src, errs, used = d["sources"], [], set()

def cite(where, ids):
    if not ids:
        errs.append(f"{where}: no source")
    for i in ids or []:
        used.add(i)
        if i not in src:
            errs.append(f"{where}: unknown source {i!r}")

for s in d["stats"]:
    for i in s["src"]:
        cite(f"stat {s['n']}", [i])
for name, c in d["charts"].items():
    cite(f"chart {name}", c["src"])
cite("advice", d["advice"]["src"])
seen = set()
for p in d["providers"]:
    pid = p["id"]
    if pid in seen:
        errs.append(f"{pid}: duplicate id")
    seen.add(pid)
    if p["grade"] not in {"A", "A-", "B+", "B", "B-", "C+", "C", "C-", "D+", "D", "D-", "F", "?"}:
        errs.append(f"{pid}: bad grade {p['grade']!r}")
    for axis in ("power", "disclosure"):
        if p[axis] not in {"good", "mixed", "poor", "unknown"}:
            errs.append(f"{pid}: bad {axis} {p[axis]!r}")
    for key in ("name", "serves", "kind", "verdict", "runs", "gaps"):
        if not p.get(key):
            errs.append(f"{pid}: missing {key}")
    if not p["facts"] and p["grade"] != "?":
        errs.append(f"{pid}: graded with no facts")
    if set(p["m"]) != {"em", "s3", "pue", "water", "req", "hourly", "gas"}:
        errs.append(f"{pid}: disclosure matrix row incomplete")
    for n, f in enumerate(p["facts"]):
        cite(f"{pid} fact {n + 1}", f["src"])
        if f["ev"] not in {"company", "press", "estimate"}:
            errs.append(f"{pid} fact {n + 1}: bad evidence tag {f['ev']!r}")
for r in d["per_query"]:
    cite(f"per_query {r['who']}", r["src"])
cite("routers", d["routers"]["src"])
cite("per_query_note", d["per_query_note_src"])
cite("grid", d["grid"]["src"])
for i in src:
    if i not in used:
        errs.append(f"source {i!r} is never cited")
    if not src[i][1].startswith("https://"):
        errs.append(f"source {i!r}: not an https URL")

if "--links" in sys.argv:
    def probe(item):
        i, (_, url) = item
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (link check)"})
        try:
            return i, urllib.request.urlopen(req, timeout=20).status
        except Exception as e:
            return i, getattr(e, "code", None) or type(e).__name__
    with cf.ThreadPoolExecutor(16) as ex:
        for i, status in ex.map(probe, src.items()):
            # 401/403/429 are sites refusing scripts, not dead links
            if status not in (200, 401, 403, 429):
                errs.append(f"link {i}: {status} {src[i][1]}")

print("\n".join(errs) or f"ok: {len(d['providers'])} providers, {len(src)} sources, all facts cited")
sys.exit(1 if errs else 0)
