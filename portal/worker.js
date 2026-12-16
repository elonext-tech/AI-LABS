'use strict';
const clean=s=>s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'');
// Same stemming and BM25 weights as orchestration/retrieval.py (portal/bm25.json).
const stems=(text,aliases)=>{
 const out=[];
 for(const word of text.toLowerCase().normalize('NFKD').replace(/[^\x00-\x7f]/g,'').match(/[a-z0-9]+/g)||[]){
  if(word.length<3&&word!=='3d')continue;
  let stem=word.length>3&&word.endsWith('s')?word.slice(0,-1):word;
  if(stem.length>3&&'aeo'.includes(stem.at(-1)))stem=stem.slice(0,-1);
  out.push(stem.slice(0,7));
  if(Object.hasOwn(aliases,word))out.push('@'+aliases[word]);
 }
 return out
};
const bm25=(text,index)=>{
 const total=new Map();
 for(const term of new Set(stems(text,index.aliases)))
  for(const [doc,weight] of index.terms[term]||[])total.set(doc,(total.get(doc)||0)+weight);
 return new Map([...total].map(([doc,value])=>['skills/'+index.names[doc],value]))
};
const load=async(file='bm25.json')=>{
 try{const r=await fetch(file+location.search);return r.ok?await r.json():null}catch{return null}
};
// Port of orchestration/orchestrator.py plan(); tests/test_portal_plan.py checks
// that both return the same plan for every case of orchestration/plan_cases.json.
const SIGNALS={
 question:/^(o que|qual (a|e a) diferen|diferen[cç]a entre|como funciona|explica|explique|what is|what are|explain|how does|why does)\b/,
 review:/^(revise|revisar|review|proofread)\b/,
 research:/\b(vale atualizar|versao nova|nova versao|lei atual|conforme a lei|regras atuais|recomendacoes atuais|current|latest|comparar|compare|escolher entre|fornecedores?|vendors?)\b/,
 testing:/\b(as vezes|sometimes|intermitente|trava|travando|lent[ao]|regrediu|regressao|parou de|duplicad[oa]s?|falha|bug|crash|inventar|slow)\b/,
 sensitive:/\b(cpf|dados pessoais|endereco|pagamento|pix|cartao|producao|alunos|senhas?|contrato|cookie|consent\w*|banking|bancari[oa])\b/,
 broad:/\b(do zero|from scratch|completa|completo|complete|full|inteir[oa]|entire|whole|toda a|todo o|migrar|reestruturar|implantar|plataforma)\b/,
 joined:/\b(com|e|and|with|para a|to the)\b|,/};
