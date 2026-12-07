from pathlib import Path
import re,json,subprocess,tempfile
b=Path(__file__).resolve().parents[1];s=(b/'index.html').read_text(encoding='utf-8')
assert '16.29.0' in s and 'courseExportBtn' in s and 'themeModeBtn' in s
m=re.search(r'const DATA=(\{)',s);assert m
st=m.start(1);q=esc=False;depth=0
for i,ch in enumerate(s[st:],st):
 if q:
  if esc:esc=False
  elif ch=='\\':esc=True
  elif ch=='"':q=False
 else:
  if ch=='"':q=True
  elif ch in '{[':depth+=1
  elif ch in '}]':
   depth-=1
   if depth==0:en=i+1;break
D=json.loads(s[st:en]);assert sum(len(v['chapters']) for k,v in D.items() if k!='taxonomy')==35
scripts=re.findall(r'<script(?:\s[^>]*)?>([\s\S]*?)</script>',s,re.I)
for i,src in enumerate(scripts):
 f=Path(tempfile.gettempdir())/f'cap1629-{i}.js';f.write_text(src);subprocess.run(['node','--check',str(f)],check=True)
manifest=json.loads((b/'manifest.webmanifest').read_text());assert manifest['version']=='16.29.0'
assert (b/'VERSION.txt').read_text().strip()=='16.29.0'
assert 'cap-ce1d-2027-v16-29-0' in (b/'service-worker.js').read_text()
assert 'AUDIT_THEORIE_TRANSVERSAL_V16.29.0.md' in (b/'README.md').read_text()
print(f'PASS: {len(scripts)} scripts, DATA JSON, 35 chapitres, thème, export, versions')
