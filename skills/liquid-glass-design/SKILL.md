---
name: liquid-glass-design
description: "Use para construir painéis translúcidos, vidro fosco ou materiais refrativos com texto legível e custo de composição controlado."
---

# Vidro e superfícies translúcidas

## Ferramentas

CSS, painel de camadas do navegador, medidor de contraste e imagens representativas de fundos claros, escuros e complexos.

## Execução

1. Separe a finalidade visual do painel de uma simulação física. Para uma interface, comece com superfície opaca legível.
2. Aplique blur apenas em área delimitada quando houver suporte. Evite empilhar filtros e animar desfoque em tela inteira.
3. Para refração geométrica real, use uma malha fechada, material transmissivo, iluminação e reflexão de ambiente. Teste espessura e índice de refração.
4. Valide leitura, foco visível e custo de composição durante a rolagem nos fundos extremos e com preferências de acessibilidade.

## Exemplo

Use um fundo escuro de base. O navegador sem suporte mantém a primeira regra.

```css
.panel { color: #fff; background: #10212d; }
@supports (backdrop-filter: blur(8px)) {
  .panel { background: rgb(16 33 45 / 90%); backdrop-filter: blur(8px); }
}
@media (prefers-reduced-transparency: reduce), (forced-colors: active) {
  .panel { background: Canvas; color: CanvasText; backdrop-filter: none; }
}
```

## Aprovação

O texto normal alcança contraste de pelo menos 4,5:1 sobre o fundo composto testado. A superfície continua distinguível com filtros desativados e ícones de ação continuam visíveis.

## Falhas e limites

Se o fundo afetar a leitura, aumente a opacidade ou remova o filtro. Se houver queda de quadros, limite a área de composição e compare uma versão opaca.

Backdrop-filter desfoca pixels existentes. Não o apresente como refração volumétrica. A preferência por transparência reduzida tem suporte variável.

## Referências oficiais

- [MDN, backdrop-filter](https://developer.mozilla.org/en-US/docs/Web/CSS/backdrop-filter)
- [W3C, contraste](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html)
- [Three.js, material físico](https://threejs.org/docs/#api/en/materials/MeshPhysicalMaterial)
