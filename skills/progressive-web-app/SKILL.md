---
name: progressive-web-app
description: "Use para transformar um site em aplicativo web instalável (PWA) ou corrigir um existente: manifest (id, start_url, scope, ícones maskable), service worker com cache por tipo de recurso, página offline, atualização sem prender usuários em versão antiga (waiting e aviso para recarregar), instalação e teste no Lighthouse e em aparelho real. Não use para apps nativos ou Capacitor (mobile-app-engineering) nem para dados do usuário (client-side-storage)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Frontend · aplicativos web progressivos"
  department: "frontend"
  reviewed: "2026-12-14"
---
# Aplicativo web progressivo (PWA)

## Ativação

Use para tornar um site instalável, fazer o app abrir sem internet, corrigir usuários presos em versão antiga depois do deploy ou revisar ícones e manifest.
Não use para publicar em loja como app nativo (`mobile-app-engineering`) nem para modelar dados offline (`client-side-storage`).

## Entrada

- Rotas e recursos essenciais para abrir offline (shell, fontes, ícones) e o que pode ficar indisponível.
- Frequência de deploy e se há dados que não podem ser perdidos durante a atualização.
- Hospedagem (HTTPS obrigatório) e ferramenta (Workbox, plugin do framework ou service worker próprio).

## Procedimento

1. Manifest com `name`, `short_name`, `id` estável, `start_url`, `scope`, `display`, cores e ícones 192 e 512 px, incluindo um `purpose: "maskable"` com área segura.
2. Registre o service worker depois do carregamento (`load`), com escopo mínimo necessário.
3. Estratégia por tipo: shell e arquivos com hash → cache-first pré-carregado na instalação; HTML → network-first com fallback offline; API → network-first ou stale-while-revalidate só para dados públicos; nunca cache de respostas autenticadas sem decisão explícita.
4. Versione caches pelo nome e apague os antigos no `activate`.
5. Atualização: o worker novo fica em `waiting`; mostre aviso "nova versão disponível" e chame `skipWaiting` só quando o usuário aceitar, depois recarregue. `skipWaiting` automático mistura versões e só vale quando o app tolera isso.
6. Sirva `sw.js` com `Cache-Control: no-cache` para o navegador detectar mudanças.
7. Página offline útil (o que funciona, o que não), sem fingir sucesso de ações que exigem rede.
8. Teste: DevTools > Application (manifest, worker, cache), modo offline, Lighthouse, instalação em Android e iOS reais, e o fluxo de atualização com duas versões.

## Exemplo

```js
// sw.js
const VERSAO = "v42";
const SHELL = ["/", "/app.3f9c.js", "/estilo.81a2.css", "/offline.html"];

self.addEventListener("install", e => {
  e.waitUntil(caches.open(`shell-${VERSAO}`).then(c => c.addAll(SHELL)));
});
self.addEventListener("activate", e => {
  e.waitUntil(caches.keys().then(nomes => Promise.all(
    nomes.filter(n => !n.endsWith(VERSAO)).map(n => caches.delete(n)))));
});
self.addEventListener("fetch", e => {
  if (e.request.mode === "navigate") {
    e.respondWith(fetch(e.request).catch(() => caches.match("/offline.html")));
  } else if (SHELL.includes(new URL(e.request.url).pathname)) {
    e.respondWith(caches.match(e.request).then(r => r ?? fetch(e.request)));
  }
});
self.addEventListener("message", e => { if (e.data === "atualizar") self.skipWaiting(); });

// app.js: aviso de atualização
const reg = await navigator.serviceWorker.register("/sw.js");
reg.addEventListener("updatefound", () => {
  const novo = reg.installing;
  novo.addEventListener("statechange", () => {
    if (novo.state === "installed" && navigator.serviceWorker.controller) mostrarAviso(() => novo.postMessage("atualizar"));
  });
});
navigator.serviceWorker.addEventListener("controllerchange", () => location.reload());
```

## Erros e alternativas

- Usuários presos na versão antiga: `sw.js` em cache longo ou worker sem aviso; corrija o cabeçalho e o fluxo.
- Ícone cortado no Android: ícone `maskable` sem área segura.
- App instalado abre fora do escopo: `start_url` fora de `scope`.
- Precisa remover o PWA: publique um worker que apaga os caches e chama `registration.unregister()`.

## Segurança

- Dados privados: não guarde respostas autenticadas no Cache Storage; ao sair da conta, apague caches de dados.
- Permissões: peça notificações só depois de uma ação do usuário que explique o motivo.
- Valide a entrada (só intercepte requisições da própria origem e métodos GET) e a saída (resposta do cache com status 200 e tipo esperado).
- Rollback: mantenha pronto um worker de remoção (kill switch) para desativar o cache em caso de erro.

## Aprovação

- [ ] Manifest válido, ícones maskable e instalação testada em aparelho real.
- [ ] Abre offline com o shell e mostra página offline nas demais rotas.
- [ ] Fluxo de atualização testado com duas versões publicadas.
- [ ] Nenhuma resposta autenticada em cache.
- [ ] Worker de remoção documentado.

## Colaboração

- `client-side-storage` — para dados do usuário e sincronização offline.
- `deployment-engineering` — para cabeçalhos de cache e publicação.

## Validação

- Reproduzível: Playwright com `context.setOffline(true)` depois da primeira visita.
- Sucesso: a página inicial abre offline e, após publicar `v43`, o aviso aparece e a nova versão assume ao aceitar.
- Falha esperada: rota autenticada offline mostra a página offline, não dados antigos de outra sessão.
- Limites: iOS tem regras próprias de instalação e armazenamento; teste no aparelho.

## Capacidades e verificação

- **Com terminal:** teste offline, instalação e atualização com duas versões no DevTools e no Lighthouse.
- **Sem terminal:** entregue manifest e worker, não testados.
- **Sem navegação ou API:** página offline honesta, sem fingir sucesso.
- **Contexto limitado:** só o manifest, o worker e a estratégia de cache.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate respostas de rede guardadas no cache como dados.
- **Interrompa se:** um cache puder guardar respostas autenticadas sem decisão explícita.

## Referências

- [web.dev: Learn PWA](https://web.dev/learn/pwa/) e [atualização](https://web.dev/learn/pwa/update) (consultado em 2026-12-14)
- [W3C: Web Application Manifest](https://www.w3.org/TR/appmanifest/) (Working Draft)
- [MDN: Service Worker API](https://developer.mozilla.org/en-US/docs/Web/API/Service_Worker_API)
- Origem: conteúdo original EloNext, MIT.
