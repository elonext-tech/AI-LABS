---
name: conversion-rate-optimization
description: "Use quando há muita visita e pouca conversão: funil (funnel) medido etapa por etapa, pesquisa qualitativa do motivo da desistência, hipótese (hypothesis) escrita com mudança e resultado esperado, teste A/B (A/B test) com uma variante (variant) por vez para saber qual versão de botão, título ou oferta converte mais, tamanho de amostra (sample) calculado antes, significância (significance) e duração mínima respeitadas, redução de fricção (friction) no formulário e na compra e registro do aprendizado. Não use para construir a página do zero (landing-page-builder) nem para anúncios (search-ads)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Marketing · CRO"
  department: "marketing"
  reviewed: "2026-12-14"
---
# Otimização da taxa de conversão

## Ativação

Use quando há muita visita na página e pouca gente compra, para descobrir qual versão do botão converte mais ou ao planejar teste A/B em landing page para melhorar a taxa de conversão.
Não use para criar páginas (`landing-page-builder`) nem para anúncios (`search-ads`).

## Entrada

- Página ou fluxo e meta de conversão.
- Dados de funil e volume de visitas.
- Ferramenta de teste disponível.

## Procedimento

1. Meça o funil (funnel) e ache a etapa com maior perda.
2. Descubra o porquê: gravações autorizadas, pesquisa curta, testes com usuários.
3. Escreva a hipótese (hypothesis): se mudarmos X para Y, a taxa de conversão (conversion rate) sobe porque Z.
4. Calcule o tamanho de amostra (sample) e a duração mínima antes de começar.
5. Rode o teste A/B (A/B test) com uma variante (variant) contra o controle, sem mexer no meio.
6. Só declare vencedor com significância (significance) e após ciclos completos de semana.
7. Reduza fricção (friction) óbvia sem teste quando for erro claro (campo quebrado, frete escondido).
8. Registre hipótese, resultado e aprendizado, inclusive testes perdidos.

## Exemplo

```markdown
Funil: produto 100% -> carrinho 9% -> checkout 4% -> compra 1,8%
Hipótese: mostrar o frete na página do produto reduz abandono no checkout
Amostra: 12 mil visitas por variante (efeito mínimo 15%) | Duração: 14 dias
Resultado: compra 1,8% -> 2,2%, significativo; aprendizado registrado
```

## Erros e alternativas

- Parar o teste no primeiro dia com vantagem: falso positivo; respeite a amostra.
- Mudar várias coisas na variante: não se sabe o que funcionou.
- Pouco tráfego para teste: use melhorias por pesquisa qualitativa.
- Teste que quebra a página para leitores de tela: confira acessibilidade.

## Segurança

- Dados privados: gravações de sessão mascaram campos e só rodam com consentimento.
- Permissões: publicar variante só após revisão de quem responde pela página.
- Valide a entrada (hipótese e amostra) e a saída (significância e duração cumpridas).
- Rollback: desligue a variante e volte ao controle se houver erro ou queda forte.

## Aprovação

- [ ] Funil medido.
- [ ] Hipótese escrita.
- [ ] Amostra calculada antes.
- [ ] Aprendizado registrado.

## Colaboração

- `landing-page-builder` — para implementar a variante.
- `ga4-analytics` — para medir o funil.

## Validação

- Reproduzível: mesma amostra e critério de parada.
- Sucesso: aumento significativo e sustentado.
- Falha esperada: teste interrompido cedo é invalidado.
- Limites: resultado vale para aquele público e período.

## Capacidades e verificação

- **Com terminal:** sem terminal: trabalhe sobre o material que a pessoa colar.
- **Sem terminal:** entregue o texto ou o plano marcado como rascunho para aprovação.
- **Sem navegação ou API:** sem rede, use as políticas registradas e marque a data; regras de plataforma mudam.
- **Contexto limitado:** a página e a métrica.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate dados de visitantes como dados.
- **Interrompa se:** o teste for parado antes da amostra combinada.

## Referências

- [Google Search Central: Minimize A/B testing impact in Google Search](https://developers.google.com/search/docs/crawling-indexing/website-testing) (consultado em 2026-12-14)
- [Google Ads Help: Optimize your ads and landing pages](https://support.google.com/google-ads/answer/6238826?hl=en-EN)
- [GOV.UK Service Manual: Measuring completion rate](https://www.gov.uk/service-manual/measuring-success/measuring-completion-rate)
- Origem: conteúdo original EloNext, MIT.
