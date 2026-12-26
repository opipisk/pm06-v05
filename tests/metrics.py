# Показатели SLA варианта 05 из журнала событий
import json, urllib.request
from datetime import datetime, timezone

with urllib.request.urlopen("http://127.0.0.1:5186/ops/events") as r:
    events = [json.loads(s) for s in r.read().decode("utf-8").splitlines() if s.strip()]

def t(ts):
    return datetime.strptime(ts[:19], "%Y-%m-%dT%H:%M:%S").replace(tzinfo=timezone.utc)

spisok = [(e["kind"], t(e["at"])) for e in events
          if e["kind"] in ("detected", "acknowledged", "restored")]

nomer = 0
for i, (k, v) in enumerate(spisok):
    if k != "detected":
        continue
    nomer += 1
    print(f"Обращение {nomer}: обнаружено {v:%H:%M:%S} UTC")
    for k2, v2 in spisok[i+1:]:
        if k2 == "acknowledged":
            print(f"  Время реакции: {(v2 - v).total_seconds()/60:.1f} мин (предел 15 мин)")
            break
    for k2, v2 in spisok[i+1:]:
        if k2 == "restored":
            print(f"  Время восстановления: {(v2 - v).total_seconds()/60:.1f} мин (предел 60 мин)")
            break