#!/usr/bin/env python3
"""Contrôles pré-livraison Cap CE1D 2027. Usage: python scripts/quality-check.py"""
from pathlib import Path
import json, re, sys, random, collections, math
ROOT = Path(__file__).resolve().parents[1]
HTML = (ROOT / 'index.html').read_text(encoding='utf-8')
VERSION = (ROOT / 'VERSION.txt').read_text(encoding='utf-8').strip()

def extract_data(src):
    start = src.index('const DATA=') + len('const DATA=')
    depth = 0; in_string = False; escaped = False
    for i in range(start, len(src)):
        c = src[i]
        if in_string:
            if escaped: escaped = False
            elif c == '\\': escaped = True
            elif c == '"': in_string = False
        else:
            if c == '"': in_string = True
            elif c in '{[': depth += 1
            elif c in '}]':
                depth -= 1
                if depth == 0:
                    return json.loads(src[start:i+1])
    raise ValueError('Objet DATA introuvable ou incomplet')

def frac(value):
    m = re.fullmatch(r'\s*(\d+)\s*/\s*(\d+)\s*', str(value))
    if not m or int(m.group(2)) == 0: return None
    from fractions import Fraction
    return Fraction(int(m.group(1)), int(m.group(2)))

def main():
    data = extract_data(HTML)
    expected = {'fr':199, 'math':258, 'sci':152, 'nl':226}
    errors=[]; warnings=[]; counts={}; all_ids=[]; prompts=[]; mcq=[]
    for subject, expected_count in expected.items():
        chapters=data.get(subject,{}).get('chapters',[])
        questions=[q for ch in chapters for q in ch.get('questions',[])]
        counts[subject]=len(questions)
        if len(questions)!=expected_count: errors.append(f'{subject}: {len(questions)} questions au lieu de {expected_count}')
        for q in questions:
            qid=q.get('taxonomy',{}).get('id') or q.get('id')
            if qid: all_ids.append(qid)
            prompt=re.sub(r'\s+',' ',re.sub('<[^>]+>',' ',str(q.get('prompt','')))).strip().lower()
            if prompt: prompts.append((subject,qid,prompt))
            choices=q.get('choices') or []
            typ=q.get('type') or q.get('taxonomy',{}).get('exerciseType') or 'choice'
            if typ in ('choice','multi') and choices:
                ans=q.get('answer')
                if typ=='choice' and (not isinstance(ans,int) or ans<0 or ans>=len(choices)):
                    errors.append(f'{qid}: index de bonne réponse invalide ({ans})')
                mcq.append((q,choices,typ))
                norms=[str(x).strip().casefold() for x in choices]
                if len(norms)!=len(set(norms)): errors.append(f'{qid}: options identiques')
                # Pour un QCM simple, seule une option équivalente à la bonne réponse crée une ambiguïté.
                # Pour un QCM multiple, plusieurs formes équivalentes peuvent être intentionnelles.
                if typ=='choice':
                    answer_value=choices[ans] if isinstance(ans,int) and 0<=ans<len(choices) else None
                    fa=frac(answer_value) if answer_value is not None else None
                    if fa is not None:
                        for j,option in enumerate(choices):
                            if j!=ans and frac(option)==fa: errors.append(f'{qid}: distracteur équivalent à la bonne réponse ({answer_value} / {option})')
    fractions_chapter=next((ch for ch in data.get('math',{}).get('chapters',[]) if ch.get('id')=='fractions'),None)
    if not fractions_chapter or any(q.get('taxonomy',{}).get('socleDomain')!='Grandeurs' for q in fractions_chapter.get('questions',[])): errors.append('Les questions du chapitre Fractions ne sont pas toutes classées dans Grandeurs (G2)')
    step_item=[q for ch in data.get('math',{}).get('chapters',[]) for q in ch.get('questions',[]) if q.get('taxonomy',{}).get('id')=='math-nombres-livret1-steps-001']
    if len(step_item)!=1 or step_item[0].get('type')!='written' or step_item[0].get('points')!=2 or sum(r.get('points',0) for r in step_item[0].get('rubric',[]))!=2: errors.append('Calcul rédigé du livret 1 invalide ou barème incohérent')
    duplicates=[x for x,n in collections.Counter(all_ids).items() if n>1]
    if duplicates: errors.append(f'{len(duplicates)} identifiants de question dupliqués: {duplicates[:8]}')
    prompt_counts=collections.Counter(p for _,_,p in prompts)
    dup_prompts=[p for p,n in prompt_counts.items() if n>1]
    if dup_prompts: warnings.append(f'{len(dup_prompts)} consignes identiques détectées (à examiner, pas forcément fautives)')
    # Simulation de positions affichées pour contrôler le brassage et l'absence de biais systématique.
    rng=random.Random(1550); display=collections.defaultdict(collections.Counter)
    for q,choices,typ in mcq:
        order=list(range(len(choices)))
        norm=[str(x).strip().casefold() for x in choices]
        preserve=(len(norm)>=2 and all(re.fullmatch('[a-d]',x) for x in norm)) or any(x in ('elles sont égales','elles sont egales','aucune de ces réponses','aucune de ces reponses') for x in norm)
        if preserve: continue
        for _ in range(500):
            trial=order[:];rng.shuffle(trial)
            if typ=='choice': display[len(choices)][trial.index(q['answer'])]+=1
            else:
                for a in q.get('answer',[]): display[len(choices)][trial.index(a)]+=1
    for option_count,counts_by_position in display.items():
        values=[counts_by_position[i] for i in range(option_count)]
        if len(values)>1 and max(values)/max(1,min(values))>1.3:
            warnings.append(f'positions simulées déséquilibrées pour {option_count} options: {dict(counts_by_position)}')
    if not re.search(rf'Version <strong>{re.escape(VERSION)}</strong>',HTML): errors.append('Pied de page incohérent avec VERSION.txt')
    readme=(ROOT/'README.md').read_text(encoding='utf-8')
    changelog=(ROOT/'CHANGELOG.md').read_text(encoding='utf-8')
    manifest=(ROOT/'manifest.webmanifest').read_text(encoding='utf-8')
    sw=(ROOT/'service-worker.js').read_text(encoding='utf-8')
    if f'V{VERSION}' not in readme: errors.append('README sans version courante')
    if f'## V{VERSION}' not in changelog: errors.append('CHANGELOG sans entrée courante')
    if f'v{VERSION.replace(".","-")}' not in sw: errors.append('Cache service worker incohérent')
    if 'serviceWorker.register' not in HTML: errors.append('Enregistrement du service worker absent')
    if 'function questionChoiceOrder' not in HTML: errors.append('Mélange QCM absent')
    if 'examAiScores' not in HTML or 'examSet[qIndex]?.type===\'written\'&&examAiScores[qIndex]==null' not in HTML: errors.append('Analyse IA obligatoire absente du parcours examen')
    if 'earned=Math.max(0,Math.min(max,Number(examAiScores[i])||0))' not in HTML: errors.append('Score examen des réponses construites non lié à l’estimation IA')
    if 'math-nombres-livret1-steps-001' not in HTML: errors.append('Calcul rédigé sans calculatrice absent du livret 1')
    if 'function mathExamTemplateKey' not in HTML or 'templateRepeat' not in HTML: errors.append('Détection des modèles de questions redondants absente')
    if 'Auto-évaluation informative' not in HTML or 'les cases cochées ne rapportent aucun point' not in HTML: errors.append('Auto-évaluation informative absente ou ambiguë')
    if "scoringSource:'ai'" not in HTML or 'analyse ia obligatoire' not in HTML.lower(): errors.append('Attribution IA des points pour les réponses construites absente')
    if 'feedback.criteria.reduce((sum: number, c: any) => sum + c.suggested_points, 0)' not in (ROOT/'supabase/functions/correct-writing/index.ts').read_text(encoding='utf-8'): errors.append('Score serveur non calculé depuis les critères IA')
    if 'beforeunload' not in HTML or 'function persistExamDraft' not in HTML or 'function resumeExamDraft' not in HTML: errors.append('Sauvegarde/reprise examen incomplète')
    for qid, expected_answer in [('fractions-q003', 0), ('fractions-q007', 2)]:
        found=[q for subject in data.values() for chapter in subject.get('chapters',[]) for q in chapter.get('questions',[]) if q.get('taxonomy',{}).get('id')==qid]
        if len(found)!=1 or found[0].get('answer')!=expected_answer or 'irréductible' not in found[0].get('prompt','').lower(): errors.append(f'QCM ambigu {qid} non corrigé')
    edge=(ROOT/'supabase/functions/correct-writing/index.ts').read_text(encoding='utf-8')
    for token in ['APP_ORIGIN','criterion_id','OPENAI_API_KEY']:
        if token not in edge: errors.append(f'Fonction Edge : élément manquant {token}')
    for token in ['consume_correct_writing_quota','CORRECT_WRITING_DAILY_LIMIT','SUPABASE_SERVICE_ROLE_KEY']:
        if token in edge: errors.append(f'Fonction Edge : ancienne dépendance au quota encore présente ({token})')
    if '"name"' not in manifest: errors.append('Manifest web invalide')
    try:
        if json.loads(manifest).get('version') != VERSION: errors.append('Version du manifest incohérente')
    except Exception: errors.append('Manifest JSON invalide')
    print(f'Version: {VERSION}')
    print(f'Questions: {sum(counts.values())} / {sum(expected.values())} — {counts}')
    print(f'QCM contrôlés: {len(mcq)}')
    print('Positions simulées par nombre de choix: '+str({n:dict(c) for n,c in display.items()}))
    print(f'Identifiants uniques: {len(all_ids)}')
    for w in warnings: print('AVERTISSEMENT:',w)
    for e in errors: print('ERREUR:',e)
    if errors: return 1
    print('Contrôles qualité: OK')
    return 0
if __name__=='__main__': sys.exit(main())
