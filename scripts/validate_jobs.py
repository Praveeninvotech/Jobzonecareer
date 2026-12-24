import json, re, sys
from pathlib import Path
p=Path("data/jobs.json")
jobs=json.loads(p.read_text(encoding="utf-8"))
if not isinstance(jobs,list):
    raise SystemExit("data/jobs.json must contain a JSON array")
seen=set()
for i,j in enumerate(jobs):
    for key in ("id","title","company","location","experience","category","source_url","status"):
        if not j.get(key):
            raise SystemExit(f"Job #{i+1}: missing {key}")
    if j["id"] in seen:
        raise SystemExit(f"Duplicate job id: {j['id']}")
    seen.add(j["id"])
    if j["status"] not in ("draft","published"):
        raise SystemExit(f"Job {j['id']}: status must be draft or published")
    if not re.match(r"^https://",j["source_url"]):
        raise SystemExit(f"Job {j['id']}: source_url must use HTTPS")
print(f"Validated {len(jobs)} job records.")
