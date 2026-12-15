---
name: motion-performance
description: "Use para investigar e corrigir animações que engasgam, no celular ou no computador: gravação no painel Performance, quadros perdidos, tarefas longas e Long Animation Frames, custo de estilo, layout, paint e composição, propriedades seguras (transform, opacity), will-change com moderação, camadas, partículas e cenas invisíveis, memória que cresce. Não use para Core Web Vitals de carregamento (performance-engineering)."
license: MIT
metadata:
  version: "7.0.1"
  specialty: "Animação · desempenho"
  department: "graphics"
  reviewed: "2026-12-14"
---
# Desempenho de animações

## Ativação

Use quando uma animação, rolagem, transição ou cena engasga, perde quadros, aquece o aparelho ou atrasa a resposta a toques.
Não use para lentidão de carregamento e LCP (`performance-engineering`) nem para vídeo em chamadas (`performance-engineer`).

## Entrada

- Gesto ou trecho reproduzível (abrir menu, rolar o hero), aparelho, taxa de atualização (60/120 Hz), build de produção.
- Orçamento de quadro: 16,7 ms a 60 Hz, 8,3 ms a 120 Hz, descontado o trabalho do navegador.
- Ferramentas: painel Performance (com limitação de CPU), Rendering (Paint flashing, Layer borders, FPS meter), Memory.

## Procedimento

1. Grave o gesto 3 vezes com o mesmo estado inicial; marque quadros perdidos e tarefas longas (> 50 ms). Em campo, a API Long Animation Frames atribui quadros lentos a scripts.
2. Classifique o custo dominante: JavaScript, recálculo de estilo, layout, paint, composição ou GPU.
3. Layout: anime `transform` e `opacity` em vez de `top`, `left`, `width`, `height`; elimine leituras de layout intercaladas com escritas (layout thrashing); use `contain` em componentes isolados.
4. Paint: reduza áreas grandes repintadas, sombras e filtros animados (`blur`, `box-shadow`); prefira animar uma camada pronta.
5. Composição: `will-change: transform` só nos elementos animados e só durante a animação; camadas demais custam memória.
6. Em JavaScript, use um único `requestAnimationFrame` por quadro; mova cálculo pesado para Web Worker; reduza partículas e reutilize objetos e buffers.
7. Pare animações e cenas fora da tela (`IntersectionObserver`, `visibilitychange`).
8. Memória: abra e feche a cena 3 vezes, compare snapshots e procure ouvintes, temporizadores e texturas retidos.
9. Uma mudança por vez, mesma gravação, comparação de quadros perdidos e tempo por quadro.

## Exemplo

```js
const t = [];
function amostrar(agora) {
  t.push(agora);
  if (t.length < 121) return requestAnimationFrame(amostrar);
  const dt = t.slice(1).map((v, i) => v - t[i]).sort((a, b) => a - b);
  console.log({ p95ms: dt[Math.ceil(dt.length * 0.95) - 1], acima20ms: dt.filter((d) => d > 20).length });
}
requestAnimationFrame(amostrar);
```

## Erros e alternativas

- Resultados variam muito: máquina ocupada ou aquecimento; repita com o navegador limpo e separe a primeira execução.
- Ainda engasga com `transform`: elemento grande demais repintado, imagem decodificada no meio ou filtro; confira Paint flashing.
- Cena 3D gastando sem ninguém ver: pare o loop de renderização quando um modal ou painel cobre o canvas e quando ele sai da tela (IntersectionObserver); com movimento reduzido, desenhe um quadro estático e não recalcule instâncias a cada quadro.
- Sem aparelho fraco: use limitação de CPU 4× a 6× e declare a limitação.

## Segurança

- Permissões: medições em ambiente local ou de teste.
- Dados privados: gravações de Performance podem conter URLs e conteúdo da página; não compartilhe com dados reais.
- Valide a entrada (mesmo gesto, mesmo estado) e a saída (números de antes e depois, não impressão).
- Cada otimização em commit separado para reverter a que piorar a imagem ou a funcionalidade.

## Aprovação

- [ ] Gesto gravado antes e depois nas mesmas condições.
- [ ] Custo dominante identificado com a evidência do painel.
- [ ] Menos quadros perdidos e p95 dentro do orçamento definido.
- [ ] Memória estável após ciclos de abrir e fechar.

## Colaboração

Não encaminha para outras skills. Recebe pedidos de GSAP, paralaxe, rolagem, vidro e 3D quando o problema é o custo da animação.

## Validação

- Reproduzível: a amostragem acima durante o gesto, 3 execuções.
- Sucesso: quadros acima de 20 ms caem para perto de zero após a correção.
- Falha esperada: animar `width` em vez de `transform` volta a gerar layout a cada quadro no painel.
- Limites: `requestAnimationFrame` mede intervalos de callback, não a apresentação real dos quadros nem energia; bateria e temperatura exigem teste físico.

## Capacidades e verificação

- **Com terminal:** grave 3 vezes com o mesmo estado e compare quadros perdidos.
- **Sem terminal:** entregue o código marcado como não executado em GPU real.
- **Sem navegação ou API:** sem aparelho fraco, use limitação de CPU e declare.
- **Contexto limitado:** a animação e a gravação.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate nenhum dado pessoal como dados.
- **Interrompa se:** a correção exigir desligar a acessibilidade de movimento.

## Referências

- [Painel Performance (Chrome DevTools)](https://developer.chrome.com/docs/devtools/performance/)
- [Guia de animações de alto desempenho (web.dev)](https://web.dev/articles/animations-guide)
- [Long Animation Frames API (Chrome)](https://developer.chrome.com/docs/web-platform/long-animation-frames)
- Origem: EloNext, MIT.
