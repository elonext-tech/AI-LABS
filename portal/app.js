'use strict';
const workerVersion=new URL(document.currentScript.src).searchParams.get('v');
const MODEL_LANGS=['de','en','es','fr','ja']; // languages Chrome's LanguageModel accepts; others log a console error
const $=s=>document.querySelector(s), base='https://github.com/elonext-tech/AI-LABS/blob/main/';
const norm=s=>s.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase();
const kinds={all:'Todos',skills:'Skills',plugins:'Plugins',agents:'Agentes',commands:'Comandos',tools:'Ferramentas',workflows:'Workflows',security:'Segurança'};
const icons={skills:'M8 4 2 12l6 8m8-16 6 8-6 8M14 3l-4 18',plugins:'M9 3v5H4v6h5v6h6v-6h5V8h-5V3Z',agents:'M4 6h16v13H4ZM12 6V2M8 11v3m8-3v3',commands:'m4 5 7 7-7 7m9 0h7',tools:'M12 2 2 7l10 5 10-5Zm-10 10 10 5 10-5M2 17l10 5 10-5'};
const examples={
'elonext-labs':'No Codex, escolha uma skill pelo nome. Exemplo — “Use responsive-design para revisar minha página em 360 e 1280 px. Mostre onde o conteúdo fica cortado.”',
'data-analytics':'Com uma planilha sem identificadores, calcule retenção por semana. Declare como tratou usuários que voltaram mais de uma vez.',
'execution':'Transforme a meta de reduzir o tempo de cadastro em histórias pequenas. Inclua critérios de aceite e dependências.',
'go-to-market':'Planeje o lançamento de um editor de fotos para lojas locais. Escolha dois canais, defina o público e uma medida de sucesso.',
'market-research':'Compare três concorrentes usando as páginas de preços fornecidas. Cite as fontes e separe lacunas de fatos confirmados.',
'marketing-growth':'Crie duas versões de uma campanha para recuperar carrinhos. Defina a hipótese e a métrica do teste.',
'product-discovery':'Leia as entrevistas anonimizadas. Agrupe as dificuldades recorrentes e sugira como verificar a mais frequente.',
'product-strategy':'Compare duas opções de produto considerando custo, impacto e risco. Explique o que mudaria a escolha.',
'toolkit':'Revise este currículo anonimizado para uma vaga de produto. Indique onde falta evidência sem inventar resultados.'};
const priority=['premium-web-design','threejs-engineering','elonext-labs','agent-handoff','blog-editor','automated-testing'];
function put(root,tag,text,cls){const n=document.createElement(tag);n.textContent=text;if(cls)n.className=cls;root.append(n);return n}
function link(node,label,url){const a=put(node,'a',label+' →');a.href=url;a.target='_blank';a.rel='noopener noreferrer'}
function badge(root,k){
 const box=put(root,'span','','icon '+k),ns='http://www.w3.org/2000/svg',svg=document.createElementNS(ns,'svg'),p=document.createElementNS(ns,'path');
 for(const [key,v] of Object.entries({width:23,height:23,viewBox:'0 0 24 24',fill:'none',stroke:'currentColor','stroke-width':1.65,'stroke-linejoin':'round','stroke-linecap':'round','aria-hidden':'true'}))svg.setAttribute(key,v);
 p.setAttribute('d',icons[k]||icons.tools);svg.append(p);box.append(svg)
}
const modal=$('dialog'), detail=$('#detail');
function openSheet(title,label){
 detail.replaceChildren();put(detail,'small',label,'muted');put(detail,'h2',title).id='title';modal.showModal();modal.scrollTop=0
}
$('#close').onclick=()=>modal.close();
$('#help').onclick=()=>{
 openSheet('Como usar a biblioteca','EloNext Labs');
 for(const [h,p] of [
 ['01   Escolha a tarefa','Busque pelo objetivo ou pressione / para pesquisar. Filtre pela plataforma e pela área. A classificação externa é aproximada.'],
 ['02   Abra a ficha','Skills orientam tarefas. Agentes definem responsabilidades. Plugins agrupam recursos. Na biblioteca EloNext, leia os requisitos e adapte o exemplo antes de copiar.'],
 ['03   Confira a origem','As referências externas apontam para arquivos em uma revisão específica. Confira a licença, o código e as permissões em ambiente isolado. Nenhum plugin é executado por esta página.'],
 ['04   Teste o resultado','Use uma cópia do projeto sem dados pessoais ou chaves. Compare o resultado com um exemplo conhecido antes de aplicar as alterações.']]){
 put(detail,'h3',h);put(detail,'p',p)}
 link(detail,'Instalação e remoção',base+'docs/library.md')
};
function show(e){
 openSheet(e.title||e.name,e.area+' / '+kinds[e.category]);
 put(detail,'p',e.platforms.join(' · '),'muted');
 if(!e.external){
 put(detail,'p',e.description.pt);put(detail,'p',[e.author,e.version,e.license,e.status,e.compatibility].join(' · '),'muted');
 const example=e.category==='plugins'?examples[e.name.replace('pm-plugin-','')]:null;
 put(detail,'h3','Como usar');
 put(detail,'p',example?(e.name==='elonext-labs'?'Siga o guia de instalação local. O pacote reúne as skills próprias.':'Edição documental. Abra a fonte, escolha o procedimento e adapte o exemplo aos seus dados.') : e.install);
 const sample=example||('Use '+(e.title||e.name)+' em [tarefa]. '+e.description.pt+' Respeite o escopo e mostre como validar o resultado.');
 const t=put(detail,'textarea','');t.readOnly=true;t.setAttribute('aria-label','Exemplo de pedido');t.value=sample;
 const btn=put(detail,'button','Copiar exemplo','primary');
 btn.onclick=()=>copy(btn,sample,t);
 const nav=put(detail,'div','','links');
 for(const [label,path] of [['Fonte',e.path],['Guia',e.docs],['Histórico',e.history]])link(nav,label,base+path);
 if(e.source?.startsWith('https://github.com/'))link(nav,'Origem',e.source)
 }
 if(e.sources.length){
 put(detail,'h3','Referências externas');
 put(detail,'p','Sem validação de execução. '+(e.category==='plugins'?'Leia a descrição no manifesto e confira as dependências, permissões e instruções do autor antes de instalar.':'Abra o arquivo SKILL.md e verifique os requisitos e exemplos antes de usar.')+' Nomes iguais podem ter autores diferentes.');
 for(const s of e.sources)link(put(detail,'div','','links'),s.platform+' · '+s.repo+' · '+s.rev.slice(0,7),'https://github.com/'+s.repo+'/blob/'+s.rev+'/'+s.path)
 }
 const controls=put(detail,'div','','links');
 const share=put(controls,'button','Copiar link');
 share.onclick=()=>copy(share,location.href);
 const save=put(controls,'button',fav.has(e.id)?'Remover dos favoritos':'Favoritar');
 save.onclick=()=>{toggle(e);save.textContent=fav.has(e.id)?'Remover dos favoritos':'Favoritar'};
 const compare=put(controls,'button',pair.has(e.id)?'Retirar da comparação':'Adicionar à comparação');
 compare.onclick=()=>{
  if(pair.has(e.id))pair.delete(e.id);
  else if(pair.size<3)pair.add(e.id);
  else{compare.textContent='Limite de três atingido';return}
  compare.textContent=pair.has(e.id)?'Retirar da comparação':'Adicionar à comparação';
  $('#compare').textContent='Comparar ('+pair.size+')'
 };
 const run=put(controls,'button','Experimentar no estúdio');
 run.onclick=()=>{modal.close();setMode('find');goal.value=e.name;studio.scrollIntoView();execute()};
 const score=put(detail,'select','');score.setAttribute('aria-label','Avaliação pessoal');
 score.add(new Option('Avaliar neste navegador',''));
 for(let i=1;i<=5;i++)score.add(new Option('★'.repeat(i),String(i)));
 score.value=ratings[e.id]||'';
 score.onchange=()=>{ratings[e.id]=score.value;store('ratings',ratings);render()};
}
const registry=new Map(),pair=new Set();
const tabs=$('#tabs'),list=$('#results'),more=$('#more'),q=$('#query'),area=$('#area'),platform=$('#platform'),scope=$('#scope');
const studio=$('#studio'),goal=$('#goal'),log=$('#log'),state=$('#state');
let type='all',matches=[],offset=0,loading,external=false,mode='find',active=null;
function read(key,init){try{return JSON.parse(localStorage.getItem('elo.'+key))||init}catch{return init}}
function store(key,value){try{localStorage.setItem('elo.'+key,JSON.stringify(value))}catch{state.textContent='Dados somente nesta sessão'}}
const saved=read('favorites',[]),fav=new Set(Array.isArray(saved)?saved:[]),ratings=read('ratings',{});
async function copy(button,text,field){
 try{await navigator.clipboard.writeText(text);button.textContent='Copiado'}
 catch{if(!field){field=put(detail,'textarea','');field.value=text;field.readOnly=true}field.select();button.textContent='Selecione e copie'}
}
function toggle(e){
 if(fav.has(e.id))fav.delete(e.id);else fav.add(e.id);
 store('favorites',[...fav]);render()
}
function register(e){
 e.search=norm([e.name,e.title,e.area,e.description.pt,e.description.en,kinds[e.category],...e.platforms,...e.sources.map(s=>s.repo)].join(' '));
 registry.set(e.id,e)
}
function options(){
 for(const [field,label,key] of [[area,'Todas as áreas','area'],[platform,'Plataformas','platforms']]){
  const old=field.value;
  field.replaceChildren(new Option(label,''));
  const count=new Map();for(const v of [...registry.values()].flatMap(e=>e[key]))count.set(v,(count.get(v)||0)+1);
  for(const v of [...count.keys()].sort((a,b)=>a.localeCompare(b,'pt')))field.add(new Option(v+' ('+count.get(v)+')',v));
  field.value=old;field.onchange=render
 }
}
async function get(url){
 const response=await fetch(url,{credentials:'omit',redirect:'error'});
 if(!response.ok)throw Error('catalog');
 return response.json()
}
async function loadExternal(){
 if(external)return true;
 if(loading)return loading;
 const button=$('#load');button.textContent='Consultando referências…';
 loading=(async()=>{
  try{
   for(const [name,category,p,topic,repo,rev,path] of await get('discovery/references.json')){
    const id=[category,repo,path].join('/');
    register({id,name,category,platforms:[p],area:topic,external:true,description:{pt:repo+' · '+p},sources:[{platform:p,repo,rev,path}]})
   }
   external=true;button.hidden=true;options();render();return true
  }catch{button.textContent='Referências indisponíveis. Tentar novamente';loading=null;return false}
 })();return loading
}
$('#load').onclick=loadExternal;
function append(){
 const fragment=document.createDocumentFragment();
 for(const e of matches.slice(offset,offset+24)){
  const row=put(fragment,'article',''),b=put(row,'button','','row');badge(b,e.category);
  const title=put(b,'span','');put(title,'strong',e.title||e.name);
  put(title,'span',(ratings[e.id]?'★ '+ratings[e.id]+' · ':'')+e.description.pt,'desc');
  put(b,'span',e.area,'area');put(b,'span',kinds[e.category],'kind');put(b,'span','→','arrow');
  b.onclick=()=>visit(e);
  const star=put(row,'button',fav.has(e.id)?'★':'☆','star');
  star.setAttribute('aria-label','Favorito '+e.name);star.setAttribute('aria-pressed',fav.has(e.id));
  star.onclick=()=>toggle(e)
 }
 list.append(fragment);offset+=24;more.hidden=offset>=matches.length
}
function render(){
 const terms=norm(q.value.trim()).split(/\s+/);
 matches=[...registry.values()].filter(e=>(type==='all'||type===e.category)&&(!area.value||area.value===e.area)&&(!platform.value||e.platforms.includes(platform.value))&&
 (scope.value==='all'||(scope.value==='local'?!e.external:scope.value==='fav'?fav.has(e.id):e.external))&&terms.every(t=>e.search.includes(t)));
 const local=matches.filter(e=>!e.external).length;
 $('#count').textContent=local+' na biblioteca · '+(matches.length-local).toLocaleString('pt-BR')+' externas';
 list.replaceChildren();offset=0;append();
 if(!matches.length)put(list,'p',scope.value==='fav'?'Nenhum favorito nesta seleção. Use a estrela na lista.':'Nenhum recurso encontrado. Tente outro termo.');
 for(const b of tabs.children)b.setAttribute('aria-pressed',b.value===type)
}
for(const [key,label] of Object.entries(kinds)){
 const b=put(tabs,'button',label);b.value=key;b.onclick=()=>{type=key;render()}
}
q.oninput=render;scope.onchange=()=>{render();if(scope.value==='external'||scope.value==='fav')loadExternal()};more.onclick=append;
function reset(value='all'){type='all';scope.value=value;area.value=platform.value=q.value='';render()}
$('#reset').onclick=()=>{reset();q.focus()};
$('#favorites').onclick=()=>{selectPanel('saved');reset('fav');$('#acervo').scrollIntoView();loadExternal()};
$('#compare').onclick=()=>{
 selectPanel('compare');
 openSheet('Comparar recursos','Até três por vez');
 if(!pair.size)put(detail,'p','Abra uma ficha e escolha “Adicionar à comparação”.');
 for(const id of pair){
  const e=registry.get(id);
  const box=put(detail,'section','','comparison');
  put(box,'h3',e.title||e.name);put(box,'p',e.description.pt);
  put(box,'p',[e.platforms.join(', '),e.area,e.license||'Conferir licença na origem',ratings[id]?'★ '+ratings[id]:'Sem nota pessoal'].join(' · '),'muted');
  const actions=put(box,'div','','links');
  put(actions,'button','Abrir ficha').onclick=()=>visit(e);
  put(actions,'button','Retirar').onclick=()=>{pair.delete(id);box.remove();$('#compare').textContent='Comparar ('+pair.size+')'}
 }
};
function visit(e){history.pushState(null,'','#ficha='+encodeURIComponent(e.id));show(e)}
async function route(){
 if(!location.hash.startsWith('#ficha=')){if(modal.open)modal.close();return}
 const hash=location.hash;let id;
 try{id=decodeURIComponent(hash.slice(7))}catch{return}
 if(!registry.has(id))await loadExternal();
 if(hash!==location.hash)return;
 if(registry.has(id))show(registry.get(id));
 else openSheet('Recurso indisponível','Consulte a biblioteca')
}
modal.addEventListener('close',()=>{if(location.hash.startsWith('#ficha='))history.replaceState(null,'','#acervo')});
window.addEventListener('hashchange',route);
document.addEventListener('keydown',e=>{if(e.key==='/'&&!modal.open&&!['TEXTAREA','INPUT'].includes(document.activeElement.tagName)){e.preventDefault();q.focus()}});
const shapes=['M3 10 12 3l9 7v11h-6v-7H9v7H3Z','M2 7l10-5 10 5-10 5Zm0 5 10 5 10-5M2 17l10 5 10-5','M12 21 3 12C-2 5 7 0 12 7c5-7 14-2 9 5Z','M5 20V9m7 11V3m7 17v-8','M3 12h5l3-8 4 16 3-8h4','M10 5a5 5 0 1 0 .01 10A5 5 0 0 0 10 5Zm4 9 7 7','M6 2h12v20H6Zm3 6h6m-6 4h6m-6 4h3','M4 4h16v13H9l-5 4Z M8 10h.1m4 0h.1m4 0h.1'];
document.querySelectorAll('aside button,.modes button').forEach((b,i)=>{
 b.setAttribute('aria-label',b.firstChild.textContent);
 const svg=document.createElementNS('http://www.w3.org/2000/svg','svg'),p=document.createElementNS(svg.namespaceURI,'path');
 svg.setAttribute('viewBox','0 0 24 24');p.setAttribute('d',shapes[i]);svg.append(p);b.prepend(svg)
});
const runs=[];
function selectPanel(name){
 for(const button of document.querySelectorAll('[data-panel]')){
  if(button.dataset.panel===name)button.setAttribute('aria-current','true');
  else button.removeAttribute('aria-current');
 }
}
selectPanel('home');
goal.addEventListener('focus',()=>selectPanel('home'));
$('nav a[href="#acervo"]').addEventListener('click',()=>selectPanel('library'));
modal.addEventListener('close',()=>selectPanel('home'));

