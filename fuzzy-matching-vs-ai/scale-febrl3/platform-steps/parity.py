"""Check that match_step.py (standard library only) matches ../scale.py on the test half:
same candidate pairs, same rules and fuzzy decisions, byte-identical LLM requests.
Run from this folder after a scale.py test run: python export_input.py && python parity.py"""
import glob, json, math, sys
import pandas as pd
sys.path.insert(0, "..")
import scale, match_step

out = match_step.transform(json.load(open("input.json"))["records"])
got = {(o["a"], o["b"]): o for o in out}
df = pd.read_csv(sorted(glob.glob("../decisions-test-run1-*.csv"))[0])
df["score"] = pd.to_numeric(df["score"], errors="coerce")
ref = {(r["a"], r["b"]): r for r in df.to_dict("records")}
print("candidate pairs:", len(got), "vs", len(ref), "| same set:", set(got) == set(ref))

stage_diff = sum(got[k]["stage"] != ref[k]["stage"] for k in got)
max_score = max(abs(got[k]["score"] - ref[k]["score"]) for k in got
                if got[k]["score"] is not None and not math.isnan(ref[k]["score"]))
to_ref = {"MATCH": "MATCH", "NO MATCH": "NO MATCH", "LLM": "REVIEW"}
decision_diff = sum(to_ref[got[k]["decision"]] != ref[k]["rules + fuzzy"] for k in got)
print("stage differences:", stage_diff, "| max score difference:", max_score, "| decision differences:", decision_diff)

d = scale.load()
rows = {r["rec_id"]: r for r in d[d["split"] == "test"].to_dict("records")}
rec = lambda r: {f: ("" if pd.isna(r[f]) else str(r[f]).strip()) for f in scale.FIELDS}
asks = [o for o in out if o["ask"]]
mismatch = sum(o["messages"][1]["content"] != json.dumps({"record_a": rec(rows[o["a"]]), "record_b": rec(rows[o["b"]])})
               or o["messages"][0]["content"] != scale.SYSTEM for o in asks)
print("pairs sent to the LLM:", len(asks), "| request mismatches:", mismatch, "| same schema:", match_step.SCHEMA == scale.SCHEMA)
