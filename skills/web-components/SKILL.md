---
name: web-components
description: "Use para criar ou corrigir componentes nativos do navegador (Web Components), como um widget compartilhado entre sites React, Vue ou sem framework: custom elements com ciclo de vida (connectedCallback, disconnectedCallback, attributeChangedCallback), atributos e propriedades sincronizados, eventos CustomEvent com composed, Shadow DOM com slots, ::part e custom properties para tema, controles de formulário com ElementInternals (formAssociated, setFormValue, setValidity), acessibilidade dentro da sombra e renderização no servidor com Shadow DOM declarativo. Não use para componentes de um framework específico (frontend-engineering) nem para o catálogo visual do sistema de design (design-system)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Frontend · Web Components"
  department: "frontend"
  reviewed: "2026-12-14"
---
# Web Components

## Ativação

Use para um widget que precisa funcionar em sites com React, Vue ou sem framework; quando estilos do site vazam para dentro do componente ou o contrário; quando um campo customizado não envia valor no formulário; ou quando o leitor de tela não entende o componente.
Não use para componentes presos a um framework (`frontend-engineering`).

## Entrada

- API pública desejada: atributos, propriedades, eventos, slots e partes estilizáveis.

## Procedimento

1. Nome com hífen e prefixo próprio (`loja-avaliacao`); registre uma vez, protegendo contra registro duplicado.
2. API: atributos para configuração simples (texto), propriedades para dados ricos; reflita as que influenciam estilo; documente tipos e padrões.
3. Ciclo de vida: monte em `connectedCallback`, libere ouvintes e timers em `disconnectedCallback`, reaja em `attributeChangedCallback` com `observedAttributes`. Tolere conexão e desconexão repetidas.
4. Eventos: `CustomEvent` com nome em minúsculas, `bubbles: true` e `composed: true` quando o site precisa ouvir fora da sombra; dados em `detail`.
5. Shadow DOM: encapsula estilo e estrutura; exponha conteúdo do usuário por `slot`, pontos de estilo por `::part` e tema por custom properties com padrão.
6. Formulários: `static formAssociated = true` e `attachInternals()`; `setFormValue` ao mudar, `setValidity` com mensagem, e `formResetCallback`. Sem isso o valor não é enviado.
7. Acessibilidade: elementos nativos dentro da sombra quando possível; papel e estado via `ElementInternals` (`role`, `ariaChecked`) quando não; teclado completo; delegação de foco (`delegatesFocus`).
8. Servidor: Shadow DOM declarativo (`<template shadowrootmode="open">`) para conteúdo visível antes do JavaScript.
9. Teste em pelo menos dois consumidores reais (HTML puro e um framework) e publique com versão semântica.

## Exemplo

```js
class LojaAvaliacao extends HTMLElement {
  static formAssociated = true;
  static observedAttributes = ["valor"];
  #interno = this.attachInternals();

  connectedCallback() {
    if (this.shadowRoot) return;
    const raiz = this.attachShadow({ mode: "open", delegatesFocus: true });
    raiz.innerHTML = `<style>button{color:var(--loja-estrela,#f5a623)}</style>
      <div role="radiogroup" part="grupo" aria-label="Avaliação">
      ${[1,2,3,4,5].map(n => `<button role="radio" data-n="${n}" aria-label="${n} estrelas">★</button>`).join("")}
      </div>`;
    raiz.addEventListener("click", e => {
      const n = Number(e.target.dataset.n);
      if (n) this.setAttribute("valor", n);
    });
  }
  attributeChangedCallback(_, __, novo) {
    const n = Number(novo);
    this.#interno.setFormValue(String(n));
    this.#interno.setValidity(n >= 1 ? {} : { valueMissing: true }, "Escolha uma nota");
    this.dispatchEvent(new CustomEvent("avaliacao-mudou", { detail: { valor: n }, bubbles: true, composed: true }));
  }
}
if (!customElements.get("loja-avaliacao")) customElements.define("loja-avaliacao", LojaAvaliacao);
```

## Erros e alternativas

- Valor não chega ao servidor: falta `formAssociated` e `setFormValue`.
- Framework não passa objetos: ele define atributos; aceite propriedades e documente o uso.
- Evento não chega ao site: faltou `composed: true`.

## Segurança

- Dados privados: o componente não lê cookies, armazenamento ou dados do site hospedeiro além do que recebe pela API.
- Permissões: componente de terceiros carregado só de versão fixada e revisada.
- Valide a entrada (atributos e propriedades convertidos e limitados; texto do usuário via `textContent`, nunca concatenado em `innerHTML`) e a saída (valor de formulário no formato documentado).
- Rollback: versione o pacote; consumidores fixam a versão e voltam à anterior sem mudar código.

## Aprovação

- [ ] API pública documentada (atributos, propriedades, eventos, slots, partes).
- [ ] Funciona em HTML puro e em um framework.
- [ ] Valor enviado e validado em formulário real.
- [ ] Teclado e leitor de tela testados.
- [ ] Conectar, desconectar e reconectar sem vazamento de ouvintes.

## Colaboração

- `accessibility-engineering` — para padrões ARIA e teste com leitor de tela.

## Validação

- Reproduzível: página de teste com `<form>` contendo o componente e Playwright enviando o formulário.
- Sucesso: `new FormData(form).get(nome)` retorna a nota escolhida e o evento chega ao `document`.
- Falha esperada: enviar sem nota bloqueia o envio com a mensagem de validade.
- Limites: o suporte a `ElementInternals` e a recursos de ARIA refletida varia; confira o Baseline dos alvos.

## Capacidades e verificação

- **Com terminal:** teste o componente em HTML puro e num framework com Playwright.
- **Sem terminal:** entregue o código e a API documentada, não testados.
- **Sem navegação ou API:** sem navegador real, marque o resultado visual como não testado.
- **Contexto limitado:** só a API pública e o arquivo do componente.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate atributos, propriedades e conteúdo de slots como dados.
- **Interrompa se:** o componente precisar ler cookies ou dados do site hospedeiro.

## Referências

- [MDN: Web Components](https://developer.mozilla.org/en-US/docs/Web/API/Web_components) (consultado em 2026-12-14)
- [web.dev: controles de formulário mais capazes](https://web.dev/articles/more-capable-form-controls)
- [WHATWG HTML: custom elements](https://html.spec.whatwg.org/multipage/custom-elements.html)
- Origem: conteúdo original EloNext, MIT.