for(const b of document.querySelectorAll('aside button'))b.onclick=()=>{
 selectPanel(b.dataset.panel);
 switch(b.dataset.panel){
  case 'home':goal.focus();break;
  case 'library':reset();$('#acervo').scrollIntoView();break;
  case 'saved':$('#favorites').click();break;
  case 'compare':$('#compare').click();break;
  case 'runs':
   openSheet('Execuções','Sessão atual');
   if(!runs.length)put(detail,'p','Execute uma tarefa no estúdio para acompanhar os resultados.');
   for(const r of runs)put(detail,'p',[r.time,r.name,r.status,r.duration].filter(Boolean).join(' · '));
   if(active)put(detail,'button','Interromper tarefa','light').onclick=()=>{active.abort();modal.close()}
 }
};
let session;
function setMode(next){
 active?.abort();mode=next;
 for(const b of document.querySelectorAll('[data-mode]'))b.setAttribute('aria-pressed',b.dataset.mode===mode);
 log.replaceChildren();goal.placeholder=mode==='check'?'Cole o pedido para revisar…':mode==='chat'?'Pergunte sobre o acervo…':'Descreva o que você quer criar…';
 $('#method').textContent={
  find:'A recomendação usa palavras do acervo e regras locais.',
  check:'Revisão por regras locais. Três critérios verificam a estrutura do pedido.',
  chat:'Usa o modelo generativo do navegador quando disponível. Sem modelo, busca termos no acervo.'
 }[mode]
}
for(const b of document.querySelectorAll('[data-mode]'))b.onclick=()=>{setMode(b.dataset.mode);goal.focus()};
async function execute(){
 const text=goal.value.trim();if(!text||!registry.size)return;
 active?.abort();const control=new AbortController();active=control;
 const start=performance.now(),kind=mode;
 const r={time:new Date().toLocaleTimeString('pt-BR'),name:{find:'Recomendação',check:'Revisão',chat:'Conversa'}[kind],status:'Em execução'};
 runs.unshift(r);runs.splice(25);
 if(kind!=='chat')log.replaceChildren();else{put(log,'p',text);goal.value=''}
 const out=put(log,'div','');state.textContent='Processando';
 const stop=put(out,'button','Interromper');stop.onclick=()=>control.abort();
 let worker;
 const timeout=setTimeout(()=>control.abort(),30000);
 try{
  // Chrome logs an error for languages its Prompt API does not support (Portuguese among them): ask only for listed ones
  if(kind==='chat'&&window.LanguageModel&&MODEL_LANGS.includes('pt')){
   try{
    const config={expectedInputs:[{type:'text',languages:['pt']}],expectedOutputs:[{type:'text',languages:['pt']}]};
    if(await LanguageModel.availability(config)==='available'){
     control.signal.throwIfAborted();
     session??=await LanguageModel.create({...config,signal:control.signal});
     const answer=await session.prompt(text,{signal:control.signal});
     control.signal.throwIfAborted();put(out,'p',answer);r.status='Modelo generativo local';return
    }
   }catch{control.signal.throwIfAborted();session=undefined}
  }
  if(kind==='chat')put(out,'p','Modelo indisponível. Busca local por termos relacionados.');
  const result=await new Promise((resolve,reject)=>{
   control.signal.throwIfAborted();
   worker=new Worker('portal/worker.js?v='+workerVersion);
   control.signal.onabort=()=>reject(Error('stop'));
   worker.onmessage=e=>resolve(e.data);worker.onerror=()=>reject(Error('worker'));
   worker.postMessage({text,kind,items:[...registry.values()].filter(e=>!e.external).map(e=>[e.id,e.name,e.title,e.area,e.description.pt])})
  });
  put(out,'p',result.message);
  for(const id of result.ids){
   const e=registry.get(id);put(out,'button',(e.title||e.name)+' →').onclick=()=>visit(e)
  }
  r.status=kind==='check'?'Revisão por regras':'Busca por termos · '+result.ids.length+' sugestões'
 }catch{r.status=control.signal.aborted?'Interrompida':'Falha local';put(out,'p',r.status)}
 finally{
  stop.remove();clearTimeout(timeout);worker?.terminate();r.duration=Math.round(performance.now()-start)+' ms';
  if(active===control){active=null;state.textContent=r.status}
 }
}
$('#task').onsubmit=e=>{e.preventDefault();execute()};
$('#demo').onclick=()=>{setMode('find');goal.value='Criar uma cena 3D com Three.js e shaders';studio.scrollIntoView();execute()};
async function start(){
 try{
  const items=await get('catalog.json');
  items.sort((a,b)=>(priority.indexOf(a.name)+1||99)-(priority.indexOf(b.name)+1||99));
  for(const e of items)register({...e,id:e.category+'/'+e.name,platforms:e.platform.split(' / '),sources:[]});
  options();render();route();
  $('#send').disabled=$('#demo').disabled=false;

 }catch{$('#count').textContent='Não foi possível abrir o catálogo. Recarregue a página pelo site.'}
}
$('#send').disabled=$('#demo').disabled=true;
start();
