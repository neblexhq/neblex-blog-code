import json
def transform(item):
    d = item["decision"]
    layer = item["stage"]
    if item.get("ask"):
        layer = "llm"
        try:
            ans = json.loads(item.get("answer") or "{}").get("answer", "UNSURE")
        except ValueError:
            ans = "UNSURE"
        d = {"SAME": "MATCH", "DIFFERENT": "NO MATCH"}.get(ans, "REVIEW")
    elif layer == "fuzzy":
        layer = "fuzzy"
    checked = "REVIEW" if d == "MATCH" and layer != "rules" and not item["second_field"] else d
    return {"a": item["a"], "b": item["b"], "layer": layer, "all_three": d, "all_three_second_field": checked}
