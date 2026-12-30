"""Usage: python3 reproduce.py daily.csv. No web or third-party dependencies."""
from datetime import date,timedelta
import csv,sys
with open(sys.argv[1],encoding="utf-8") as f: rows=list(csv.DictReader(f))
assert len(rows)==60
for goal in sorted({r["camera_date"] for r in rows}):
    g=date.fromisoformat(goal)
    raw={date.fromisoformat(r["day"]):r["reported_mm"] for r in rows if r["camera_date"]==goal}
    assert set(raw)=={g-timedelta(d) for d in range(1,31)}
    print(goal,[(n,sum(0.0 if raw[g-timedelta(k)]=="--" else float(raw[g-timedelta(k)]) for k in range(1,n+1))) for n in (1,3,7,14,30)])
