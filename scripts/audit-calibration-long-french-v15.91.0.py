#!/usr/bin/env python3
from pathlib import Path
import json,re,sys,collections
root=Path(__file__).resolve().parents[1]; s=(root/'index.html').read_text()
i=s.index('const DATA=')+len('const DATA='); data,_=json.JSONDecoder().raw_decode(s[i:]); ch={c['id']:c for c in data['fr']['chapters']}
checks={
 'selection_stratifiee_presente':'const balancedPick=(items,n)=>' in s,
 'niveaux_1_2_3_consideres':'byLevel=[1,2,3]' in s and 'for(const level of [1,2,3])' in s,
 'ecoute_10':'choose([\'ecoute\'],10)' in s,
 'fiction_6_stratifiee':'balancedPick(fictionFresh.length>=6?fictionFresh:fictionQuestions,6)' in s,
 'lecture_4':'choose([\'lecture\'],4)' in s,
 'taches_documentaires_imposees':"fr_lecture_verifier" in s and "fr_lecture_selectionner_source" in s,
 'dossier_autres_questions_stratifiees':'balancedPick(otherDossierQuestions' in s,
 'langue_4':'choose([\'organisation\',\'vocabulaire\'],4)' in s,
 'une_redaction_longue':'choose([\'redaction\'],1,q=>q.type===\'written\')' in s,
 'neuf_exercices_preparatoires':'choose([\'redaction\'],9,q=>q.type!==\'written\')' in s,
 'correction_ia_obligatoire':'L’analyse IA est obligatoire' in s,
 'deux_blocs_100_minutes':'100*60*1000' in s,
 'version_footer':'Version <strong>15.91.0</strong>' in s,
}
for k,v in checks.items(): print(('OK ' if v else 'FAIL ')+k)
for cid in ['ecoute','lecture','organisation','vocabulaire','redaction']:
 qs=ch[cid]['questions']; print(f"BANQUE {cid}: {len(qs)} questions; difficultés {dict(collections.Counter(q.get('difficulty',q.get('taxonomy',{}).get('level')) for q in qs))}")
sys.exit(0 if all(checks.values()) else 1)
