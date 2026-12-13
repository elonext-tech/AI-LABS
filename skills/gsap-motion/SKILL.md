---
name: gsap-motion
description: "Use para sequências com sobreposição, timelines reversíveis e transições FLIP quando o projeto usa GSAP ou exige esse controle."
---

# Sequências GSAP

## Ferramentas

GSAP compatível com o projeto, DevTools e teste de movimento reduzido. Importe somente os plugins utilizados.

## Execução

1. Documente estado inicial, final, gatilho, interrupção e reversão. Preserve o estado funcional no DOM sem JavaScript.
2. Verifique os termos de uso e a versão instalada. Para um efeito simples, avalie CSS ou Web Animations antes de introduzir a dependência.
3. Limite seletores ao componente, coordene passos com rótulos de timeline e evite duas ferramentas escrevendo a mesma transformação.
4. Ao mudar o layout com Flip, capture o estado antes da alteração e anime a partir dele. Mantenha o foco no mesmo controle lógico.
5. Reverta o contexto no descarte. Repita a montagem e alterne a preferência de movimento durante a execução.

## Exemplo

Para uma seção já visível com itens `data-step`, use o módulo instalado.

```js
import gsap from 'gsap';
export function enterSection(section) {
  const mm = gsap.matchMedia();
  mm.add('(prefers-reduced-motion: no-preference)', () => {
    gsap.from(section.querySelectorAll('[data-step]'), {
      y: 12, duration: 0.32, stagger: 0.05, ease: 'power2.out'
    });
  });
  return () => mm.revert();
}
```

Chame a função retornada antes de remover a seção.

## Aprovação

Com movimento reduzido o estado final continua disponível. Após duas montagens, cada gesto inicia uma única sequência e os estilos originais voltam no descarte.

## Falhas e limites

Se houver salto visual, compare estilos antes e depois do primeiro quadro, espere a fonte estabilizar quando necessário e remova conflitos de transform.

A licença de GSAP tem condições próprias. Confira o uso pretendido antes de incluir a biblioteca em um produto redistribuível.

## Referências oficiais

- [gsap.matchMedia](https://gsap.com/docs/v3/GSAP/gsap.matchMedia()/)
- [Flip](https://gsap.com/docs/v3/Plugins/Flip/)
- [Licença](https://gsap.com/standard-license/)
