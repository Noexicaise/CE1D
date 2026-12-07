#!/usr/bin/env python3
import re, zipfile, json, sys
p=sys.argv[1]
with zipfile.ZipFile(p) as z:
 bad=z.testzip(); assert bad is None, bad
 s=z.read('index.html').decode('utf-8')
 assert s.count('id:"fr-info-')==12
 assert 'type:"written",prompt:"Explique pourquoi le projet' in s
 assert 'type:"written",prompt:"Propose une organisation compatible' in s
 assert 'Version <strong>15.80.0</strong>' in s
 assert z.read('VERSION.txt').decode().strip()=='15.80.0'
 assert json.loads(z.read('manifest.webmanifest'))['version']=='15.80.0'
 assert 'v15-80-0' in z.read('service-worker.js').decode()
 print('ZIP_OK',len(z.namelist()),'files; 12 dossier questions; 2 written; version metadata OK')
