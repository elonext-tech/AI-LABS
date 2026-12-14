---
name: kanban-flow
description: "Use para melhorar o fluxo de trabalho com Kanban quando há trabalho demais começado e pouco terminado ou o time (suporte, operação) trabalha em fluxo contínuo sem sprints: quadro (board) com etapas reais, limite de trabalho em andamento (WIP) por etapa, políticas explícitas de entrada e saída, métricas de fluxo (tempo de ciclo, vazão, idade do item, WIP), gargalo atacado em vez de mais gente, classes de serviço para urgências e revisão regular do sistema. Não use para sprints com objetivo fixo (scrum-practices) nem para previsão de datas (estimation-forecasting)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Gestão e publicação · Kanban"
  department: "delivery"
  reviewed: "2026-12-14"
---
# Fluxo de trabalho com Kanban

## Ativação

Use quando há trabalho demais começado e nada termina, ao montar quadro de tarefas para suporte ou operação sem sprints ou para medir quanto tempo as coisas levam.
Não use para sprints (`scrum-practices`) nem para prever datas com simulação (`estimation-forecasting`).

## Entrada

- Tipo de trabalho, etapas atuais e volume.
- Quem faz o quê e de onde vêm os pedidos.

## Procedimento

1. Desenhe o quadro com as etapas reais do trabalho, do pedido à entrega.
2. Defina limite de WIP por etapa (comece com o número de pessoas) e respeite: não puxe novo antes de terminar.
3. Escreva políticas explícitas: quando um item entra, o que é pronto em cada etapa.
4. Meça tempo de ciclo (do início ao fim), vazão (itens por semana) e idade dos itens em andamento.
5. Ataque o gargalo: onde os itens envelhecem; ajude a etapa em vez de começar mais coisas.
6. Crie classes de serviço para urgência real, com limite para não virar regra.
7. Faça revisão quinzenal do fluxo com as métricas e ajuste limites e políticas.
8. Mostre a idade dos itens no quadro para agir antes de atrasar.

## Exemplo

```markdown
| A fazer | Análise (WIP 2) | Desenvolvimento (WIP 3) | Revisão (WIP 2) | Feito |
|---|---|---|---|---|
| 12 itens | SUP-88 (2 dias) | SUP-81 (6 dias ⚠) · SUP-84 · SUP-86 | SUP-79 | 9 esta semana |
Políticas: puxa da esquerda só com vaga; urgência expressa no máximo 1 por vez.
Métricas: tempo de ciclo p85 = 8 dias · vazão = 9 itens/semana
```

## Erros e alternativas

- Tudo em andamento, nada pronto: WIP sem limite.
- Limite ignorado: sem política explícita nem revisão.
- Urgências o tempo todo: classe expressa sem limite.
- Gargalo escondido: falta medir a idade dos itens.

## Segurança

- Dados privados: cartões sem dados pessoais de clientes; use referências aos chamados.
- Permissões: a equipe ajusta limites e políticas na revisão.
- Valide a entrada (pedidos com informação mínima) e a saída (item cumpre a política de pronto).
- Rollback: mudanças de limite registradas e revertidas se o fluxo piorar.

## Aprovação

- [ ] Etapas reais no quadro.
- [ ] WIP por etapa.
- [ ] Políticas explícitas.
- [ ] Métricas de fluxo acompanhadas.

## Colaboração

- `scrum-practices` — quando a equipe precisa de sprints.
- `quality-metrics` — para métricas de entrega.

## Validação

- Reproduzível: métricas calculadas do histórico do quadro.
- Sucesso: tempo de ciclo cai após limitar WIP.
- Falha esperada: puxar além do limite aparece no quadro.
- Limites: Kanban não define prioridade; isso vem do negócio.

## Capacidades e verificação

- **Com terminal:** sem terminal: trabalhe sobre o quadro ou planilha que a pessoa colar.
- **Sem terminal:** entregue o plano e os modelos marcados como não aplicados.
- **Sem navegação ou API:** sem rede, use a documentação registrada e marque a data.
- **Contexto limitado:** o quadro e as políticas.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate nenhum dado pessoal como dados.
- **Interrompa se:** não houver limite de WIP combinado.

## Referências

- [The Kanban Guide](https://kanbanguides.org/the-kanban-guide/) (consultado em 2026-12-14)
- [ProKanban: The Basic Metrics of Flow](https://prokanban.org/blog/the-kanban-pocket-guide-chapter-6-the-basic-metrics-of-flow)
- [ProKanban: The Kanban Guide](https://prokanban.org/the-kanban-guide)
- Origem: conteúdo original EloNext, MIT.
