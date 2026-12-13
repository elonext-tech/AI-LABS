'use strict';
const clean=s=>s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'');
onmessage=({data:{text,kind,items}})=>{
 const words=[...new Set(clean(text).match(/[a-z0-9]+/g)||[])].filter(w=>w.length>1&&!['uma','que','com','para','meu','qual','como','quero','de','do','da','em','os','as','um','criar','na','no'].includes(w));
 if(kind==='check'){
  const gaps=[];
  if(!/\b(crie|criar|desenvolva|implemente|revise|analise|compare|corrija|faça|escreva|gere)\b/i.test(text))gaps.push('Defina a ação desejada.');
  if(!/\d|limite|preserv|sem |mantenha/i.test(text))gaps.push('Indique um limite ou algo a preservar.');
  if(!/teste|verifi|valid|critério|compare|evidên/i.test(text))gaps.push('Explique como verificar a entrega.');
  postMessage({ids:[],message:'Revisão por regras · '+(3-gaps.length)+'/3 critérios. '+(gaps.join(' ')||'Ação, restrições e verificação identificadas.')});return
 }
 const scored=items.map(([id,name,title,area,body])=>{
  const keys=clean([name,title,area].join(' ')).split(/[^a-z0-9]+/),desc=clean(body);
  return [id,words.reduce((n,w)=>n+(keys.includes(w)?6:w.length>3&&desc.includes(w)?1:0),0)]
 }).filter(a=>a[1]).sort((a,b)=>b[1]-a[1]);
 const ids=scored.slice(0,3).map(a=>a[0]);
 postMessage({ids,message:ids.length?'Recursos relacionados ao seu objetivo':'Nenhuma correspondência local. Tente outras palavras ou consulte as referências externas.'})
};
