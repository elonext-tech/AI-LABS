---
name: typography-engineering
description: "Use para escolher, carregar e ajustar fontes web e a leitura: escala tipográfica fluida com clamp(), medida e entrelinha, WOFF2, subset com acentos, preload, font-display, fonte de reserva com size-adjust para evitar CLS, fontes variáveis, licença e espaçamento WCAG. Não use para a direção visual completa (premium-web-design)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Design · tipografia web"
  department: "design"
  reviewed: "2026-12-14"
---
# Tipografia e leitura

## Ativação

Use quando a fonte demora, o texto pula ao carregar (CLS), a leitura cansa, os títulos quebram mal ou é preciso definir escala e medidas.
Não use para escolher toda a identidade visual (`premium-web-design`).

## Entrada

- Fontes usadas de fato (painel Fonts/Rendered Fonts do DevTools), pesos e estilos necessários, idiomas e glifos (acentos, símbolos, números tabulares).
- Origem e licença de cada fonte (OFL, comercial) e se a hospedagem própria é permitida.
- Tipos de texto: prosa longa, interface, títulos, tabelas.

## Procedimento

1. Escala: tamanhos em `rem`; títulos fluidos com `clamp()` que combina `rem` e `vw` (o zoom continua funcionando); 3 a 5 níveis.
2. Leitura: medida de 45 a 75 caracteres na prosa (`max-inline-size` em `ch`), entrelinha 1,4–1,7 no texto e 1,05–1,2 nos títulos, parágrafos com espaço consistente.
3. Formato: WOFF2, hospedado no mesmo domínio quando a licença permitir; uma fonte variável substitui vários pesos.
4. Subset: inclua latim estendido para português (acentos, ç, aspas, travessão, símbolos de moeda) e declare `unicode-range`.
5. Carregamento: `font-display: swap` (ou `optional` para fontes não essenciais); `preload` só da fonte do texto acima da dobra, com `crossorigin`.
6. CLS: crie a fonte de reserva com `size-adjust`, `ascent-override`, `descent-override` e `line-gap-override` ajustados à fonte final.
7. Recursos: `font-variant-numeric: tabular-nums` em tabelas e placares; `text-wrap: balance` em títulos curtos onde houver suporte.
8. Teste com zoom de 200%, espaçamento WCAG 1.4.12, palavras longas e a fonte de rede bloqueada.

## Exemplo

```css
@font-face { font-family: "Texto"; src: url(/fonts/texto-var.woff2) format("woff2");
  font-weight: 300 800; font-display: swap; unicode-range: U+0000-00FF, U+0131, U+0152-0153, U+2013-2014, U+2018-201E, U+20AC; }
@font-face { font-family: "Texto Reserva"; src: local("Arial");
  size-adjust: 104%; ascent-override: 92%; descent-override: 24%; line-gap-override: 0%; }
body { font-family: "Texto", "Texto Reserva", system-ui, sans-serif; line-height: 1.55; }
.prosa { max-inline-size: 68ch; }
h1 { font-size: clamp(2rem, 1rem + 4vw, 4rem); line-height: 1.1; text-wrap: balance; }
```

Os percentuais de reserva são ilustrativos; meça com a fonte real (ferramentas como Capsize ou fontaine calculam os valores).

## Erros e alternativas

- Texto invisível ao carregar: falta `font-display` ou o `preload` aponta para outro arquivo.
- CLS na troca de fonte: ajuste os overrides da reserva antes de reduzir tamanhos.
- Licença não permite hospedagem: use o serviço do fornecedor ou outra fonte com licença compatível.

## Segurança

- Permissões: só distribua arquivos de fonte com licença que permita; registre a licença no repositório.
- Dados privados: serviços externos de fontes recebem o IP do visitante; prefira hospedagem própria quando a privacidade importar (LGPD).
- Valide a entrada (arquivo WOFF2 de origem conhecida, glifos necessários presentes) e a saída (texto legível com a fonte bloqueada).
- Troca de fonte em todo o site é mudança ampla: compare capturas e mantenha a declaração anterior para reverter.

## Aprovação

- [ ] Nenhum texto truncado ou sobreposto com zoom de 200% e espaçamento WCAG.
- [ ] CLS da troca de fonte medido e dentro da meta.
- [ ] Glifos do português presentes; licença registrada.
- [ ] Hierarquia reconhecível com a fonte de reserva.

## Colaboração

Não encaminha para outras skills. Recebe pedidos de desempenho, responsividade e direção visual quando o problema é a fonte ou a leitura.

## Validação

- Reproduzível: Lighthouse e Performance com cache limpo, medindo CLS da carga inicial.
- Sucesso: o CLS atribuído à troca de fonte cai para perto de zero após os overrides.
- Falha esperada: removendo a fonte de reserva ajustada, o deslocamento volta a aparecer.
- Limites: a largura de `ch` varia por fonte; CLS de laboratório não substitui dados de campo.

## Capacidades e verificação

- **Com terminal:** meça CLS com a fonte de rede bloqueada e liberada.
- **Sem terminal:** entregue a especificação marcada como não verificada em tela.
- **Sem navegação ou API:** sem rede, use a fonte local e a reserva.
- **Contexto limitado:** a escala e os arquivos de fonte.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate arquivos de fonte licenciados como dados.
- **Interrompa se:** a licença não permitir hospedar a fonte.

## Referências

- [Boas práticas de fontes (web.dev)](https://web.dev/articles/font-best-practices)
- [@font-face e size-adjust (MDN)](https://developer.mozilla.org/en-US/docs/Web/CSS/@font-face/size-adjust)
- [WCAG 2.2: espaçamento de texto](https://www.w3.org/WAI/WCAG22/Understanding/text-spacing.html)
- Origem: EloNext, MIT.
