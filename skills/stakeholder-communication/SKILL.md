---
name: stakeholder-communication
description: "Use para que diretores, clientes e equipes saibam como está o projeto sem reuniões demais: mapa de partes interessadas (stakeholders) por interesse e influência, relatório de status curto com situação, progresso contra o plano, riscos e decisões necessárias, frequência (cadence) combinada por público, más notícias (como comunicar atraso ao cliente) cedo com opções, linguagem sem jargão e registro das decisões tomadas. Não use para conduzir reuniões (meeting-facilitation) nem para o registro de riscos (project-risk-management)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Gestão e publicação · comunicação de projeto"
  department: "delivery"
  reviewed: "2026-12-14"
---
# Comunicação com partes interessadas

## Ativação

Use quando os diretores reclamam que nunca sabem como está o projeto, para escrever o relatório de status semanal ou ao comunicar atraso para o cliente.
Não use para pauta e ata (`meeting-facilitation`) nem para gerir riscos (`project-risk-management`).

## Entrada

- Partes interessadas, interesses e canais.
- Estado real do projeto e decisões pendentes.

## Procedimento

1. Mapeie partes interessadas (stakeholders) por interesse e influência e defina o que cada grupo precisa saber.
2. Combine a frequência (cadence) e o canal por público: semanal para o patrocinador, quinzenal para áreas, por marco para clientes.
3. Escreva o relatório de status em uma tela: situação (verde, amarelo, vermelho) com motivo, progresso contra o plano, riscos e decisões necessárias.
4. Dê más notícias cedo, com causa, impacto e opções, nunca só o problema.
5. Peça decisões explícitas com prazo; registre as tomadas.
6. Use linguagem do público, sem jargão técnico.
7. Comunique atraso ao cliente com nova previsão em faixa e o que muda para ele.
8. Pergunte periodicamente se a comunicação está servindo e ajuste.

## Exemplo

```markdown
Status semanal · Agendamento online · 14/12
Situação: AMARELO — integração com a agenda 1 semana atrasada.
Progresso: 6 de 9 entregas prontas; lançamento previsto 85% até 20/01.
Riscos: SMS sem contrato (contingência: só e-mail no lançamento).
Decisão necessária até 17/12: lançar sem SMS ou esperar o contrato?
Opções: (a) lançar dia 13/01 só com e-mail; (b) esperar e lançar 27/01.
```

## Erros e alternativas

- Diretoria surpreendida: más notícias escondidas até o fim.
- Relatório que ninguém lê: longo demais e sem decisão pedida.
- Status sempre verde: sem critério para as cores.
- Cliente irritado: atraso comunicado sem nova previsão nem opções.

## Segurança

- Dados privados: relatórios sem dados pessoais nem informação confidencial para públicos externos.
- Permissões: versões diferentes por público; contrato e valores só para quem pode ver.
- Valide a entrada (números do plano e do quadro) e a saída (decisões registradas).
- Rollback: correção publicada quando um status estava errado.

## Aprovação

- [ ] Mapa de partes interessadas.
- [ ] Frequência por público.
- [ ] Status com decisões pedidas.
- [ ] Decisões registradas.

## Colaboração

- `release-manager` — para notas de versão aos usuários.
- `incident-response` — para comunicação durante incidentes.

## Validação

- Reproduzível: mesmo critério de cores semana a semana.
- Sucesso: decisões tomadas no prazo pedido.
- Falha esperada: risco alto aparece no status antes de virar problema.
- Limites: comunicação não resolve falta de decisão.

## Capacidades e verificação

- **Com terminal:** sem terminal: trabalhe sobre o quadro ou planilha que a pessoa colar.
- **Sem terminal:** entregue o plano e os modelos marcados como não aplicados.
- **Sem navegação ou API:** sem rede, use a documentação registrada e marque a data.
- **Contexto limitado:** o projeto e os públicos.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate dados de clientes como dados.
- **Interrompa se:** a notícia ruim estiver sendo escondida.

## Referências

- [GOV.UK Service Manual: Measuring and reporting progress](https://www.gov.uk/service-manual/agile-delivery/measuring-reporting-progress) (consultado em 2026-12-14)
- [PMI: Managing and Leading Small Projects](https://www.pmi.org/learning/library/managing-leading-small-projects-7245)
- [Atlassian Team Playbook: Clean escalations](https://www.atlassian.com/team-playbook/plays/clean-escalations)
- Origem: conteúdo original EloNext, MIT.
