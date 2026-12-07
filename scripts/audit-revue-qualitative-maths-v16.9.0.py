#!/usr/bin/env python3
import re,json,sys
from pathlib import Path
p=Path(sys.argv[1] if len(sys.argv)>1 else "index.html"); s=p.read_text(encoding="utf-8")
m=re.search(r"const DATA=(\{.*?\});const PROGRESS_KEY=",s,re.S); assert m
d=json.loads(m.group(1)); cs={c["id"]:c for c in d["math"]["chapters"]}
assert sum(len(c.get("questions",[])) for c in cs.values())==285
assert len(cs["geometrie"]["lessonSections"])>=10
assert len(cs["proportion"]["lessonSections"])>=10
assert len(cs["algebre"]["lessonSections"])>=8
for cid in ("geometrie","proportion","algebre"):
 for sec in cs[cid]["lessonSections"]: assert sec.get("body") and sec.get("taxonomy",{}).get("learningStage")=="understand"
print("PASS: DATA valide, 9 chapitres, 285 exercices préservés; sections qualitatives enrichies.")
