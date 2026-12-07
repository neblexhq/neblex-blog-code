import json, pandas as pd, sys
sys.path.insert(0, "..")
import scale
df = scale.load(); d = df[df["split"] == "test"]
recs = [{"rec_id": r["rec_id"], **{f: ("" if pd.isna(r[f]) else str(r[f]).strip()) for f in scale.FIELDS}} for r in d.to_dict("records")]
json.dump({"records": recs}, open("input.json", "w"))
print(len(recs))
