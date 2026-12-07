#!/usr/bin/env python3
from pathlib import Path
import json, re, sys
root=Path(__file__).resolve().parents[1]
s=(root/"index.html").read_text()
i=s.index("const DATA=")+len("const DATA=")
data,_=json.JSONDecoder().raw_decode(s[i:])
chap={c["id"]:c for c in data["fr"]["chapters"]}
checks={
"banque_redaction_au_moins_9_non_redigees":sum(q.get("type")!="written" for q in chap["redaction"]["questions"])>=9,
"banque_redaction_au_moins_1_redigee":sum(q.get("type")=="written" for q in chap["redaction"]["questions"])>=1,
"niveaux_1_2_3_en_ecoute":all(any(q.get("difficulty")==d for q in chap["ecoute"]["questions"]) for d in (1,2,3)),
"niveaux_1_2_3_en_lecture":all(any(q.get("difficulty")==d for q in chap["lecture"]["questions"]) for d in (1,2,3)),
"niveaux_1_2_3_en_redaction":all(any(q.get("difficulty")==d for q in chap["redaction"]["questions"]) for d in (1,2,3)),
"10_questions_ecoute": "choose(['ecoute'],10)" in s,
"6_questions_fiction": "slice(0,6)" in s and "selectedFiction" in s,
"4_questions_lecture": "choose(['lecture'],4)" in s,
"deux_taches_dossier_imposees": "fr_lecture_verifier" in s and "fr_lecture_selectionner_source" in s,
"4_questions_langue": "choose(['organisation','vocabulaire'],4)" in s,
"1_tache_redaction_longue": "choose(['redaction'],1,q=>q.type==='written')" in s,
"9_taches_redaction_ciblees": "choose(['redaction'],9,q=>q.type!=='written')" in s,
"validation_ia_obligatoire": "L’analyse IA est obligatoire" in s,
"audio_masque_examen": "frenchListeningHTML(q,true)" in s,
}
for k,v in checks.items(): print(("OK" if v else "FAIL")+" "+k)
print(f"Banques: écoute={len(chap['ecoute']['questions'])}, lecture={len(chap['lecture']['questions'])}, rédaction={len(chap['redaction']['questions'])}")
sys.exit(0 if all(checks.values()) else 1)
