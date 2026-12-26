"""Count only public claims in the fixed 26 December snapshot."""
from collections import Counter
import csv
from pathlib import Path
with Path(__file__).with_name("tracker-counts.csv").open() as f:
    data=list(csv.DictReader(f))
assert len(data)==len(set(d["rank"] for d in data))==47
for top,expected in [(10,7),(50,20),(100,47)]:
    group=[r for r in data if int(r["rank"])<=top]
    assert len(group)==expected
    print(top,len(group),*(Counter(t[k] for t in group) for k in ("primary_credit","proof_format","outcome")))
