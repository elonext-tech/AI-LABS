'use strict';
const el = id => document.getElementById(id);
const text = (id, value) => { el(id).textContent = value ?? 'Não informado'; };
const actions = ['start', 'resume', 'pause', 'stop', 'select'];
let key = '', pending = false, refreshing = false, chosen = '';
const names = {
  ready:'Pronta', paused:'Pausada', running:'Em execução', stopped:'Interrompida',
  waiting:'Em espera', completed:'Concluída', proposal:'Aguardando revisão',
  reviewed:'Revisada', staged:'Preparada', 'failed-tests':'Falha nos testes'
};

function draw(s) {
  const done = s.completed.length, total = done + s.pending.length;
  text('task', s.task_id);
  text('status', Object.hasOwn(names, s.status) ? names[s.status] : s.status);
  text('active', s.active || 'Nenhum');
  text('progress', total ? done + ' de ' + total + ' etapas concluídas' : 'Sem etapas registradas');
  el('meter').hidden = !total;
  el('meter').max = total || 1;
  el('meter').value = done;
  text('checkpoint', 'Checkpoint · ' + (s.checkpoint || 'Sem registro'));
  for (const id of ['project','objective','next_action','tokens','budget','cost']) text(id, s[id]);
  for (const id of ['pending','completed','tests','errors','switches']) {
    const entries = s[id]?.length ? s[id] : ['Sem registros'];
    el(id).replaceChildren(...entries.map(entry => {
      const li = document.createElement('li');
      li.textContent = typeof entry === 'string' ? entry : JSON.stringify(entry);
      return li;
    }));
  }
  text('recommendation', s.recommendation);
  const rows = (s.metrics || []).map(metric => {
    const row = document.createElement('tr');
    for (const field of ['provider','model','role','outcome','elapsed_ms','chars','tokens','cost']) {
      row.insertCell().textContent = metric[field] ?? '—';
    }
    return row;
  });
  if (!rows.length) {
    const row = document.createElement('tr');
    const cell = row.insertCell();
    cell.colSpan = 8;
    cell.textContent = 'Nenhuma chamada registrada';
    rows.push(row);
  }
  el('metrics').replaceChildren(...rows);
  const paused = Object.entries(s.cooldowns || {})
    .map(([name, t]) => name + ' até ' + new Date(t * 1000).toLocaleTimeString()).join(', ');
  text('providers', 'Disponíveis · ' + (s.available.join(', ') || 'Nenhum') +
    '  /  Preferência · ' + (s.selected || 'Automática') +
    (paused ? '  /  Em pausa por limite · ' + paused : ''));
  el('commands').hidden = !s.controls;
  const agent = el('agent');
  if (JSON.stringify(s.providers) !== agent.dataset.names) {
    agent.dataset.names = JSON.stringify(s.providers);
    agent.replaceChildren(...s.providers.map(name => new Option(name, name)));
    chosen = '';
  }
  if (!chosen && s.selected) agent.value = s.selected;
  const busy = pending || s.worker;
  el('select').disabled = agent.disabled = busy || !!s.active || !s.providers.length;
  el('start').disabled = busy || !s.pending.length || s.status !== 'ready';
  el('resume').disabled = busy || !s.pending.length ||
    !['paused','waiting','running','stopped'].includes(s.status);
  el('pause').disabled = el('stop').disabled = pending || !(s.worker || s.active || s.status === 'running');
  text('hint', s.failed ? 'A execução falhou. Confira o estado da tarefa no terminal.' : s.controls ?
    'O controlador usa somente as permissões da tarefa. Pausa e interrupção dependem de um ponto seguro.' :
    'Somente leitura. Inicie o painel com --enable-control para executar tarefas.');
  el('login').hidden = true;
  el('panel').hidden = el('exit').hidden = false;
}

async function refresh() {
  if (!key || refreshing || pending) return;
  refreshing = true;
  try {
    const res = await fetch('/state', {headers:{'X-Session':key}});
    if (!res.ok) throw new Error();
    draw(await res.json());
    if (el('feedback').dataset.stale) {
      text('feedback','');
      delete el('feedback').dataset.stale;
    }
  } catch {
    el('feedback').dataset.stale = 'true';
    text('feedback', 'Sem atualização. Confira a chave e o terminal.');
    el('commands').hidden = true;
    if (!el('login').hidden) key = '';
  } finally { refreshing = false; }
}

el('auth').onsubmit = event => {
  event.preventDefault();
  key = el('key').value.trim();
  el('key').value = '';
  refresh();
};
el('exit').onclick = () => location.reload();
el('agent').onchange = event => { chosen = event.target.value; };
for (const action of actions) {
  el(action).onclick = async () => {
    if (pending) return;
    if (['start','resume'].includes(action) &&
        !confirm('Executar com os provedores já autorizados? A chamada pode consumir a cota configurada.')) return;
    if (action === 'stop' && !confirm('Pedir interrupção da tarefa?')) return;
    const body = {action};
    if (action === 'select') body.agent = el('agent').value;
    pending = true;
    for (const id of actions) el(id).disabled = true;
    try {
      const res = await fetch('/control', {method:'POST',
        headers:{'X-Session':key,'Content-Type':'application/json'},body:JSON.stringify(body)});
      if (!res.ok) throw new Error();
      chosen = '';
      text('feedback', 'Solicitação recebida. Veja o andamento abaixo.');
    } catch {
      text('feedback', 'Não foi possível confirmar. Verifique a tarefa antes de repetir.');
    } finally { pending = false; refresh(); }
  };
}
setInterval(refresh, 3000);
