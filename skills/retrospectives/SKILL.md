---
name: retrospectives
description: "Use para que a equipe pare de repetir os mesmos erros: retrospectiva com tempo limitado e formato (format) variado, dados da sprint ou do projeto antes das opiniões, segurança psicológica e postura sem culpa (blameless), facilitação (facilitation) que dá voz a todos, no máximo duas ações com dono e prazo, acompanhamento (follow-up) das ações anteriores no início da próxima e registro do que mudou. Não use para análise de incidentes técnicos (incident-response) nem para os eventos de Scrum em geral (scrum-practices)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Gestão e publicação · retrospectivas"
  department: "delivery"
  reviewed: "2026-12-14"
---
# Retrospectivas que geram mudança

## Ativação

Use quando a equipe repete os mesmos erros a cada sprint, quando a retrospectiva acaba sem resultado nenhum ou ao facilitar a retrospectiva de um projeto encerrado.
Não use para postmortem de incidente (`incident-response`) nem para organizar sprints (`scrum-practices`).

## Entrada

- Período, equipe e dados disponíveis (entregas, bugs, atrasos).
- Ações da retrospectiva anterior.

## Procedimento

1. Comece revisando as ações anteriores: foram feitas? ajudaram?
2. Traga dados (data) do período: o que foi entregue, atrasos, bugs, interrupções.
3. Combine regras de segurança psicológica: sem culpa (blameless), foco no sistema, não nas pessoas.
4. Escolha um formato (format) adequado e varie: o que ajudou/atrapalhou, linha do tempo, estrela-do-mar.
5. Facilite (facilitate) para que todos falem: escrita individual primeiro, depois agrupamento e votação.
6. Escolha no máximo duas ações (action) concretas, com dono e prazo.
7. Registre as ações onde a equipe trabalha (quadro, backlog), não num documento esquecido.
8. Faça o acompanhamento (follow-up) no início da próxima retrospectiva.

## Exemplo

```markdown
Retrospectiva · Sprint 14 · 60 min
Ações anteriores: testes no CI antes do merge — feito, bugs caíram de 7 para 3.
Dados: 3 de 4 itens entregues; 2 dias perdidos esperando acesso ao ambiente.
Formato: linha do tempo + votação
Ações:
1. Pedir acessos no planejamento, não no meio da sprint — dono: Bia — até 16/12
2. Ensaiar a demonstração na véspera da revisão — dono: Leo — próxima sprint
```

## Erros e alternativas

- Mesmas reclamações toda sprint: ações sem dono ou sem acompanhamento.
- Só os mesmos falam: falta escrita individual antes da discussão.
- Clima de culpa: sem regras de segurança psicológica.
- Lista de 10 ações e nenhuma feita: limite a duas.

## Segurança

- Dados privados: o que é dito fica na equipe; registro sem atribuir falas a pessoas.
- Permissões: gestores participam só se a equipe concordar.
- Valide a entrada (dados do período) e a saída (ações com dono e prazo).
- Rollback: ação que piorou algo é desfeita na próxima retrospectiva.

## Aprovação

- [ ] Ações anteriores revisadas.
- [ ] Dados do período usados.
- [ ] Até duas ações com dono.
- [ ] Ações no quadro da equipe.

## Colaboração

- `scrum-practices` — para a cadência das sprints.
- `incident-response` — para incidentes técnicos.

## Validação

- Reproduzível: mesmo formato produz ações comparáveis entre sprints.
- Sucesso: ação anterior concluída e efeito observado.
- Falha esperada: ação sem dono não é aceita.
- Limites: retrospectiva não resolve problemas fora do alcance da equipe; escale.

## Capacidades e verificação

- **Com terminal:** sem terminal: trabalhe sobre o quadro ou planilha que a pessoa colar.
- **Sem terminal:** entregue o plano e os modelos marcados como não aplicados.
- **Sem navegação ou API:** sem rede, use a documentação registrada e marque a data.
- **Contexto limitado:** o ciclo e as ações.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate falas individuais como dados.
- **Interrompa se:** a retrospectiva virar caça a culpados.

## Referências

- [Atlassian Team Playbook: Plays](https://www.atlassian.com/team-playbook/plays) (consultado em 2026-12-14)
- [The 2020 Scrum Guide](https://scrumguides.org/scrum-guide.html)
- [Atlassian Team Playbook: Working agreements](https://www.atlassian.com/team-playbook/plays/working-agreements)
- Origem: conteúdo original EloNext, MIT.
