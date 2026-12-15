import json, re, hashlib, sys, pathlib

ROOT = pathlib.Path(__file__).parent
DOMAINS = {1: "Security Principles", 2: "Security Governance",
           3: "Identity and Access Management (IAM) Concepts",
           4: "Networking and Cloud Security Concepts",
           5: "Security Operations and Incident Response"}

def parse(path):
    dom, sub, out, cur, src = None, None, [], None, None
    def flush():
        nonlocal cur
        if cur:
            out.append(cur)
        cur = None
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.rstrip()
        if line.startswith("SRC: "):
            src = line[5:].strip(); continue
        if line.startswith("# D"):
            dom = int(line[3:]); continue
        if line.startswith("## "):
            flush(); sub = line[3:].strip(); continue
        if line.startswith("Q: "):
            flush(); cur = {**({"s": src} if src else {}), "d": dom, "t": sub, "q": line[3:].strip(), "o": [], "a": [], "e": ""}; continue
        if cur is None or not line.strip():
            continue
        if line.startswith("* ") or line.startswith("- "):
            if line.startswith("* "):
                cur["a"].append(len(cur["o"]))
            cur["o"].append(line[2:].strip()); continue
        if line.startswith("E: "):
            cur["e"] = line[3:].strip(); continue
        raise SystemExit(f"Unparsed line in {path.name}: {line!r}")
    flush()
    return out

import argparse
ap = argparse.ArgumentParser()
ap.add_argument("--exclude", nargs="*", default=[], help="bank file names to leave out")
ap.add_argument("--out", default="dist/CC Mock Exam.html")
args = ap.parse_args()

bank = []
for f in sorted((ROOT / "bank").glob("d*.txt")):
    if f.name in args.exclude:
        continue
    bank += parse(f)

errors, seen = [], set()
for q in bank:
    q["id"] = "q" + hashlib.sha1(q["q"].encode()).hexdigest()[:8]
    if q["id"] in seen: errors.append("dup " + q["q"])
    seen.add(q["id"])
    if len(q["o"]) != 4: errors.append(f"{len(q['o'])} options: {q['q']}")
    if not q["a"]: errors.append("no answer: " + q["q"])
    multi = "(Choose" in q["q"]
    if multi != (len(q["a"]) > 1): errors.append("multi mismatch: " + q["q"])
    if not q["e"]: errors.append("no explanation: " + q["q"])
    if len(set(o.lower() for o in q["o"])) != 4: errors.append("dup option: " + q["q"])
if errors:
    print("\n".join(errors)); sys.exit(1)

counts = {d: sum(1 for q in bank if q["d"] == d) for d in DOMAINS}
print("total", len(bank), counts, "multi", sum(len(q['a']) > 1 for q in bank), "practice-set", sum(1 for q in bank if q.get("s")))

html = (ROOT / "app.html").read_text(encoding="utf-8")
data = json.dumps(bank, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
html = html.replace("/*__BANK__*/[]", data)
out = ROOT / args.out
out.parent.mkdir(exist_ok=True)
out.write_text(html, encoding="utf-8")
print("wrote", out, out.stat().st_size, "bytes")