const ROLES=['planner','executor','auditor'];
const normalize=s=>s.toLowerCase().normalize('NFKD').replace(/[^\x00-\x7f]/g,'').trim();
const signals=q=>{q=normalize(q);return Object.fromEntries(Object.entries(SIGNALS).map(([k,r])=>[k,r.test(q)]))};
const departmentScores=(query,index,eco,relevance,k1=1.2,b=.75)=>{
 const docs=eco.docs,ids=Object.keys(docs),n=ids.length,terms=new Set(stems(query,index.aliases));
 const df={},size={};let total=0;
 for(const d of ids){size[d]=0;for(const [t,c] of Object.entries(docs[d])){df[t]=(df[t]||0)+1;size[d]+=c}total+=size[d]}
 const avg=total/n,text={},best={},owner={};
 for(const d of ids){
  let v=0;
  for(const t of terms){const c=docs[d][t];if(c)v+=Math.log(1+(n-df[t]+.5)/(df[t]+.5))*c*(k1+1)/(c+k1*(1-b+b*size[d]/avg))}
  text[d]=v
 }
 for(const dep of eco.departments)for(const s of dep.skills)owner['skills/'+s]=dep.id;
 for(const [id,v] of relevance){const d=owner[id];if(d&&v>(best[d]||0))best[d]=v}
 const topT=Math.max(...Object.values(text))||1,topS=Math.max(0,...Object.values(best))||1;
 return Object.fromEntries(ids.map(d=>[d,.75*text[d]/topT+.25*(best[d]||0)/topS]))
};
const plan=(query,index,eco)=>{
 const s=signals(query),relevance=bm25(query,index),combined=departmentScores(query,index,eco,relevance);
 const top=Math.max(...Object.values(combined));
 let deps=top>0?Object.keys(combined).sort((a,b)=>combined[b]-combined[a]).filter(d=>combined[d]>=.95*top).slice(0,3):[];
 const level=s.question?1:deps.length>=2&&s.joined?5:s.broad?4:s.research||s.testing||s.sensitive?3:s.review?1:2;
 if(level<5)deps=deps.slice(0,1);
 if(!deps.length)return {level:0,departments:[],teams:{},skills:{},steps:[],human_review:[],note:'Nenhum departamento reconhecido: peça mais detalhes antes de planejar.'};
 const reg=Object.fromEntries(eco.departments.map(d=>[d.id,d]));
 const teams={};
 for(const d of deps){
  const byRole=Object.fromEntries(ROLES.map(r=>[r,reg[d].agents.find(a=>a.role===r).name]));
  if(level===1){const role=s.review?'auditor':'planner';teams[d]={agents:{[role]:byRole[role]},profiles:[]};continue}
  const roles=level===4?['researcher','tester']:level===3?(s.research&&!s.testing?['researcher']:['tester']):level===5?['researcher','tester'].filter(p=>p==='researcher'?s.research:s.testing):[];
  teams[d]={agents:byRole,profiles:roles.map(p=>({id:d+'_'+p,role:p,duty:eco.duties[p],focus:reg[d].profiles[p]||'',temporary:true}))}
 }
 const ranked=[...relevance].sort((a,b)=>b[1]-a[1]||(a[0]<b[0]?-1:1)).map(([id])=>id.slice(7));
 const skills=Object.fromEntries(deps.map(d=>[d,ranked.filter(n=>reg[d].skills.includes(n)).slice(0,level===1?2:3)]));
 const primary=deps[0],steps=[];
 if(level===1){const [role,agent]=Object.entries(teams[primary].agents)[0];steps.push({id:'answer',owner:agent,after:[],kind:role==='planner'?'answer':'review'})}
 else{
  for(const [d,t] of Object.entries(teams)){
   const a=t.agents,has=r=>t.profiles.some(p=>p.role===r),first=[];
   if(has('researcher')){steps.push({id:d+'.research',owner:d+'_researcher',after:[],kind:'research'});first.push(d+'.research')}
   steps.push({id:d+'.plan',owner:a.planner,after:[...first,...(d!==primary?[primary+'.plan']:[])],kind:'plan'});
   steps.push({id:d+'.execute',owner:a.executor,after:[d+'.plan'],kind:'execute'});
   steps.push({id:d+'.test',owner:has('tester')?d+'_tester':a.executor,after:[d+'.execute'],kind:'test'});
   steps.push({id:d+'.audit',owner:a.auditor,after:[d+'.test'],kind:'audit'})
  }
  if(deps.length>1){
   const lead=teams[primary].agents;
   steps.push({id:'integrate',owner:lead.executor,after:steps.filter(x=>x.kind==='audit').map(x=>x.id),kind:'execute'});
   steps.push({id:'integration_test',owner:lead.executor,after:['integrate'],kind:'test'});
   steps.push({id:'final_audit',owner:lead.auditor,after:['integration_test'],kind:'audit'})
  }
 }
 const human=[...new Set([...deps.filter(d=>reg[d].regulated),...(s.sensitive?['sensitive']:[])])].sort();
 const size=Object.values(teams).reduce((n,t)=>n+Object.keys(t.agents).length+t.profiles.length,0);
 return {level,departments:deps,primary,teams,skills,steps,human_review:human,team_size:size,signals:s,
  limits:{attempts_executor:3,rounds_auditor:2,plan_revisions:2}}
};
onmessage=async({data:{text,kind,items}})=>{
 if(kind==='plan'){
  const [index,eco]=await Promise.all([load(),load('ecosystem.json')]);
  postMessage(index&&eco?{plan:plan(text,index,eco)}:{error:'Não foi possível carregar os índices locais.'});return
 }
 const words=[...new Set(clean(text).match(/[a-z0-9]+/g)||[])].filter(w=>w.length>1&&!['uma','que','com','para','meu','qual','como','quero','de','do','da','em','os','as','um','criar','na','no'].includes(w));
 if(kind==='check'){
  const gaps=[];
  if(!/\b(crie|criar|desenvolva|implemente|revise|analise|compare|corrija|faça|escreva|gere)\b/i.test(text))gaps.push('Defina a ação desejada.');
  if(!/\d|limite|preserv|sem |mantenha/i.test(text))gaps.push('Indique um limite ou algo a preservar.');
  if(!/teste|verifi|valid|critério|compare|evidên/i.test(text))gaps.push('Explique como verificar a entrega.');
  postMessage({ids:[],message:'Revisão por regras · '+(3-gaps.length)+'/3 critérios. '+(gaps.join(' ')||'Ação, restrições e verificação identificadas.')});return
 }
 // Keyword match for every resource plus the BM25 score of first-party skills,
 // as in scripts/labs.py. Without the index the keyword match still works.
 const index=await load(),relevance=index?bm25(text,index):new Map();
 const scored=items.map(([id,name,title,area,body])=>{
  const keys=clean([name,title,area].join(' ')).split(/[^a-z0-9]+/),desc=clean(body);
  return [id,words.reduce((n,w)=>n+(keys.includes(w)?6:w.length>3&&desc.includes(w)?1:0),0)+(relevance.get(id)||0)]
 }).filter(a=>a[1]).sort((a,b)=>b[1]-a[1]);
 const ids=scored.slice(0,3).map(a=>a[0]);
 postMessage({ids,message:ids.length?'Recursos relacionados ao seu objetivo':'Nenhuma correspondência local. Tente outras palavras ou consulte as referências externas.'})
};
