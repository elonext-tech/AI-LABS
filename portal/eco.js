'use strict';
// Ecosystem sections: central functions, areas, departments, integrations
// and the local planner demo. Data: portal/ecosystem.json (scripts/market.py).
(()=>{
const version=new URL(document.currentScript.src).searchParams.get('v');
const $=s=>document.querySelector(s);
const ROLE={planner:'Planejador',executor:'Executor',auditor:'Auditor',researcher:'Pesquisador',tester:'Testador'};
const KIND={research:'Pesquisa',plan:'Plano',execute:'Execução',test:'Teste',audit:'Auditoria',answer:'Resposta',review:'Revisão'};
const SAMPLES=['o que é RAG e quando vale a pena usar','Auditar a segurança de uma API',
 'Estruturar um pipeline de CI/CD','lançar o app nas lojas com campanha de divulgação e página de vendas'];
function put(root,tag,text,cls){const n=document.createElement(tag);if(text)n.textContent=text;if(cls)n.className=cls;root.append(n);return n}
function skillLink(root,name){const a=put(root,'a',name,'chip');a.href='#ficha='+encodeURIComponent('skills/'+name);return a}
let eco;
const names={};

function central(){
 const list=$('#central');
 for(const f of eco.central){
  const li=put(list,'li');put(li,'span',f.id,'num');put(li,'b',f.name);put(li,'span',f.text)
 }
}

function departments(){
 const root=$('#deps'),list=put(root,'div','','dep-list'),panel=put(root,'div','','dep-panel');
 list.setAttribute('role','group');list.setAttribute('aria-label','Departamentos');
 const buttons=eco.departments.map((d,i)=>{
  const b=put(list,'button','','');put(b,'span',String(i+1).padStart(2,'0'),'num');put(b,'span',d.pt);
  b.onclick=()=>select(d,b);return b
 });
 function select(d,b){
  for(const x of buttons)x.setAttribute('aria-pressed',x===b);
  panel.replaceChildren();
  put(panel,'h3',d.pt);
  put(panel,'p',d.skills.length+' skills · '+d.agents.length+' agentes · '+Object.keys(d.profiles).length+' perfis temporários'+(d.regulated?' · área regulada: exige revisão humana':''),'muted');
  const team=put(panel,'ul','','team');
  for(const a of d.agents){const li=put(team,'li');put(li,'span',ROLE[a.role],'role');put(li,'code',a.name);put(li,'p',a.description)}
  for(const [role,focus] of Object.entries(d.profiles)){const li=put(team,'li','','temp');put(li,'span',ROLE[role]+' · temporário','role');put(li,'code',d.id+'_'+role);put(li,'p',focus)}
  put(panel,'h4','Skills');
  const chips=put(panel,'div','','chips');for(const s of d.skills)skillLink(chips,s)
 }
 select(eco.departments[0],buttons[0])
}

function services(){
 const root=$('#services');
 for(const a of eco.areas){
  const card=put(root,'section');put(card,'h3',a.name);put(card,'p',a.text);
  const ul=put(card,'ul');for(const d of a.departments)put(ul,'li',names[d])
 }
}

const GROUP={verified:['Integrações comprovadas','Cada integração indica o que foi conferido em ambiente real.'],
 developing:['Em desenvolvimento','Tecnologias em preparação, ainda sem validação publicada.']};
function integrations(){
 const box=$('#compat');box.replaceChildren();
 for(const [key,[title,text]] of Object.entries(GROUP)){
  const rows=eco.compat.filter(r=>r.group===key);if(!rows.length)continue;
  const g=put(box,'section','',key);put(g,'h3',title);put(g,'p',text,'muted');
  const ul=put(g,'ul');
  for(const r of rows){const li=put(ul,'li'),b=put(li,'b',r.name);if(key==='verified'){put(b,'small',r.proof,'proof');put(li,'span',r.summary)}}
 }
}

function depth(steps){
 const d={};
 for(const s of steps)d[s.id]=s.after.length?1+Math.max(...s.after.map(a=>d[a])):0;
 return d
}

function render(p){
 const out=$('#plan');out.replaceChildren();
 if(!p.level){put(out,'p',p.note,'note');return}
 const level=eco.levels[p.level-1];
 const head=put(out,'div','','plan-head');
 const ladder=put(head,'ol','','ladder');ladder.setAttribute('aria-label','Nível '+p.level+' de 5');
 for(const l of eco.levels){const li=put(ladder,'li',String(l.level));if(l.level===p.level)li.setAttribute('aria-current','step');li.title=l.name}
 const t=put(head,'div');put(t,'b','Nível '+p.level+' · '+level.name);put(t,'span',level.text+' '+p.team_size+(p.team_size===1?' integrante.':' integrantes.'),'muted');
 const grid=put(out,'div','','plan-grid');
 for(const d of p.departments){
  const col=put(grid,'section');put(col,'h3',names[d]+(d===p.primary&&p.departments.length>1?' · principal':''));
  const team=put(col,'ul','','team');
  for(const [role,agent] of Object.entries(p.teams[d].agents)){const li=put(team,'li');put(li,'span',ROLE[role],'role');put(li,'code',agent)}
  for(const prof of p.teams[d].profiles){const li=put(team,'li','','temp');put(li,'span',ROLE[prof.role]+' · temporário','role');put(li,'code',prof.id)}
  const chips=put(col,'div','','chips');for(const s of p.skills[d])skillLink(chips,s)
 }
 put(out,'h3','Fluxo de trabalho');
 const flow=put(out,'ol','','workflow'),dep=depth(p.steps);
 const cols=Array.from({length:Math.max(...Object.values(dep))+1},(_,i)=>{const li=put(flow,'li');put(li,'span','Etapa '+(i+1),'stage');return li});
 for(const s of p.steps){
  const c=cols[dep[s.id]];
  const node=put(c,'div','','node '+s.kind);put(node,'b',KIND[s.kind]);put(node,'code',s.owner);
  if(s.after.length)node.title='Depois de: '+s.after.join(', ')
 }
 const notes=put(out,'ul','','plan-notes');
 put(notes,'li','Limites: até '+p.limits.attempts_executor+' tentativas do executor, '+p.limits.rounds_auditor+' rodadas de auditoria e '+p.limits.plan_revisions+' revisões de plano.');
 if(p.level>1)put(notes,'li','O auditor aprova ou devolve; o executor não aprova o próprio trabalho.');
 if(p.human_review.length)put(notes,'li','Revisão humana obrigatória: '+p.human_review.map(h=>h==='sensitive'?'dados sensíveis':names[h]).join(', ')+'.')
}

let worker;
function plan(text){
 const out=$('#plan');out.replaceChildren();put(out,'p','Planejando…','note');
 worker?.terminate();worker=new Worker('portal/worker.js?v='+version);
 const current=worker;
 const fail=()=>{if(worker!==current)return;out.replaceChildren();put(out,'p','Não foi possível planejar localmente. Recarregue a página.','note');current.terminate()};
 const timer=setTimeout(fail,30000);
 current.onerror=()=>{clearTimeout(timer);fail()};
 current.onmessage=({data})=>{clearTimeout(timer);current.terminate();if(worker!==current)return;data.plan?render(data.plan):fail()};
 current.postMessage({text,kind:'plan'})
}

async function start(){
 try{const r=await fetch('portal/ecosystem.json?v='+version);if(!r.ok)throw Error(r.status);eco=await r.json()}
 catch{
  for(const s of ['#central','#services','#deps','#compat','#plan'])put($(s),'p','Não foi possível carregar os dados do ecossistema. Recarregue a página.','note');
  $('#planner').onsubmit=e=>e.preventDefault();for(const el of $('#planner').elements)el.disabled=true;return
 }
 for(const d of eco.departments)names[d.id]=d.pt;
 central();services();departments();integrations();
 const samples=$('#samples');
 for(const s of SAMPLES)put(samples,'button',s,'chip').onclick=()=>{$('#pgoal').value=s;plan(s)};
 $('#planner').onsubmit=e=>{e.preventDefault();const v=$('#pgoal').value.trim();if(v)plan(v)}
}
start();
})();

// Consulta opcional. Nenhum texto do planejador é incluído nas requisições.
(()=>{
 const button=document.querySelector('#activity'),output=document.querySelector('#activity-data');
 button.hidden=false;
 button.onclick=async()=>{
  button.disabled=true;
  output.textContent='Consultando…';
  const controller=new AbortController(),timer=setTimeout(()=>controller.abort(),8000);
  async function get(path){
   const res=await fetch('https://api.github.com/repos/elonext-tech/AI-LABS'+path,
    {credentials:'omit',redirect:'error',signal:controller.signal});
   if(!res.ok)throw Error();
   return res.json()
  }
  try{
   const [repo,commit,releases]=await Promise.all([get(''),get('/commits/main'),get('/releases?per_page=1')]);
   output.textContent=repo.stargazers_count+' estrelas · Último commit '+commit.sha.slice(0,7)+' · '+
    (releases.length?'Versão '+releases[0].tag_name:'Sem release publicada');
  }catch{output.textContent='Atividade indisponível. Tente novamente.'}
  finally{clearTimeout(timer);button.disabled=false}
 };
})();
