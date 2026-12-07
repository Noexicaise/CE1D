#!/usr/bin/env python3
"""Contrôles ciblés d'alignement du lot mathématiques V16.3.0."""
import json, re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
s = (ROOT / 'index.html').read_text(encoding='utf-8')
m = re.search(r'<script>const DATA=(\{.*?\});const PROGRESS_KEY', s, re.S)
assert m, 'Objet DATA introuvable'
data = json.loads(m.group(1))
chapters = data['math']['chapters']
assert len(chapters) == 9, len(chapters)
questions = [q for c in chapters for q in c['questions']]
assert len(questions) == 285, len(questions)
q40 = next(q for q in questions if q.get('taxonomy', {}).get('id') == 'geometrie-q040')
assert 'Approfondissement complémentaire' in q40.get('taxonomy', {}).get('sourcePeriod', '')
assert q40.get('taxonomy', {}).get('learningStage') == 'practice'
# Check the corresponding selection exclusion remains in the source.
assert 'geometrie-q040' in s and 'practice-only' in s
# Read the literal transfer-activity object without evaluating application code.
start = s.index('const MATH_TRANSFER_ACTIVITIES=') + len('const MATH_TRANSFER_ACTIVITIES=')
end = s.index(';\nfunction mathLearningRouteH', start)
activities = json.loads(s[start:end])
assert 'Pythagore' in activities['geometrie']['scopeNote']
assert 'espérance' in activities['probabilites']['scopeNote']
assert 'À 37 élèves' in activities['calcul']['solution'] and 'À 38 élèves' in activities['calcul']['solution']
assert 'scopeNote?`<p class="math-transfer-scope"' in s
assert '.math-transfer-scope{' in s
print('PASS: 9 chapitres, 285 questions, Pythagore practice-only, 2 approfondissements balisés, comparaison tarifaire par tableau.')
