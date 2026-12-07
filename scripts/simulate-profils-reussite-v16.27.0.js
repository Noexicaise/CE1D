const fs=require('fs'),vm=require('vm'),src=fs.readFileSync(__dirname+'/../index.html','utf8');
function extract(name){const re=new RegExp('function '+name+'\\s*\\(');const m=re.exec(src);if(!m)throw Error('Missing '+name);let i=src.indexOf('{',m.index),depth=0,quote=null,esc=false;for(let j=i;j<src.length;j++){const c=src[j];if(quote){if(esc)esc=false;else if(c==='\\')esc=true;else if(c===quote)quote=null;continue;}if(c==='"'||c==="'"||c==='`'){quote=c;continue;}if(c==='{')depth++;if(c==='}'&&--depth===0)return src.slice(m.index,j+1);}throw Error('Unclosed '+name)}
const code=['trackedSkillCompetencies','chapterCompetency'].map(extract).join('\n');
const chapter={id:'demo',title:'Chapitre démo',questions:[
 {taxonomy:{id:'q1'},competencyId:'skillA',competencyName:'Compétence A'},
 {taxonomy:{id:'q2'},competencyId:'skillA',competencyName:'Compétence A'},
 {taxonomy:{id:'q3'},competencyId:'skillA',competencyName:'Compétence A'}
]};
let progress={attempts:[]};const DATA={fr:{chapters:[chapter]}};const SUBJECT_KEYS=['fr'];
const ctx={DATA,SUBJECT_KEYS,loadProgress:()=>progress,getAchievementCriteria:()=>[{id:'fr:demo',enabled:true,threshold:85,minAttempts:2}],usesSkillAchievements:()=>true};
vm.createContext(ctx);vm.runInContext(code,ctx);
function attempt(id,percent,exam=false){return {date:new Date(Date.UTC(2026,0,id)).toISOString(),subject:'fr',chapter:'demo',exam,answers:[{competencyId:'skillA',questionId:id===1?'q1':id===2?'q2':'q3',points:100,earnedPoints:percent}]};}
const cases=[];
function check(name,attempts,expected){progress={attempts};const got=ctx.chapterCompetency('fr','demo');const pass=got.mastered===expected;cases.push({name,expected,actual:got.mastered,status:got.status,pass});if(!pass)throw Error(name+' expected '+expected+' got '+got.mastered+' ('+got.status+')');}
check('Débutant : scores faibles',[attempt(1,40),attempt(2,55)],false);
check('Progression régulière : deux questions distinctes et seuil atteint',[attempt(1,90),attempt(2,90)],true);
check('Résultats irréguliers : moyenne récente pondérée sous le seuil',[attempt(1,100),attempt(2,60)],false);
check('Répétition de la même question : diversité insuffisante',[attempt(1,100),{...attempt(2,100),answers:[{competencyId:'skillA',questionId:'q1',points:100,earnedPoints:100}]}],false);
check('Examen blanc seul : exclu de la maîtrise',[{...attempt(1,100,true),exam:true},{...attempt(2,100,true),exam:true}],false);
check('Une seule tentative : confirmation impossible',[attempt(1,100)],false);
check('Deux questions distinctes mais moyenne pondérée < 85',[attempt(1,70),attempt(2,90)],false);
console.log(JSON.stringify({total:cases.length,passed:cases.filter(x=>x.pass).length,cases},null,2));
