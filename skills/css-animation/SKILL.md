---
name: css-animation
description: "Use para animações e transições nativas em CSS: transition e @keyframes com transform e opacity, easing e duração por tokens, animação de entrada e saída de elementos (display e allow-discrete, @starting-style), View Transitions API para trocas de estado e de página, will-change com moderação, prefers-reduced-motion e detecção de suporte com alternativa. Não use para timelines GSAP (gsap-motion) nem para animações guiadas por rolagem (cinematic-scroll)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Gráficos · animação em CSS"
  department: "graphics"
  reviewed: "2026-12-14"
---
# Animação em CSS

## Ativação

Use quando um menu, diálogo ou cartão precisa entrar e sair com transição, quando uma troca de página ou de lista pede continuidade visual, quando uma animação CSS engasga ou quando é preciso evitar biblioteca para algo simples.
Não use para sequências complexas com GSAP (`gsap-motion`) nem para narrativas ligadas à rolagem (`cinematic-scroll`).

## Entrada

- Elemento, estados de início e fim, gatilho e duração desejada.
- Tokens de movimento do projeto e navegadores-alvo.

## Procedimento

1. Anime `transform` e `opacity`; evite `width`, `height`, `top` e `left`, que recalculam layout.
2. Duração e easing por tokens (ex.: 150 ms para pequenos, 250 a 300 ms para painéis; saída um pouco mais rápida que a entrada).
3. `transition` para mudança entre dois estados; `@keyframes` para sequências ou repetição.
4. Entrada e saída de elementos que aparecem ou somem: `@starting-style` para o estado inicial e `transition-behavior: allow-discrete` para animar `display` e `overlay` em diálogos e popovers, onde houver suporte.
5. View Transitions: `document.startViewTransition()` para trocas de estado na mesma página, nomes com `view-transition-name` para elementos que continuam; entre páginas, `@view-transition { navigation: auto; }` onde houver suporte.
6. `will-change` só durante a animação e em poucos elementos; não deixe em tudo.
7. `prefers-reduced-motion: reduce`: troque movimento por mudança de opacidade ou nenhuma animação; nada essencial depende de animação.
8. Detecte suporte (`@supports`, `if (document.startViewTransition)`) e mantenha a troca funcionando sem animação.

## Exemplo

```css
dialog[open] { opacity: 1; transform: translateY(0); }
dialog {
  opacity: 0; transform: translateY(12px);
  transition: opacity 200ms ease-out, transform 200ms ease-out,
              overlay 200ms allow-discrete, display 200ms allow-discrete;
}
@starting-style { dialog[open] { opacity: 0; transform: translateY(12px); } }

@media (prefers-reduced-motion: reduce) {
  dialog { transition: opacity 120ms linear; transform: none; }
}
```

```javascript
function trocarFiltro(novo) {
  if (!document.startViewTransition) return aplicarFiltro(novo);   // sem suporte: sem animação
  document.startViewTransition(() => aplicarFiltro(novo));
}
```

## Erros e alternativas

- Animação engasga: propriedade de layout animada.
- Diálogo some sem transição: `display` não anima sem `allow-discrete`.
- Página inteira pisca na View Transition: nenhum elemento com nome compartilhado.
- Movimento em excesso: sem tratamento de movimento reduzido.

## Segurança

- Dados privados: não se aplica.
- Permissões: não se aplica; nenhuma dependência externa.
- Valide a entrada (tokens de duração e easing) e a saída (quadros medidos e movimento reduzido testado).
- Rollback: animações em classes ou camadas CSS isoladas; remover a regra volta ao comportamento sem animação.

## Aprovação

- [ ] Só `transform` e `opacity` animados.
- [ ] Durações e easing por tokens.
- [ ] Movimento reduzido tratado.
- [ ] Funciona sem suporte a recursos novos.

## Colaboração

- `motion-design` — para duração, easing e propósito.
- `motion-performance` — para investigar quadros perdidos.

## Validação

- Reproduzível: página de teste com diálogo, lista filtrada e troca de página.
- Sucesso: transições sem quadros perdidos e troca funcionando em navegador sem suporte.
- Falha esperada: com movimento reduzido, nenhuma translação ocorre.
- Limites: `@starting-style`, `allow-discrete` e View Transitions entre páginas têm suporte variável; confira os navegadores-alvo.

## Capacidades e verificação

- **Com terminal:** grave no painel Performance e confira quadros perdidos.
- **Sem terminal:** entregue o código marcado como não executado em GPU real.
- **Sem navegação ou API:** sem rede, use as bibliotecas e modelos locais.
- **Contexto limitado:** o componente animado.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate nenhum dado pessoal como dados.
- **Interrompa se:** a animação precisar de propriedades que forçam layout a cada quadro.

## Referências

- [W3C: CSS View Transitions Module Level 1](https://www.w3.org/TR/css-view-transitions-1/) (consultado em 2026-12-14)
- [MDN: @starting-style](https://developer.mozilla.org/en-US/docs/Web/CSS/@starting-style)
- [web.dev: Animations guide](https://web.dev/articles/animations-guide)
- Origem: conteúdo original EloNext, MIT.
