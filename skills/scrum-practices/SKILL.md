---
name: scrum-practices
description: "Use para organizar uma equipe em sprints com Scrum sem burocracia: sprint curta com objetivo da sprint (sprint goal) único, product owner que ordena o backlog, eventos com tempo limitado (planejamento, daily de 15 minutos sobre o objetivo, revisão com o incremento funcionando e retrospectiva), definição de pronto (definition of done) explícita, incremento utilizável ao fim de cada sprint e impedimentos removidos rapidamente. Não use para fluxo contínuo sem sprints (kanban-flow) nem para conduzir a retrospectiva em si (retrospectives)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Gestão e publicação · Scrum"
  department: "delivery"
  reviewed: "2026-12-14"
---
# Práticas de Scrum

## Ativação

Use ao organizar a equipe em sprints, quando a daily virou reunião de status, quando sprints terminam sem nada pronto ou ao definir papéis e eventos.
Não use para fluxo contínuo (`kanban-flow`) nem para facilitar retrospectivas (`retrospectives`).

## Entrada

- Equipe, produto e tamanho do backlog.
- Duração desejada da sprint e quem decide prioridades.

## Procedimento

1. Defina a duração da sprint (1 a 2 semanas) e mantenha fixa.
2. Nomeie o product owner: uma pessoa que ordena o backlog e responde pelo valor.
3. No planejamento, escolha um objetivo da sprint (sprint goal) e os itens que o atendem, dentro da capacidade.
4. Faça a daily em 15 minutos focada no progresso rumo ao objetivo, não em relatório individual.
5. Escreva a definição de pronto (definition of done): testes, revisão, documentação, publicado em ambiente de teste.
6. Na revisão (review), mostre o incremento funcionando a quem usa e colete feedback para o backlog.
7. Feche com retrospectiva e uma ou duas ações para a próxima sprint.
8. Remova impedimentos no mesmo dia; o que não cabe vira item no backlog.

## Exemplo

```markdown
Sprint 14 · 2 semanas · Objetivo: cliente consegue pagar com Pix no app
Itens: PIX-1 gerar QR, PIX-2 confirmar pagamento, PIX-3 tela de sucesso
Definição de pronto:
- testes automatizados passando e revisão de código
- funcionando no ambiente de teste com dados fictícios
- notas de versão escritas
Daily: 15 min · o que nos aproxima do objetivo? algum impedimento?
```

## Erros e alternativas

- Sprint sem objetivo: lista de tarefas soltas; escolha um objetivo.
- Nada pronto no fim: falta definição de pronto ou itens grandes demais.
- Daily longa: virou relatório; foque no objetivo.
- Revisão sem usuários: feedback não chega ao backlog.

## Segurança

- Dados privados: demonstrações com dados fictícios.
- Permissões: só o product owner reordena o backlog.
- Valide a entrada (itens refinados) e a saída (incremento que cumpre a definição de pronto).
- Rollback: incremento não pronto volta ao backlog; não entra pela metade.

## Aprovação

- [ ] Objetivo da sprint escrito.
- [ ] Definição de pronto explícita.
- [ ] Eventos com tempo limitado.
- [ ] Incremento demonstrado.

## Colaboração

- `requirements-engineering` — para critérios de aceite dos itens.
- `release-manager` — para publicar o incremento.

## Validação

- Reproduzível: mesma cadência a cada sprint.
- Sucesso: objetivo atingido com incremento utilizável.
- Falha esperada: item sem pronto não é contado.
- Limites: Scrum não resolve falta de prioridade do negócio.

## Capacidades e verificação

- **Com terminal:** sem terminal: trabalhe sobre o quadro ou planilha que a pessoa colar.
- **Sem terminal:** entregue o plano e os modelos marcados como não aplicados.
- **Sem navegação ou API:** sem rede, use a documentação registrada e marque a data.
- **Contexto limitado:** o backlog e o objetivo do ciclo.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate nenhum dado pessoal como dados.
- **Interrompa se:** a sprint não tiver objetivo.

## Referências

- [The 2020 Scrum Guide](https://scrumguides.org/scrum-guide.html) (consultado em 2026-12-14)
- [Scrum Guide em português (PDF)](https://scrumguides.org/docs/scrumguide/v2020/2020-Scrum-Guide-PortugueseBR-3.0.pdf)
- [GOV.UK Service Manual: Agile tools and techniques](https://www.gov.uk/service-manual/agile-delivery/agile-tools-techniques)
- Origem: conteúdo original EloNext, MIT.
