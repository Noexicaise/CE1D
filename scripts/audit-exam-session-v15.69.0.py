#!/usr/bin/env python3
"""Static regression audit for exam-session persistence and lifecycle (V15.69.0)."""
from pathlib import Path
import re, json
ROOT=Path(__file__).resolve().parents[1]
html=(ROOT/'index.html').read_text(encoding='utf-8')
checks={
 'draft is profile-scoped':'function examDraftKey()' in html and "cap-ce1d-exam-draft:" in html,
 'draft writes version marker':'version:1,subject:currentSubject' in html,
 'draft persists answers':'answers:examAnswers' in html,
 'draft persists AI scores':'aiScores:examAiScores' in html,
 'draft persists rubric selections':'rubrics:examRubricSelections' in html,
 'draft persists question index':'index:qIndex' in html,
 'draft persists remaining time':'remainingMs:examAtBreak?0:Math.max(0,examEnd-Date.now())' in html,
 'break state persists':'atBreak:examAtBreak' in html,
 'draft reader validates subject':'!d.subject' in html,
 'draft reader validates all array lengths':'d.answers.length!==n||d.rubrics.length!==n||d.aiScores.length!==n' in html,
 'draft reader validates index bounds':'Number(d.index)>=n' in html,
 'resume restores subject and question set':'currentSubject=d.subject;currentChapter=d.chapter;examSet=d.examSet' in html,
 'resume restores timer':'examEnd=Date.now()+Math.max(0,Number(d.remainingMs' in html,
 'resume restores break screen':'if(examAtBreak)renderOfficialBreak()' in html,
 'visibility hide saves exam draft':'if(document.hidden)persistExamDraft()' in html,
 'pagehide saves draft before closing session':'window.addEventListener("pagehide",()=>{persistExamDraft();closeSession()})' in html,
 'beforeunload warns during exam':'if(examMode){persistExamDraft();event.preventDefault()' in html,
 'quit flow explicitly saves and stops timer':'persistExamDraft();clearInterval(examTicker);examMode=false' in html,
 'starting a new exam protects existing draft':'Un brouillon d’examen existe déjà' in html,
 'normal completion clears draft':'if(!examMode)return;examMode=false;clearExamDraft()' in html,
 'written answer still requires AI score':'examAiScores[qIndex]==null' in html,
 'self-assessment does not score written answers':"if(q.type==='written'){earned=Math.max(0,Math.min(max,Number(examAiScores[i])||0));}" in html,
}
for label,ok in checks.items(): print(('PASS' if ok else 'FAIL')+' '+label)
print(f'RESULT {sum(checks.values())}/{len(checks)}')
if not all(checks.values()): raise SystemExit(1)
