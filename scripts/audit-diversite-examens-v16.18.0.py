from pathlib import Path
import re, json
ROOT=Path(__file__).resolve().parents[1]
s=(ROOT/"index.html").read_text(encoding="utf-8")
tests={
 "version footer": "Version <strong>16.18.0</strong>" in s,
 "French fresh candidate selection": "verificationCandidates.find(q=>!recent.has(q.questionId))||verificationCandidates[0]" in s,
 "source fresh candidate selection": "sourceSelectionCandidates.find(q=>!recent.has(q.questionId))||sourceSelectionCandidates[0]" in s,
 "history capped at five": "p.examQuestionHistory=p.examQuestionHistory.slice(-5)" in s,
 "recent two used for standard exams": "recentExamIdsForSubject(subject,2)" in s,
 "practice-only exclusion remains": 'q?.taxonomy?.examEligibility!=="practice-only"' in s,
 "manifest version": json.loads((ROOT/"manifest.webmanifest").read_text())["version"]=="16.18.0",
 "service worker cache": "cap-ce1d-2027-v16-18-0" in (ROOT/"service-worker.js").read_text(),
}
for name,ok in tests.items(): print(("PASS" if ok else "FAIL")+" — "+name)
if not all(tests.values()): raise SystemExit(1)
print(f"{sum(tests.values())}/{len(tests)} contrôles réussis")
