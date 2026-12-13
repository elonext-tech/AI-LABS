---
name: parallax-engineering
description: "Use para deslocar camadas decorativas em função do ponteiro ou da rolagem sem interferir com a leitura e a navegação."
---

# Paralaxe com movimento limitado

## Ferramentas

CSS transform, Pointer Events ou scroll, requestAnimationFrame e emulação de movimento reduzido.

## Execução

1. Separe conteúdo interativo de camadas decorativas. Defina amplitude máxima por camada e margem para que as bordas não apareçam.
2. Normalize coordenadas pelo tamanho real do contêiner. Recalcule a geometria quando o layout mudar e trate dimensões zero.
3. Armazene a entrada mais recente, agende no máximo uma escrita por quadro e transforme somente a camada decorativa.
4. Em dispositivos sem hover, use composição estática para efeitos de ponteiro. Zere deslocamentos e cancele callbacks ao perder foco, sair ou ativar movimento reduzido.

## Exemplo

Calcule o deslocamento horizontal em pixels sem ultrapassar a amplitude configurada.

```js
function offsetX(pointerX, left, width, amplitude = 8) {
  if (width <= 0) return 0;
  const x = 2 * (pointerX - left) / width - 1;
  return Math.max(-1, Math.min(1, x)) * amplitude;
}
console.assert(offsetX(50, 0, 100) === 0);
console.assert(offsetX(125, 0, 100) === 8);
```

## Aprovação

No centro o deslocamento é zero. Os extremos não geram rolagem horizontal. A posição clicável de botões permanece previsível, inclusive com zoom de 200%.

## Falhas e limites

Se a camada oscilar, meça o contêiner fixo em vez do elemento animado. Se a rolagem perder fluidez, remova leituras de layout do caminho de escrita.

Evite sensores de orientação sem necessidade e consentimento. Deslocamentos planos não representam uma cena tridimensional com oclusão.

## Referências oficiais

- [MDN, Pointer Events](https://developer.mozilla.org/en-US/docs/Web/API/Pointer_events)
- [MDN, movimento reduzido](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-motion)
