---
name: responsive-design
description: "Use para implementar ou corrigir layout fluido, navegação móvel, orientação, zoom e adaptação de componentes ao espaço disponível."
---

# Design responsivo

## Quando usar

Use para implementar ou corrigir layout fluido, navegação móvel, orientação, zoom e adaptação de componentes ao espaço disponível.

## Ferramentas

Inspetor de layout CSS e navegador com emulação de viewport. Use Playwright para repetir o mesmo cenário em várias dimensões e aparelho real quando disponível.

## Procedimento

1. Confira a meta viewport e registre os tamanhos nos quais o conteúdo se sobrepõe, é cortado ou causa rolagem horizontal da página.
2. Comece pelo componente mais estreito. Use Grid ou Flexbox, dimensões intrínsecas e limites fluidos. Escolha pontos de quebra quando o conteúdo deixar de caber. Para componentes reutilizados, avalie consultas ao contêiner.
3. Trate palavras extensas, imagens, áreas seguras, teclado virtual, cabeçalhos fixos e controles que dependem de hover. Preserve a ordem de leitura no DOM.
4. Percorra 320, 375, 390, 768, 1024, 1440 e 1920 pixels. Registre a altura e o navegador. Teste também entre pontos de quebra, em paisagem, com texto ampliado e com navegação por teclado.
5. Capture telas repetíveis de menus, formulários e modais abertos. Confira se o foco não fica oculto pelo rodapé.

## Exemplo

No console, compare `document.documentElement.scrollWidth` com `document.documentElement.clientWidth`. Se houver excesso, inspecione os limites dos filhos. Em uma grade, avalie `minmax(0, 1fr)` e quebra de texto antes de ocultar o overflow.

## Aprovação

Não há rolagem horizontal acidental da página, recorte de conteúdo essencial ou ações inacessíveis. Documente áreas bidimensionais com rolagem interna intencional.

## Tratamento de erros

Reduza o caso ao elemento que excede o contêiner. Verifique min-width, transformações e larguras fixas. Reteste os dois lados de cada quebra alterada.

## Limitações

Emulação não confirma comportamento de teclado físico, barras móveis ou gestos no aparelho real. Declare as combinações não testadas.

## Referências oficiais

- [Consultas ao contêiner](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_containment/Container_queries)
- [WCAG 2.2 sobre reflow](https://www.w3.org/WAI/WCAG22/Understanding/reflow.html)
- [Emulação com Playwright](https://playwright.dev/docs/emulation)
