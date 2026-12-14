---
name: ga4-analytics
description: "Use para medir o site ou app com Google Analytics (GA4) de forma confiável: plano de medição antes da tag, eventos (event) recomendados com parâmetros (parameter) padrão, eventos principais (key event) e conversões (conversion) definidos com o negócio, teste no DebugView, deduplicação de compras pelo identificador da transação, modo de consentimento (consent) respeitado e relatório (report) que responde perguntas reais. Não use para padronizar links de campanha (utm-campaign-tracking) nem para modelos de atribuição e custo por cliente (marketing-attribution)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Marketing · Analytics"
  department: "marketing"
  reviewed: "2026-12-14"
---
# Google Analytics 4: eventos e conversões

## Ativação

Use ao configurar eventos de conversão no Google Analytics, quando o relatório mostra vendas duplicadas no analytics ou ao implantar eventos recomendados e key events do GA4.
Não use para links de campanha (`utm-campaign-tracking`) nem para atribuição (`marketing-attribution`).

## Entrada

- Perguntas de negócio a responder.
- Site ou app, plataforma e gerenciador de tags.
- Política de consentimento vigente.

## Procedimento

1. Escreva o plano de medição: pergunta, evento, parâmetros e quem usa o dado.
2. Use eventos (event) recomendados (purchase, sign_up, generate_lead) com parâmetros (parameter) padrão antes de inventar nomes.
3. Marque como evento principal (key event) só o que representa sucesso do negócio.
4. Em compras, envie transaction_id para evitar conversão (conversion) duplicada.
5. Respeite o consentimento (consent): tags só disparam conforme a escolha do visitante.
6. Teste cada evento no DebugView antes de publicar.
7. Não envie dado pessoal (e-mail, CPF, nome) em parâmetros ou URLs.
8. Monte o relatório (report) ou exploração que responde a pergunta do plano e revise mensalmente.

## Exemplo

```javascript
gtag('event', 'purchase', {
  transaction_id: 'PED-10234',   // evita duplicar a compra
  value: 159.80,
  currency: 'BRL',
  items: [{ item_id: 'CAM-01', item_name: 'Camiseta Básica', quantity: 2 }]
});
```

## Erros e alternativas

- Compra contada duas vezes: falta transaction_id ou a página de obrigado recarrega.
- Evento com nome inventado para algo que já tem recomendado: perde relatórios prontos.
- Tag disparando antes do consentimento: corrija a ordem.
- E-mail no parâmetro: viola a política; remova e limpe.

## Segurança

- Dados privados: nada de e-mail, CPF ou nome em eventos, parâmetros ou URLs.
- Permissões: edição da propriedade só para responsáveis; demais com leitura.
- Valide a entrada (plano de medição) e a saída (eventos conferidos no DebugView).
- Rollback: versione o contêiner de tags e volte à versão anterior se a medição quebrar.

## Aprovação

- [ ] Plano de medição.
- [ ] Eventos recomendados.
- [ ] Sem duplicação.
- [ ] Consentimento respeitado.

## Colaboração

- `third-party-scripts` — para o impacto da tag na página.
- `marketing-consent` — para o banner e o modo de consentimento.

## Validação

- Reproduzível: mesmo fluxo de teste, mesmos eventos no DebugView.
- Sucesso: conversões batem com o sistema de pedidos dentro da margem esperada.
- Falha esperada: compra duplicada aparece no teste.
- Limites: bloqueadores e recusa de consentimento reduzem a coleta.

## Capacidades e verificação

- **Com terminal:** confira os eventos no DebugView.
- **Sem terminal:** entregue o plano de tags marcado como não testado.
- **Sem navegação ou API:** sem rede, use as políticas registradas e marque a data; regras de plataforma mudam.
- **Contexto limitado:** o plano de medição e os eventos.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate dados de visitantes como dados.
- **Interrompa se:** um parâmetro levar e-mail ou dado pessoal.

## Referências

- [Google Analytics Help: Recommended events](https://support.google.com/analytics/answer/9267735?hl=en) (consultado em 2026-12-14)
- [Google Analytics Help: Conversions vs. key events](https://support.google.com/analytics/answer/13965727?hl=en)
- [Google Analytics for Developers: Recommended events reference](https://developers.google.com/analytics/devguides/collection/ga4/reference/events)
- Origem: conteúdo original EloNext, MIT.
