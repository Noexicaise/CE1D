#!/usr/bin/env python3
import json, pathlib
root=pathlib.Path(__file__).resolve().parents[1]
m=json.loads((root/"assets/official/language-supports/manifest.json").read_text(encoding="utf-8"))
items=[x for x in m["items"] if x.get("subject") in ("math","science")]
missing=[x["src"] for x in items if not (root/x["src"]).is_file() or (root/x["src"]).stat().st_size==0]
print(f"{len(items)} pages ; {len(missing)} fichier(s) manquant(s)")
if missing: raise SystemExit("\n".join(missing))
