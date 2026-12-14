---
name: okr-goal-setting
description: "Use para definir metas trimestrais claras com OKR: poucos objetivos (objective) qualitativos e inspiradores, três a cinco resultados-chave (key result) mensuráveis com linha de base e alvo, resultados e não tarefas, alinhamento (alignment) com a estratégia e entre equipes, acompanhamento (check-in) semanal com confiança, nota no fim do trimestre e OKR separado de avaliação individual. Não use para roadmap de produto (roadmap-planning) nem para métricas de qualidade de software (quality-metrics)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Gestão e publicação · OKRs"
  department: "delivery"
  reviewed: "2026-12-14"
---
# Metas com OKRs

## Ativação

Use ao definir metas trimestrais da equipe, quando as metas são vagas e ninguém sabe se cumpriu ou ao alinhar metas entre áreas.
Não use para temas do roadmap (`roadmap-planning`) nem para indicadores de qualidade (`quality-metrics`).

## Entrada

- Estratégia e metas da empresa no período.
- Métricas disponíveis e linha de base.

## Procedimento

1. Escolha no máximo 3 objetivos (objective) por equipe no trimestre, qualitativos e ligados à estratégia.
2. Para cada objetivo, escreva de 3 a 5 resultados-chave (key result) mensuráveis com linha de base e alvo.
3. Confira que cada resultado-chave mede resultado, não tarefa (lançar X é tarefa; aumentar Y é resultado).
4. Garanta alinhamento (alignment): ligação com metas da empresa e dependências entre equipes.
5. Faça acompanhamento (check-in) semanal com progresso e nível de confiança.
6. Ajuste iniciativas no caminho; mude o OKR só com motivo registrado.
7. No fim do trimestre (quarter), dê nota de 0 a 1 e registre aprendizados.
8. Não use OKR para avaliação individual de desempenho; isso distorce as metas.

## Exemplo

```markdown
Objetivo: Pacientes marcam consultas sem precisar ligar
KR1: agendamentos online de 0% para 50% do total (linha de base: dez/2026)
KR2: ligações para marcar consulta de 1.200 para 600 por mês
KR3: satisfação com o agendamento ≥ 4,5 de 5 em pesquisa no app
Iniciativas (não são KRs): agenda online, lembrete por e-mail, botão no site
Check-in: segundas, progresso + confiança (alta, média, baixa)
```

## Erros e alternativas

- Metas vagas: resultado-chave sem número nem linha de base.
- Lista de tarefas disfarçada: KR que é entrega, não resultado.
- Metas esquecidas: sem acompanhamento semanal.
- Metas conservadoras: OKR usado em avaliação individual.

## Segurança

- Dados privados: métricas agregadas, sem dados de pessoas.
- Permissões: liderança aprova objetivos; equipe propõe KRs.
- Valide a entrada (linha de base medida) e a saída (nota com evidência).
- Rollback: mudança de OKR registrada com motivo.

## Aprovação

- [ ] Objetivos ligados à estratégia.
- [ ] Cada KR mensurável, com linha de base.
- [ ] Check-in semanal.
- [ ] Nota e aprendizados no fim.

## Colaboração

- `quality-metrics` — quando o KR é de qualidade.
- `stakeholder-communication` — para comunicar as metas.

## Validação

- Reproduzível: KR calculado da mesma fonte por qualquer pessoa.
- Sucesso: decisões do trimestre guiadas pelos KRs.
- Falha esperada: KR sem linha de base volta para reescrita.
- Limites: OKR não substitui estratégia.

## Capacidades e verificação

- **Com terminal:** sem terminal: trabalhe sobre o quadro ou planilha que a pessoa colar.
- **Sem terminal:** entregue o plano e os modelos marcados como não aplicados.
- **Sem navegação ou API:** sem rede, use a documentação registrada e marque a data.
- **Contexto limitado:** os objetivos e a estratégia.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate avaliações individuais como dados.
- **Interrompa se:** o OKR for usado em avaliação individual.

## Referências

- [Google re:Work: Set goals with OKRs](https://rework.withgoogle.com/en/guides/set-goals-with-okrs) (consultado em 2026-12-14)
- [GOV.UK Service Manual: Measuring and reporting progress](https://www.gov.uk/service-manual/agile-delivery/measuring-reporting-progress)
- [Atlassian Team Playbook: Plays](https://www.atlassian.com/team-playbook/plays)
- Origem: conteúdo original EloNext, MIT.
