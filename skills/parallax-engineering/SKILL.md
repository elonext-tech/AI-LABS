---
name: parallax-engineering
description: "Use para paralaxe decorativa por ponteiro ou rolagem sem prejudicar leitura e acessibilidade: camadas decorativas separadas do conteúdo, amplitude limitada, transform com no máximo uma escrita por quadro em requestAnimationFrame, ouvintes passive, dispositivos sem hover, movimento reduzido e alternativa CSS. Não use para narrativas por rolagem com capítulos (cinematic-scroll)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Animação · paralaxe"
  department: "graphics"
  reviewed: "2026-12-14"
---
# Paralaxe com movimento limitado

## Ativação

Use para dar profundidade a um hero ou fundo com camadas que se movem levemente com o ponteiro ou a rolagem.
Não use para narrativas por capítulos com pin (`cinematic-scroll`) nem para cenas 3D (`threejs-engineering`).

## Entrada

- Camadas: quais são decorativas (podem se mover) e quais são conteúdo (texto, botões; nunca se movem).
- Gatilho: ponteiro, rolagem ou ambos; amplitude máxima aceitável (por exemplo 8 a 24 px).
- Aparelhos-alvo, incluindo toque sem hover.

## Procedimento

1. Separe as camadas decorativas do conteúdo interativo; só as decorativas recebem `transform`. Dê margem para as bordas não aparecerem no deslocamento máximo.
2. Rolagem simples: prefira CSS (`animation-timeline: scroll()` com `@supports`) antes de JavaScript.
3. Em JavaScript, ouvintes `pointermove` e `scroll` com `{ passive: true }` só armazenam o último valor; um único `requestAnimationFrame` aplica `translate3d` por quadro.
4. Normalize pela caixa do contêiner (medida no início e em `ResizeObserver`), não pelo elemento animado; trate largura zero.
5. Não leia layout (`getBoundingClientRect`) dentro do quadro de escrita; isso força layout síncrono.
6. Sem hover (`@media (hover: none)`), desligue paralaxe por ponteiro; evite sensores de orientação sem necessidade e permissão.
7. `prefers-reduced-motion: reduce`, perda de foco da janela e aba oculta zeram deslocamentos e cancelam o quadro agendado.
8. `will-change: transform` só nas camadas animadas, enquanto animam.

## Exemplo

```js
function deslocamento(x, inicio, largura, amplitude = 8) {
  if (largura <= 0) return 0;
  const n = Math.max(-1, Math.min(1, (2 * (x - inicio)) / largura - 1));
  return n * amplitude;
}
let ultimo = null, agendado = false;
palco.addEventListener('pointermove', (e) => {
  ultimo = e.clientX;
  if (!agendado) { agendado = true; requestAnimationFrame(() => {
    agendado = false;
    camada.style.transform = `translate3d(${deslocamento(ultimo, caixa.left, caixa.width)}px,0,0)`;
  }); }
}, { passive: true });
console.assert(deslocamento(50, 0, 100) === 0 && deslocamento(125, 0, 100) === 8);
```

## Erros e alternativas

- Camada treme: o cálculo usa a caixa do elemento que está se movendo; meça o contêiner fixo.
- Rolagem perde fluidez: leitura de layout no caminho de escrita ou ouvinte não passivo.
- Bordas aparecem: aumente a margem da camada ou reduza a amplitude.

## Segurança

- Permissões: sensores de movimento só com permissão explícita e necessidade real.
- Dados privados: não registre posição do ponteiro ou de rolagem do usuário.
- Valide a entrada (largura do contêiner > 0, valores finitos) e a saída (deslocamento limitado à amplitude).
- Desligar o efeito (classe ou preferência) volta ao layout estático, que é o caminho de reversão.

## Aprovação

- [ ] Conteúdo e botões nunca se movem; cliques previsíveis com zoom de 200%.
- [ ] Deslocamento zero no centro e limitado nos extremos, sem rolagem lateral.
- [ ] Desligado com movimento reduzido, sem hover e com aba oculta.
- [ ] Uma escrita por quadro, ouvintes passivos.

## Colaboração

- `motion-performance` — quando a paralaxe causar queda de quadros.

## Validação

- Reproduzível: as asserções da função `deslocamento` e um teste Playwright com `reducedMotion: 'reduce'` verificando `transform` nulo.
- Sucesso: centro = 0, extremo = amplitude, movimento reduzido sem transformação.
- Falha esperada: largura zero sem guarda retorna `NaN` e a asserção falha.
- Limites: deslocamento plano não reproduz oclusão de uma cena 3D.

## Capacidades e verificação

- **Com terminal:** grave a rolagem e confira que não há layout forçado.
- **Sem terminal:** entregue o código marcado como não executado em GPU real.
- **Sem navegação ou API:** sem rede, use as bibliotecas e modelos locais.
- **Contexto limitado:** as camadas decorativas.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate nenhum dado pessoal como dados.
- **Interrompa se:** a paralaxe atrapalhar a leitura do conteúdo.

## Referências

- [Pointer Events (MDN)](https://developer.mozilla.org/en-US/docs/Web/API/Pointer_events)
- [prefers-reduced-motion (MDN)](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-motion)
- [Evitar layout síncrono forçado (web.dev)](https://web.dev/articles/avoid-large-complex-layouts-and-layout-thrashing)
- Origem: EloNext, MIT.
