"""Rank a JSON array of observed notes. No network access or external packages."""
import json
import re
import sys
from decimal import Decimal

def count(value):
    raw = str(value).strip().lower().replace("，", ",")
    match = re.fullmatch(r"(\d{1,3}(?:,\d{3})+|\d+)(\.\d+)?\s*([万千亿wk]?)(\+?)", raw)
    if not match:
        return None, False
    whole, fraction, unit, plus = match.groups()
    if fraction and not unit:
        return None, False
    number = Decimal(whole.replace(",", "") + (fraction or ""))
    factor = {"":1,"万":10000,"w":10000,"千":1000,"k":1000,"亿":100000000}[unit]
    return int(number * factor), bool(unit or plus)

def rank(rows):
    seen, excluded = {}, []
    for row in rows:
        if row.get("type") == "video":
            continue
        key = str(row.get("id") or "").strip()
        if not key or row.get("type") != "image":
            excluded.append(key)
            continue
        likes, approx = count(row.get("likes"))
        if key in seen and (seen[key] is not None or likes is None):
            continue
        item = {k: row[k] for k in ("title", "type", "likes", "url") if k in row}
        seen[key] = None if likes is None else dict(item, id=key, like_count=likes, approximate=approx)
    valid = sorted((r for r in seen.values() if r), key=lambda r: -r["like_count"])
    return dict(images=len(seen), comparable=len(valid), excluded=excluded,
                missing=[k for k, v in seen.items() if v is None],
                tied_at_cutoff=len(valid)>10 and valid[9]["like_count"]==valid[10]["like_count"],
                top=valid[:10])

if __name__ == "__main__":
    with open(sys.argv[1], encoding="utf-8") as source:
        print(json.dumps(rank(json.load(source)), ensure_ascii=False, indent=2))
