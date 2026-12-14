---
name: backlog-management
description: "Use para manter o backlog útil e ordenado e priorizar o que a equipe faz primeiro: itens escritos como história (story) com valor e critério de aceite, ordem por valor e custo do atraso (cost of delay) em vez de urgência de quem grita mais, refinamento (refinement) contínuo dos próximos itens, itens grandes cortados em fatias (slice) verticais entregáveis, itens velhos descartados (prune) com regra clara e um único dono da ordem. Não use para requisitos detalhados (requirements-engineering) nem para o roadmap de longo prazo (roadmap-planning)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Gestão e publicação · backlog"
  department: "delivery"
  reviewed: "2026-12-14"
---
# Gestão do backlog

## Ativação

Use quando o backlog tem centenas de itens velhos, para decidir como priorizar o que a equipe faz primeiro ou quando itens chegam grandes demais para a sprint.
Não use para especificação detalhada (`requirements-engineering`) nem para temas do ano (`roadmap-planning`).

## Entrada

- Backlog atual, metas e quem pede itens.
- Capacidade da equipe e cadência de entregas.

## Procedimento

1. Defina um único dono da ordem do backlog.
2. Escreva cada item como história (story): para quem, o quê, por quê e critério de aceite.
3. Ordene por valor e custo do atraso (cost of delay) dividido pelo esforço, não pela ordem de chegada.
4. Refine (refinement) continuamente só os próximos itens, cerca de duas sprints de trabalho.
5. Corte itens grandes em fatias (slice) verticais que entregam valor sozinhas.
6. Descarte (prune) itens sem movimento há meses, com aviso a quem pediu.
7. Mantenha o topo do backlog visível para a equipe e as partes interessadas.
8. Revise a ordem quando metas ou dados mudarem.

## Exemplo

```markdown
| Item | Valor (1-10) | Custo do atraso | Esforço | Pontuação | Ação |
|---|---|---|---|---|---|
| Pix no checkout | 9 | alto (campanha dia 20) | 3 | 6,0 | topo |
| Exportar relatório em PDF | 5 | baixo | 2 | 2,5 | refinar |
| Tema escuro | 3 | nenhum | 3 | 1,0 | descartar? (8 meses parado) |
Fatia do Pix: gerar QR e confirmar pagamento (sem estorno nesta fatia).
```

## Erros e alternativas

- Backlog infinito: sem regra de descarte.
- Prioridade de quem grita mais: falta critério de valor e custo do atraso.
- Item não cabe na sprint: corte em fatias verticais.
- Refinamento de tudo: perda de tempo com itens distantes.

## Segurança

- Dados privados: itens sem dados pessoais de clientes; use referências.
- Permissões: só o dono reordena; todos podem sugerir.
- Valide a entrada (item com valor e aceite) e a saída (fatia entregável).
- Rollback: itens descartados ficam arquivados e podem voltar.

## Aprovação

- [ ] Dono da ordem definido.
- [ ] Critério de ordem escrito.
- [ ] Topo refinado.
- [ ] Regra de descarte aplicada.

## Colaboração

- `requirements-engineering` — para detalhar critérios de aceite.
- `roadmap-planning` — para alinhar com os temas.

## Validação

- Reproduzível: critério aplicado por outra pessoa dá ordem parecida.
- Sucesso: topo pronto para a próxima sprint.
- Falha esperada: item sem valor claro não sobe.
- Limites: pontuações são estimativas; revise com dados.

## Capacidades e verificação

- **Com terminal:** sem terminal: trabalhe sobre o quadro ou planilha que a pessoa colar.
- **Sem terminal:** entregue o plano e os modelos marcados como não aplicados.
- **Sem navegação ou API:** sem rede, use a documentação registrada e marque a data.
- **Contexto limitado:** o backlog e os critérios.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate dados de clientes nos itens como dados.
- **Interrompa se:** a priorização não tiver critério de valor.

## Referências

- [The 2020 Scrum Guide](https://scrumguides.org/scrum-guide.html) (consultado em 2026-12-14)
- [GOV.UK Service Manual: Agile tools and techniques](https://www.gov.uk/service-manual/agile-delivery/agile-tools-techniques)
- [GOV.UK Service Manual: Planning in agile](https://www.gov.uk/service-manual/agile-delivery/planning-agile)
- Origem: conteúdo original EloNext, MIT.
