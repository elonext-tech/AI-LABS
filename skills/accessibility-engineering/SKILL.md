---
name: accessibility-engineering
description: Use para auditar e corrigir barreiras de acesso na interface. Ative em páginas, navegação, formulários, diálogos e componentes interativos que exigem acessibilidade.
---

# Acessibilidade aplicada

## Ferramentas

Teclado, árvore de acessibilidade, medidor de contraste, leitor de tela quando disponível e axe-core como apoio.

## Procedimento

1. Inspecione idioma, regiões, títulos, rótulos e nomes acessíveis. Prefira elementos HTML nativos e texto alternativo que cumpra a função da imagem.
2. Percorra Tab e Shift+Tab, confirme seleção por teclado, foco visível e retorno ao botão de origem após fechar um diálogo. Verifique se avisos de erro chegam ao leitor de tela.
3. Confira contraste AA de 4,5:1 para texto normal e 3:1 para texto grande. Avalie componentes e gráficos essenciais segundo 1.4.11. Teste alvos de 24 por 24 pixels CSS ou exceções de 2.5.8.
4. Verifique refluxo a 320 pixels CSS e movimento reduzido. Execute análise automatizada também com menus abertos, erros visíveis e estados dinâmicos. Registre barreiras por critério, impacto e reprodução.

## Verificação e recuperação

**Aprovação** — Os critérios aplicáveis verificados passam e os fluxos essenciais são operáveis por teclado. Registre separadamente o que ainda requer teste manual.

**Se falhar** — Corrija a semântica de origem e repita a jornada afetada. Não oculte controles ou suprima diagnósticos para melhorar a pontuação.

**Limite** — Ferramentas automáticas cobrem apenas parte da WCAG. Não declare conformidade integral a partir delas.

## Referências oficiais

[WCAG 2.2](https://www.w3.org/TR/WCAG22/) · [WAI-ARIA APG](https://www.w3.org/WAI/ARIA/apg/) · [axe-core](https://github.com/dequelabs/axe-core)
