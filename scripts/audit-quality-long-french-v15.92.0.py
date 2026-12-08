#!/usr/bin/env python3
from pathlib import Path
import json,re,sys
root=Path(__file__).resolve().parents[1]; s=(root/'index.html').read_text(); i=s.index('const DATA=')+len('const DATA='); data,_=json.JSONDecoder().raw_decode(s[i:]); red=next(c for c in data['fr']['chapters'] if c['id']=='redaction'); qs={q.get('taxonomy',{}).get('id'):q for q in red['questions']}
checks={
 'production_long_filtre_sur_liste_blanche':"longWritingIds=new Set(['fr-redaction-q021','fr-redaction-q022','fr-redaction-q029'])" in s,
 'aucun_tirage_aleatoire_parmi_tous_les_written':"choose(['redaction'],1,q=>q.type==='written')" not in s,
 'q021_longueur_explicite':bool(re.search(r'120\s*(?:à|-|–)\s*150\s*mots',qs['fr-redaction-q021']['prompt'],re.I)),
 'q022_longueur_explicite':bool(re.search(r'100\s*(?:à|-|–)\s*130\s*mots',qs['fr-redaction-q022']['prompt'],re.I)),
 'q029_longueur_explicite':bool(re.search(r'100\s*(?:à|-|–)\s*130\s*mots',qs['fr-redaction-q029']['prompt'],re.I)),
 'deux_taches_documentaires_obligatoires':'fr_lecture_verifier' in s and 'fr_lecture_selectionner_source' in s,
 'correction_ia_obligatoire':'L’analyse IA est obligatoire' in s,
 'intitule_bloc_clarifie':'9 questions sur les méthodes d’écriture et 1 production écrite longue' in s,
 'footer_version':'Version <strong>15.92.0</strong>' in s,
}
for k,v in checks.items(): print(('OK ' if v else 'FAIL ')+k)
sys.exit(0 if all(checks.values()) else 1)
