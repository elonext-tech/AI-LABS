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
const load=async()=>{
 try{const r=await fetch('bm25.json'+location.search);return r.ok?await r.json():null}catch{return null}
};
onmessage=async({data:{text,kind,items}})=>{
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
