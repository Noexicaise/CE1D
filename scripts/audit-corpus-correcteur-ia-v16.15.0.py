#!/usr/bin/env python3
"""Validation structurelle du corpus de référence du correcteur IA."""
import json, csv, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parents[1]
source = ROOT / 'CORPUS_REFERENCE_CORRECTEUR_IA_V16.15.0.json'
data = json.loads(source.read_text(encoding='utf-8'))
assert data['version'] == '16.15.0'
assert data['status'] == 'non_validated_by_teacher'
assert len(data['cases']) == 12
ids = [c['case_id'] for c in data['cases']]
assert len(ids) == len(set(ids)), 'Identifiants de cas dupliqués'
for case in data['cases']:
    assert case['question_id'] and case['competency'] and case['student_response'].strip()
    assert len(case['expected_criteria']) > 0
    assert all(isinstance(x, int) and x >= 0 for x in case['expected_criteria'])
    assert sum(case['expected_criteria']) == case['expected_score'], case['case_id']
    assert case['profile'] and case['rationale']
# Export CSV for teacher review
out = ROOT / 'MATRICE_CORPUS_CORRECTEUR_IA_V16.15.0.csv'
with out.open('w', newline='', encoding='utf-8-sig') as f:
    w = csv.writer(f, delimiter=';')
    w.writerow(['case_id','question_id','competency','profile','expected_score','criteria_points','teacher_validation','notes'])
    for c in data['cases']:
        w.writerow([c['case_id'],c['question_id'],c['competency'],c['profile'],c['expected_score'],','.join(map(str,c['expected_criteria'])),'À valider',''])
print(f"PASS: {len(data['cases'])} cas, identifiants uniques, scores égaux à la somme des critères.")
print(f"Corpus: {source}")
print(f"Matrice: {out}")
