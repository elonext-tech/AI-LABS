---
name: client-routing
description: "Use para criar ou corrigir a navegação de aplicações de página única (SPA) e sites com roteamento no cliente: URL como fonte de verdade, history.pushState e popstate, botão voltar e avançar, links profundos que funcionam ao recarregar (fallback do servidor), parâmetros e query string, restauração de rolagem, foco e anúncio da nova página, título por rota, rotas protegidas, carregamento por rota e View Transitions com movimento reduzido. Não use para a estrutura de páginas e menus do site (professional-web-builder) nem para deep links de apps nativos (mobile-app-engineering)."
license: MIT
metadata:
  version: "6.0.0"
  specialty: "Frontend · navegação e roteamento no cliente"
  department: "frontend"
  reviewed: "2026-12-14"
---
# Roteamento no cliente

## Ativação

Use quando o botão voltar não funciona, um link copiado abre a tela errada ou dá 404 ao recarregar, a rolagem volta ao topo ao retornar, o leitor de tela não percebe a troca de página ou o título da aba não muda.
Não use para decidir quais páginas o site terá (`professional-web-builder`) nem para links que abrem um app instalado (`mobile-app-engineering`).

## Entrada

- Lista de rotas com parâmetros, quem pode ver cada uma e o que acontece se o recurso não existir.
- Biblioteca de roteamento (React Router, Vue Router, SvelteKit, Navigation API ou History API direta) e servidor de hospedagem.
- Estados que precisam sobreviver ao recarregar ou ser compartilhados por link (filtros, aba, página da lista).

## Procedimento

1. URL como fonte de verdade: tudo que o usuário espera compartilhar ou recuperar com voltar fica no caminho ou na query string; estado efêmero (menu aberto) fica fora.
2. Navegação: `history.pushState` para nova entrada, `replaceState` para correções (normalizar filtros); ouça `popstate` e renderize a partir da URL, nunca de uma variável paralela.
3. Links reais: `<a href>` para navegar (abrir em nova aba e copiar funcionam); intercepte o clique só para navegação interna sem modificadores (Ctrl, Cmd, botão do meio).
4. Fallback do servidor: toda rota do app devolve o `index.html` com status 200; caminhos que não existem no app mostram a página de não encontrado e, se houver SSR, status 404.
5. Rolagem: para entrada nova, vá ao topo ou à âncora; ao voltar, restaure a posição salva por entrada (`history.scrollRestoration = "manual"` quando o conteúdo carrega depois e a restauração automática falha).
6. Acessibilidade da troca: atualize `document.title`, mova o foco para o `h1` (com `tabindex="-1"`) ou anuncie em região `aria-live`; mantenha o foco no gatilho em trocas parciais (abas).
7. Rotas protegidas: verifique no cliente só para a experiência; a autorização real fica no servidor. Sem sessão, redirecione para entrar com `replaceState` e volte à rota pedida depois.
8. Desempenho: carregue o código por rota (import dinâmico), com estado de carregamento e de erro; pré-carregue no hover ou na intenção.
9. Transições: View Transitions (`document.startViewTransition` ou `@view-transition` entre documentos) só como melhoria progressiva e desligadas com `prefers-reduced-motion`.

## Exemplo

```js
const rotas = [
  { padrao: /^\/$/, tela: () => import("./inicio.js") },
  { padrao: /^\/pedidos\/(\d+)$/, tela: () => import("./pedido.js") },
];
const posicoes = new Map();

async function renderizar() {
  const url = new URL(location.href);
  const rota = rotas.find(r => r.padrao.test(url.pathname));
  const modulo = rota ? await rota.tela() : await import("./nao-encontrado.js");
  const titulo = modulo.montar(document.querySelector("main"), url);
  document.title = `${titulo} · Loja`;
  document.querySelector("main h1")?.focus();
  scrollTo(0, posicoes.get(history.state?.chave) ?? 0);
}

document.addEventListener("click", e => {
  const a = e.target.closest("a[href^='/']");
  if (!a || e.ctrlKey || e.metaKey || e.shiftKey || e.button !== 0) return;
  e.preventDefault();
  posicoes.set(history.state?.chave, scrollY);
  history.pushState({ chave: crypto.randomUUID() }, "", a.href);
  renderizar();
});
addEventListener("popstate", renderizar);
history.scrollRestoration = "manual";
renderizar();
```

## Erros e alternativas

- 404 ao recarregar: falta o fallback no servidor (regra de reescrita para `index.html`).
- Voltar precisa de dois cliques: `pushState` duplicado no carregamento; use `replaceState` na primeira renderização.
- Rolagem restaurada antes do conteúdo: restaure depois que os dados da tela chegarem.
- Muitas rotas e regras complexas: prefira o roteador do framework em vez de expandir um roteador próprio.

## Segurança

- Dados privados: não coloque tokens, e-mails ou dados pessoais na URL (vão para histórico, logs e cabeçalho Referer).
- Permissões: proteção de rota no cliente não é controle de acesso; o servidor valida cada pedido.
- Valide a entrada: parâmetros da URL são entrada do usuário; valide formato e trate como texto (sem `innerHTML`). Valide a saída: redirecionamento pós-login só para caminhos internos da lista permitida.
- Rollback: mudanças de formato de URL mantêm redirecionamentos dos caminhos antigos.

## Aprovação

- [ ] Voltar, avançar, recarregar e abrir em nova aba funcionam em todas as rotas.
- [ ] Link profundo e rota inexistente testados no servidor real.
- [ ] Título, foco e anúncio mudam a cada navegação.
- [ ] Rolagem restaurada ao voltar.
- [ ] Nenhum dado pessoal na URL; redirecionamento só interno.

## Colaboração

- `accessibility-engineering` — para validar foco e anúncio com leitor de tela.
- `frontend-engineering` — para o estado dos componentes dentro de cada tela.

## Validação

- Reproduzível: teste de navegador (Playwright) que navega, volta, recarrega e abre o link direto de cada rota.
- Sucesso: `page.goBack()` mostra a tela anterior na mesma posição de rolagem e o `document.title` correto.
- Falha esperada: `/pedidos/abc` mostra não encontrado; `?voltar=https://externo` não redireciona para fora.
- Limites: View Transitions entre documentos depende do navegador; o fallback sem animação precisa continuar correto.

## Referências

- [MDN: History API](https://developer.mozilla.org/en-US/docs/Web/API/History_API) (consultado em 2026-12-14)
- [MDN: History.scrollRestoration](https://developer.mozilla.org/en-US/docs/Web/API/History/scrollRestoration)
- [MDN: View Transition API](https://developer.mozilla.org/en-US/docs/Web/API/View_Transition_API)
- Origem: conteúdo original EloNext, MIT.
