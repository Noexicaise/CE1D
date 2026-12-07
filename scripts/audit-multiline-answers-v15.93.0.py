from pathlib import Path
import re, json
root=Path(__file__).resolve().parents[1]
s=(root/'index.html').read_text()
checks={
 'type text uses textarea': "if(q.type==='text')return `<div class=\"answer-entry short-answer\"" in s and '<textarea id=\"freeAnswer\" rows=\"4\"' in s,
 'numeric remains input': "if(q.type==='numeric')return `<div class=\"answer-entry\"" in s and '<input id=\"freeAnswer\" type=\"text\" inputmode=\"decimal\"' in s,
 'written remains textarea': "if(q.type==='written')" in s and '<textarea id="freeAnswer" rows="7"' in s,
 'multiline CSS present': '.short-answer textarea{' in s and 'white-space:pre-wrap' in s,
 'no global freeAnswer Enter suppression': not bool(re.search(r"(?:freeAnswer|\.answer-entry)[^\n]{0,180}keydown[^\n]{0,180}preventDefault",s)),
 'practice handler reads textarea value': "input.oninput=()=>{answer=input.value.trim();" in s,
 'exam handler reads textarea value': "input.oninput=()=>{examAnswers[qIndex]=input.value.trim()||null;};" in s,
 'AI receives full stored answer': "answer:String(answer||'')" in s,
 'footer version': 'Version <strong>15.93.0</strong>' in s,
 'manifest version': '"version": "15.93.0"' in (root/'manifest.webmanifest').read_text(),
 'service worker cache version': 'cap-ce1d-2027-v15-93-0' in (root/'service-worker.js').read_text(),
 'VERSION file': (root/'VERSION.txt').read_text().strip()=='15.93.0',
 'README retains historical entries': '## V15.92.0' in (root/'README.md').read_text() and '## V15.93.0' in (root/'README.md').read_text(),
 'changelog updated': '## V15.93.0' in (root/'CHANGELOG.md').read_text(),
}
for name,ok in checks.items(): print(('PASS' if ok else 'FAIL')+' — '+name)
print(f'\n{sum(checks.values())}/{len(checks)} checks passed')
if not all(checks.values()): raise SystemExit(1)
