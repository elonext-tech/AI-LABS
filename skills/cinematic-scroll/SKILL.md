---
name: cinematic-scroll
description: "Use para sincronizar capítulos, movimentos de câmera ou revelações com a posição de rolagem."
---

# Narrativa guiada pela rolagem

## Ferramentas

HTML semântico, CSS Scroll-driven Animations ou ScrollTrigger já instalado, teclado e DevTools.

## Execução

1. Garanta uma sequência legível de seções com âncoras diretas. Mapeie os marcos narrativos e defina um início e um fim estáveis.
2. Prefira uma timeline de visualização CSS para efeitos locais. Para várias trilhas sincronizadas, use uma timeline de ScrollTrigger com scrub e encerramento explícito.
3. Não intercepte a roda do mouse, o toque ou as teclas de navegação. Limite períodos fixos e preserve a ordem do foco.
4. Após o carregamento de fontes e imagens recompute as distâncias, se necessário. Teste rolagem inversa, salto por âncora e restauração de histórico.

## Exemplo

Mantenha o texto no fluxo e anime apenas um elemento decorativo.

```css
@keyframes enter { from { transform: translateY(16px); } to { transform: none; } }
@supports (animation-timeline: view()) {
  @media (prefers-reduced-motion: no-preference) {
    .ornament {
      animation: enter linear both;
      animation-timeline: view();
      animation-range: entry 0% entry 100%;
    }
  }
}
```

## Aprovação

Cada capítulo é alcançável via teclado e URL direta. Com movimento reduzido ou scripts desativados todas as informações permanecem acessíveis.

## Falhas e limites

Se a cena travar ou o conteúdo saltar, retire a fixação, examine o elemento rolável real, dimensões reservadas e transformações de ancestrais.

Uma trilha que acompanha o scroll não tem duração fixa. Não vincule leitura obrigatória a uma janela de tempo.

## Referências oficiais

- [W3C, scroll animations](https://www.w3.org/TR/scroll-animations-1/)
- [GSAP, ScrollTrigger](https://gsap.com/docs/v3/Plugins/ScrollTrigger/)
- [WCAG, animações por interação](https://www.w3.org/WAI/WCAG22/Understanding/animation-from-interactions.html)
