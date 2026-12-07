const fs=require('fs');
const src=fs.readFileSync(require('path').join(__dirname,'..','index.html'),'utf8');
const checks=[
 ['fonction filtre les maîtrises par défaut',/function weakChapterCandidates\(options=\{\}\)[\s\S]*?if\(!includeMastered&&c\.mastered\)return;/.test(src)],
 ['option explicite includeMastered',/const includeMastered=!!options\.includeMastered/.test(src)],
 ['non commencé prioritaire',/if\(a\.average===null&&b\.average!==null\)return -1;/.test(src)],
 ['tri des scores faibles',/return \(a\.average\?\?0\)-\(b\.average\?\?0\)/.test(src)],
 ['aucun candidat ne déclenche un message explicite',/Toutes les compétences suivies sont confirmées\. Choisis une matière pour entretenir tes acquis\./.test(src)],
 ['plus de repli sur le candidat maîtrisé',/const target=candidates\[0\];currentSubject=target\.subject;currentChapter=target\.chapter;/.test(src)&&!/candidates\.find\(x=>!x\.mastered\)\|\|candidates\[0\]/.test(src)],
 ['accueil cohérent avec les compétences suivies',/Toutes les compétences actuellement suivies sont confirmées\. Tu peux choisir un chapitre pour entretenir tes acquis\./.test(src)]
];
let failed=0;for(const [name,ok] of checks){console.log(`${ok?'PASS':'FAIL'} ${name}`);if(!ok)failed++;}
if(failed)process.exit(1);console.log(`${checks.length}/${checks.length} contrôles réussis`);
