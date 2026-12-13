---
name: motion-performance
description: "Use para investigar travamentos, custo de composição, excesso de repintura, consumo de memória e degradação de animações em aparelhos móveis."
---

# Desempenho de animações

## Ferramentas

DevTools Performance e Memory, aparelho representativo, build de produção e cenário de interação repetível.

## Execução

1. Fixe resolução, densidade de pixels, taxa de atualização, versão, rede e duração do teste. Registre o estado inicial e repita o mesmo gesto três vezes.
2. Separe JavaScript, estilo, layout, pintura, composição e GPU. Compare intervalos entre quadros, p95 e tarefas longas com o efeito ligado e desligado.
3. Teste uma intervenção por vez, como agrupar leituras, reduzir partículas, reutilizar buffers ou suspender cenas invisíveis. Compare imagem e custo.
4. Repita abrir e fechar a cena. Procure texturas, eventos e callbacks retidos. Verifique o comportamento após ocultar a aba e reduzir movimento.

## Exemplo

Em uma aba visível, colete intervalos entre callbacks durante o gesto de interesse.

```js
const times = [];
function sample(t) {
  times.push(t);
  if (times.length < 121) return requestAnimationFrame(sample);
  const dt = times.slice(1).map((v, i) => v - times[i]).sort((a, b) => a - b);
  console.log({ p95ms: dt[Math.ceil(dt.length * 0.95) - 1] });
}
requestAnimationFrame(sample);
```

## Aprovação

Registre a comparação antes e depois e o orçamento da tela alvo. A 60 Hz, um intervalo nominal é 16,67 ms. Confirme a experiência se o p95 ultrapassar o limite definido pelo projeto.

## Falhas e limites

Se os resultados variarem, repita em máquina ociosa, registre aquecimento e separe o primeiro carregamento dos ciclos com cache.

requestAnimationFrame mede intervalos de callbacks, sem provar apresentação de quadros ou consumo de energia. Bateria e temperatura exigem teste físico.

## Referências oficiais

- [Chrome DevTools, desempenho](https://developer.chrome.com/docs/devtools/performance/)
- [web.dev, animações](https://web.dev/articles/animations-guide)
- [MDN, requestAnimationFrame](https://developer.mozilla.org/en-US/docs/Web/API/Window/requestAnimationFrame)
