import csv
from pathlib import Path
rows = list(csv.DictReader(open(Path(__file__).with_name("risks.csv"))))
for r in rows:
    r["score"] = int(r["likelihood"]) * int(r["impact"])
    r["level"] = "HIGH" if r["score"] >= 15 else "MEDIUM" if r["score"] >= 8 else "LOW"
print(f"{'THREAT':28}{'SCORE':6}{'LEVEL':8}MITIGATION")
for r in sorted(rows, key=lambda r: -r["score"]):
    print(f"{r['threat']:28}{r['score']:<6}{r['level']:8}{r['mitigation']}")
