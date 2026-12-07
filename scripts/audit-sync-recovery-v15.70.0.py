#!/usr/bin/env python3
from pathlib import Path
import re, json, subprocess, sys
ROOT=Path(__file__).resolve().parents[1]
html=(ROOT/"index.html").read_text(encoding="utf-8")
checks=[]
def check(name, ok):
    checks.append((name,bool(ok)))
check("fusion du cache conditionnée à l'UUID du profil", 'profiles.find(p=>p.id===studentId)' in html)
check("aucun rapprochement de profils par nom", 'profiles.find(p=>p.name===studentId)' not in html)
check("fusion locale/cloud appliquée au compte élève", 'mergeCachedStudentData(ownStudent.id,record?.progress,record?.usage)' in html)
check("fusion locale/cloud appliquée à chaque profil parent", 'mergeCachedStudentData(student.id,record?.progress,record?.usage)' in html)
check("progression fusionnée réécrite pour le compte élève", 'from("student_progress").update({progress:recovered.progress' in html)
check("progression fusionnée réécrite pour le compte parent", 'from("student_progress").upsert({student_id:student.id,progress:recovered.progress' in html)
check("dédoublonnage respecte les identifiants d'essai", 'x.id?"id:"+x.id' in html)
check("dédoublonnage différencie réponses et examens", 'JSON.stringify(x.answers||[])' in html and 'x.exam===true?"exam":"practice"' in html)
check("champs de progression additionnels conservés", "return {...a,...b,attempts:" in html)
check("critères de réussite conservés dans la fusion", 'achievementCriteria:[...criteriaMap.values()]' in html)
check("validations humaines conservées dans la fusion", 'humanValidations' in html)
check("totaux d'usage fusionnés sans addition aveugle", 'Math.max(a.seconds||0,b.seconds||0)' in html)
check("sessions d'usage plafonnées", '.slice(0,200)' in html)
check("déconnexion parent vide le cache familial local", 'Déconnecté. Le cache familial de cet appareil a été vidé.' in html)
check("déconnexion élève vide le cache de session", 'localStorage.removeItem(PROGRESS_KEY);localStorage.removeItem(USAGE_KEY);' in html)
check("sauvegarde cloud garde un horodatage", 'updated_at:new Date().toISOString()' in html)
check("version pied de page 15.70.0", 'Version <strong>15.70.0</strong>' in html)
check("service worker cache 15.70.0", 'cap-ce1d-2027-v15-70-0' in (ROOT/"service-worker.js").read_text())
check("manifest version 15.70.0", json.loads((ROOT/"manifest.webmanifest").read_text())["version"]=="15.70.0")
for name,ok in checks: print(("OK" if ok else "FAIL")+" - "+name)
print(f"Résultat : {sum(ok for _,ok in checks)}/{len(checks)}")
sys.exit(0 if all(ok for _,ok in checks) else 1)
