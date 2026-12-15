'use strict';
// Ecosystem sections: central functions, local planner demo, departments,
// compatibility and lab suites. Data: portal/ecosystem.json (scripts/market.py).
(()=>{
const version=new URL(document.currentScript.src).searchParams.get('v');
const $=s=>document.querySelector(s);
const ROLE={planner:'Planejador',executor:'Executor',auditor:'Auditor',researcher:'Pesquisador',tester:'Testador'};
const KIND={research:'Pesquisa',plan:'Plano',execute:'Execução',test:'Teste',audit:'Auditoria',answer:'Resposta',review:'Revisão'};
const SAMPLES=['o que é RAG e quando vale a pena usar','escrever um roteiro de aula sobre frações para o sexto ano',
 'o login às vezes falha só no Safari e não sabemos por quê','migrar toda a infraestrutura da Heroku para a AWS',
 'lançar o app nas lojas com campanha de divulgação e página de vendas'];
function put(root,tag,text,cls){const n=document.createElement(tag);if(text)n.textContent=text;if(cls)n.className=cls;root.append(n);return n}
function skillLink(root,name){const a=put(root,'a',name,'chip');a.href='#ficha='+encodeURIComponent('skills/'+name);return a}
let eco;
const names={};

function central(){
 const list=$('#central');
 for(const f of eco.central){
  const li=put(list,'li');put(li,'span',f.id,'num');put(li,'b',f.name);put(li,'span',f.text);put(li,'code',f.api)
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

const STATUS=['validada','parcialmente validada','simulada','não testada'];
const RESULT={passed:'aprovada',failed:'reprovada','not run':'não executada'};
function pill(root,text,kind){return put(root,'span',text,'pill '+kind)}
function indicators(){
 const box=$('#compat');box.replaceChildren();
 const groups=put(box,'div','','groups');
 for(const status of STATUS){
  const rows=eco.compat.filter(r=>r.status===status);if(!rows.length)continue;
  const g=put(groups,'section');const h=put(g,'h4');pill(h,status,status.split(' ')[0]);put(h,'span',String(rows.length),'count');
  const ul=put(g,'ul');
  for(const r of rows){const li=put(ul,'li');put(li,'b',r.name);put(li,'span',r.evidence,'muted')}
 }
 const order=['passed','failed','not run'];
 const suites=put($('#suites'),'ul','','suites');
 for(const [name,s] of Object.entries(eco.lab.suites).sort((a,b)=>order.indexOf(a[1].result)-order.indexOf(b[1].result))){
  const li=put(suites,'li');put(li,'code',name);pill(li,RESULT[s.result]||s.result,s.result.replace(' ','-'));
  const d=put(li,'span',s.result==='not run'?s.reason:(s.runner?s.runner+' · ':'')+s.command,'muted');
  if(s.evidence){const a=put(d,'a',' execução →');a.href=s.evidence}
 }
 put($('#suites'),'p','Última atualização: '+eco.lab.date+'. As execuções no GitHub Actions trazem o link da evidência.','note')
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
  for(const s of ['#central','#deps','#plan'])put($(s),'p','Não foi possível carregar os dados do ecossistema. Recarregue a página.','note');
  $('#planner').onsubmit=e=>e.preventDefault();for(const el of $('#planner').elements)el.disabled=true;return
 }
 for(const d of eco.departments)names[d.id]=d.pt;
 central();departments();indicators();
 const samples=$('#samples');
 for(const s of SAMPLES)put(samples,'button',s,'chip').onclick=()=>{$('#pgoal').value=s;plan(s)};
 $('#planner').onsubmit=e=>{e.preventDefault();const v=$('#pgoal').value.trim();if(v)plan(v)}
}
start();
})();
