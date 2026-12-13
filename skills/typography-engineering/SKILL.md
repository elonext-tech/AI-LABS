---
name: typography-engineering
description: Use para ajustar fontes, medidas de texto e estabilidade visual. Ative em problemas de legibilidade, carregamento de fontes, recorte e hierarquia de títulos.
---

# Tipografia e leitura

## Ferramentas

Painéis Fonts e Network, inspeção de layout e medição de CLS no navegador.

## Procedimento

1. Inspecione fontes realmente renderizadas, pesos disponíveis e cobertura dos glifos do idioma. Valide a licença antes de distribuir arquivos.
2. Defina escala em rem, entrelinha relativa e medidas por função. Experimente `max-inline-size: 65ch` na prosa e `font-size: clamp(2rem, 1rem + 4vw, 4rem)` em títulos, ajustando ao conteúdo.
3. Carregue apenas subconjuntos necessários, mantendo acentos e símbolos. Compare as métricas com a fonte de reserva. Bloqueie a fonte de rede e confirme acesso ao conteúdo.
4. Teste zoom de 200%, espaçamento de texto WCAG 1.4.12, palavras extensas e números. Meça deslocamento na primeira carga e após cache.

## Verificação e recuperação

**Aprovação** — Nenhum texto ou controle fica truncado, inacessível ou sobreposto. A hierarquia continua reconhecível com a fonte de reserva.

**Se falhar** — Revise alturas fixas e min-width. Ajuste quebra de linha e métricas da fonte de reserva antes de reduzir o tamanho do texto.

**Limite** — A largura em ch varia com a fonte. CLS de laboratório não substitui dados reais de navegação.

## Referências oficiais

[WCAG — espaçamento](https://www.w3.org/WAI/WCAG22/Understanding/text-spacing.html) · [web.dev — fontes](https://web.dev/articles/font-best-practices)
