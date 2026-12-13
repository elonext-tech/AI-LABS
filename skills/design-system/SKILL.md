---
name: design-system
description: Use para consolidar tokens e componentes compartilhados. Ative diante de inconsistências repetidas entre telas, temas ou bibliotecas de componentes.
---

# Sistema de design

## Ferramentas

Busca no código, estilos computados, CSS custom properties e Storybook se já adotado.

## Procedimento

1. Inventarie valores e variantes com busca por cores, espaçamentos e raios. Compare estilos computados para identificar usos coincidentes com intenções diferentes.
2. Separe valores primitivos, papéis semânticos e exceções. Exemplo em CSS — defina `--acao-fundo: var(--azul-700)` e use o papel semântico no botão principal.
3. Descreva contrato, marcação nativa e estados normal, foco, pressionado, desabilitado, espera e erro. Migre um consumidor por vez, preservando a API pública.
4. Compare instâncias antes e depois em cada tema, idioma longo e tamanho crítico. Documente quando usar cada variante e como migrar as antigas.

## Verificação e recuperação

**Aprovação** — Os consumidores migrados usam os papéis esperados e preservam comportamento, contraste e dimensões acordadas.

**Se falhar** — Localize a origem na cascata, escopo do tema ou variante. Reverta somente a migração problemática e adicione um caso de teste.

**Limite** — Um componente isolado não justifica uma dependência nova. Não transforme todo valor local em token global.

## Referências oficiais

[Design Tokens Community Group](https://www.designtokens.org/) · [Storybook](https://storybook.js.org/docs)
