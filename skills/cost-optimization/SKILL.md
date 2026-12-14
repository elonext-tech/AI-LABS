---
name: cost-optimization
description: "Use para estimar e reduzir custos de nuvem e serviços (Firebase, Cloudflare, AWS, GCP, GitHub Actions, APIs pagas): unidade cobrada, custo por usuário ou requisição, cenários normal, pico e falha, cotas, egress, armazenamento e retenção, cache, lotes, alertas de orçamento e comparação antes de adotar um serviço. Não use só para leituras do Firestore (firebase-zero-cost)."
license: MIT
metadata:
  version: "5.0.0"
  specialty: "Cloud · custos"
  department: "cloud"
  reviewed: "2026-12-13"
---
# Otimização de custos

## Ativação

Use quando a conta subiu, antes de adotar um serviço pago ou para provar que uma arquitetura cabe no orçamento.
Não use para otimizar apenas leituras e listeners do Firestore (`firebase-zero-cost`).

## Entrada

- Serviços, região, plano, página de preços com data e unidade cobrada (requisição, GB, minuto, leitura).
- Consumo atual (faturamento detalhado por serviço e rótulo) e projeção de uso.
- Orçamento e o que é inegociável (latência, disponibilidade, segurança).

## Procedimento

1. Encontre os maiores itens da fatura (o padrão é poucos itens dominarem); comece por eles.
2. Modele por unidade: custo por usuário ativo, por requisição ou por pedido, com fórmula e hipóteses.
3. Cenários: normal, pico e falha (tentativas repetidas e reconexões multiplicam o uso). Limites por segundo, dia e mês separados.
4. Alavancas por tipo: cache e CDN para egress; lotes e menos chamadas ociosas para requisições; retenção e classes frias para armazenamento e logs; tamanho certo e desligamento fora de hora para computação; cache de dependências e concorrência cancelada no CI.
5. Compare alternativas com o mesmo cenário, incluindo custo de migração e de operação.
6. Alertas de orçamento por projeto (alertam, não bloqueiam) e rótulos para atribuir custo.
7. Meça de novo o mesmo cenário depois da mudança, com latência e consistência.

## Exemplo

Seis clientes por três horas consultando a cada 6 s: 6 × (3 × 3600 / 6) = 10.800 consultas por dia; lendo 5 documentos cada, 54.000 leituras antes de reconexões. Com cache de 60 s: 6 × 180 = 1.080 consultas, 5.400 leituras.

## Erros e alternativas

- Fatura não bate com o modelo: faltou egress, logs, armazenamento acumulado ou tentativas.
- Sem preço atual: marque a margem como desconhecida; não declare "custo zero".
- Economia piora a experiência: reverta e procure outra alavanca.

## Segurança

- Permissões: ativar cobrança, mudar plano ou excluir recursos exige autorização do responsável.
- Dados privados: faturas e rótulos sem dados de clientes.
- Valide a entrada (preços com fonte e data) e a saída (custo medido depois da mudança).
- Exclusão de dados ou retenção menor é irreversível: confirme requisitos legais e faça backup antes.

## Aprovação

- [ ] Fórmula, hipóteses, margem e custo por cenário.
- [ ] Maiores itens atacados primeiro, com medida antes e depois.
- [ ] Alertas de orçamento configurados.
- [ ] Nenhuma verificação de segurança removida para economizar.

## Colaboração

- `firebase-zero-cost` — quando o maior item for Firestore.

## Validação

- Reproduzível: planilha ou script com a fórmula e os parâmetros.
- Sucesso: o custo medido no período seguinte fica dentro da margem prevista.
- Falha esperada: uma estimativa sem cenário de pico é recusada.
- Limites: preços e cotas mudam; refaça a conta a cada revisão de preço.

## Referências

- [Preços do Firebase](https://firebase.google.com/pricing) · [Preços de Workers](https://developers.cloudflare.com/workers/platform/pricing/)
- [Cobrança do GitHub Actions](https://docs.github.com/en/billing/concepts/product-billing/github-actions)
- [Alertas de orçamento (Google Cloud)](https://cloud.google.com/billing/docs/how-to/budgets)
- Origem: EloNext, MIT.
