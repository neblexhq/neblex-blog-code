import csv, sys, json; sys.path.insert(0, "..")
import pipeline as p   # frozen; reads accounts.csv and answer_key.csv from this folder
from collections import Counter
rows = list(csv.DictReader(open("records.csv"))); dom = {a["account_id"]: a["domain"] for a in p.ACC}
res = p.run(rows, "all three"); T = {"without": Counter(), "with": Counter()}; out = []
def mark(want, got): return "right" if got == want else "review" if got == p.REVIEW else "wrong"
for r in rows:
    d, by = res[r["id"]]; k = p.KEY[r["id"]]; want = p.REVIEW if k["account"] == "UNSURE" else k["account"]
    a = d.get("account", p.REVIEW); b = a
    if by.get("account") in ("fuzzy", "llm") and a in dom and r["email"].split("@")[-1].lower() != dom[a]: b = p.REVIEW
    T["without"][mark(want, a)] += 1; T["with"][mark(want, b)] += 1
    out.append([r["id"], r["company"], k["why"], want, a, by.get("account"), b])
    if mark(want, a) != "right" or a != b: print(*out[-1], sep=" | ")
print({k: dict(v) for k, v in T.items()}, "LLM calls", p.calls["all three"], "by layer", dict(Counter(o[5] for o in out)))
json.dump(out, open("answers-%s.json" % p.time.strftime("%H%M%S"), "w"), indent=0)
