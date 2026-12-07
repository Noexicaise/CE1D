from pathlib import Path
import json, re, subprocess, sys
ROOT=Path(__file__).resolve().parents[1]
s=(ROOT/'index.html').read_text(encoding='utf-8')
checks=[]
def check(name, ok):
    checks.append((name,bool(ok)))
# Extract the DATA JSON literal safely, respecting quoted strings.
start=s.index('const DATA=')+len('const DATA='); depth=0; quoted=False; escaped=False; end=None
for i in range(start,len(s)):
    c=s[i]
    if quoted:
        if escaped: escaped=False
        elif c=='\\': escaped=True
        elif c=='"': quoted=False
    else:
        if c=='"': quoted=True
        elif c in '{[': depth+=1
        elif c in '}]':
            depth-=1
            if depth==0: end=i+1; break
D=json.loads(s[start:end])
ch=next(c for c in D['nl']['chapters'] if c['id']=='present')
sec=ch['lessonSections'][3]
check('Tableau des trois verbes irréguliers', all(v in sec['body'] for v in ['zijn','hebben','gaan','verb-table']))
check('Quatre personnes présentées', all(x in sec['body'] for x in ['ik','jij','hij / zij','wij']))
check('Titre sans préfixe numérique dans les données', not re.match(r'^\s*\d+[.)]\s*',sec['title']))
check('Numéro vert conservé dans le rendu', 'lesson-step-number' in s and 'String(i+1).padStart' in s)
check('Préfixe retiré à l’affichage', r'replace(/^\\s*\\d+[.)]\\s*/, "")' in s)
report=s[s.index('function printReport(weekly=false){'):s.index('function renderStudentFeatures()')]
check('Export parent autonome et imprimable', all(x in report for x in ['<head>','<style>','<body>','window.print()']))
check('Styles V16.29 absents du document de rapport', 'achievement-grid' not in report and 'theme system' not in report)
check('Bilan hebdomadaire distinct du cumul global', 'Chapitres travaillés' in s and 'Temps par matière' in s)
check('Prévention débordements ressources', '.geo-workshop a' in s and 'overflow-wrap:anywhere' in s)
check('Pied de page version 16.30.0', 'Version <strong>16.30.0</strong>' in s)
check('README et CHANGELOG versionnés', 'Version 16.30.0' in (ROOT/'README.md').read_text() and '16.30.0' in (ROOT/'CHANGELOG.md').read_text())
check('VERSION/manifest/service worker synchronisés', (ROOT/'VERSION.txt').read_text().strip()=='16.30.0' and json.loads((ROOT/'manifest.webmanifest').read_text())['version']=='16.30.0' and 'v16-30-0' in (ROOT/'service-worker.js').read_text())
# Syntax-check each inline JS block with Node.
blocks=re.findall(r'<script(?:\s[^>]*)?>(.*?)</script>',s,re.S|re.I)
for i,src in enumerate(blocks):
    f=Path(f'/tmp/capce1d-v1630-{i}.js'); f.write_text(src,encoding='utf-8')
    r=subprocess.run(['node','--check',str(f)],capture_output=True,text=True)
    check(f'Syntaxe JavaScript bloc {i+1}',r.returncode==0)
print('\n'.join(('PASS' if ok else 'FAIL')+' — '+name for name,ok in checks))
if not all(ok for _,ok in checks): sys.exit(1)
print(f'\n{len(checks)}/{len(checks)} contrôles réussis.')
