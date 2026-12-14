---
name: capacity-planning-teams
description: "Use para não sobrecarregar a equipe com projetos demais: capacidade (capacity) real descontando férias, feriados, reuniões e plantão, fator de foco (focus factor) medido, reserva para trabalho não planejado (unplanned) e manutenção, alocação (allocation) por prioridade e não por pressão, limite de projetos simultâneos por pessoa, sinais de sobrecarga (overload) acompanhados e replanejamento a cada trimestre (quarter). Não use para capacidade de servidores (autoscaling-capacity) nem para previsão de prazos (estimation-forecasting)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Gestão e publicação · capacidade da equipe"
  department: "delivery"
  reviewed: "2026-12-14"
---
# Capacidade das equipes

## Ativação

Use quando a equipe está sobrecarregada com projetos demais, para saber quantos projetos a equipe consegue assumir no trimestre ou ao planejar férias e feriados.
Não use para escalar servidores (`autoscaling-capacity`) nem para datas de entrega (`estimation-forecasting`).

## Entrada

- Pessoas, dedicação, férias e feriados do período.
- Projetos pedidos, prioridades e histórico de trabalho não planejado.

## Procedimento

1. Calcule dias disponíveis por pessoa no período, descontando férias, feriados e treinamentos.
2. Desconte reuniões, plantão e suporte pelo fator de foco (focus factor) medido no histórico.
3. Reserve uma parte para trabalho não planejado (unplanned) e manutenção, com base no histórico (por exemplo 20%).
4. Ordene os projetos por prioridade e aloque até a capacidade, não além.
5. Limite projetos simultâneos por pessoa (idealmente um principal).
6. Torne visível o que fica de fora por falta de capacidade e quem decidiu.
7. Acompanhe sinais de sobrecarga (overload): horas extras, atrasos em série, plantão pesado.
8. Replaneje a cada trimestre (quarter) e quando a prioridade mudar.

## Exemplo

```markdown
Capacidade T1 2027 · equipe de 5 pessoas
Dias úteis: 5 × 60 = 300 · férias e feriados: -32 → 268
Fator de foco medido: 0,7 → 188 dias de projeto
Reserva para não planejado (histórico 20%): -38 → 150 dias
Alocação por prioridade:
1. Agendamento online — 90 dias ✓
2. App do profissional — 60 dias ✓
3. Integração com planos — 70 dias ✗ (não cabe; decisão: diretoria, T2)
```

## Erros e alternativas

- Equipe exausta: planejamento com 100% de capacidade.
- Projetos atrasam juntos: pessoas divididas em muitos projetos.
- Surpresas toda semana: sem reserva para trabalho não planejado.
- Ninguém sabe o que ficou de fora: corte não comunicado.

## Segurança

- Dados privados: férias e ausências agregadas, sem motivo pessoal.
- Permissões: dados individuais só para a liderança direta.
- Valide a entrada (calendário e histórico) e a saída (alocação ≤ capacidade).
- Rollback: replanejamento registrado quando prioridades mudam.

## Aprovação

- [ ] Capacidade real calculada.
- [ ] Reserva para não planejado.
- [ ] Alocação por prioridade.
- [ ] Cortes comunicados.

## Colaboração

- `estimation-forecasting` — para prazos dentro da capacidade.
- `roadmap-planning` — para alinhar o que cabe.

## Validação

- Reproduzível: mesmo calendário e fator dão a mesma capacidade.
- Sucesso: horas extras caem e entregas ficam previsíveis.
- Falha esperada: projeto além da capacidade aparece como não alocado.
- Limites: fator de foco muda com a equipe; recalcule.

## Capacidades e verificação

- **Com terminal:** sem terminal: trabalhe sobre o quadro ou planilha que a pessoa colar.
- **Sem terminal:** entregue o plano e os modelos marcados como não aplicados.
- **Sem navegação ou API:** sem rede, use a documentação registrada e marque a data.
- **Contexto limitado:** as pessoas e os projetos.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate dados de férias e saúde como dados.
- **Interrompa se:** o plano usar 100% da capacidade.

## Referências

- [GOV.UK Service Manual: Planning in agile](https://www.gov.uk/service-manual/agile-delivery/planning-agile) (consultado em 2026-12-14)
- [ProKanban: Monte Carlo Simulations, Accuracy, and Unplanned Work](https://prokanban.org/blog/monte-carlo-simulations-accuracy-and-unplanned-work-a-case-study)
- [PMI: Managing and Leading Small Projects](https://www.pmi.org/learning/library/managing-leading-small-projects-7245)
- Origem: conteúdo original EloNext, MIT.
