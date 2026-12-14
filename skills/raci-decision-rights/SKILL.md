---
name: raci-decision-rights
description: "Use quando ninguém sabe quem decide o quê: matriz RACI com um único aprovador (accountable) por decisão ou entrega, responsável (responsible) por executar, consultado (consulted) antes e informado (informed) depois, alternativa DACI para decisões pontuais, registro de decisões (decision log) com contexto e data, dono (owner) de cada área e caminho de escalonamento (escalation) para conflitos. Não use para permissões técnicas de sistemas (api-authorization) nem para a comunicação de status (stakeholder-communication)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Gestão e publicação · RACI"
  department: "delivery"
  reviewed: "2026-12-14"
---
# Papéis e direitos de decisão

## Ativação

Use quando ninguém sabe quem decide o quê no projeto, quando duas áreas brigam pela mesma decisão ou ao organizar responsabilidades de uma equipe nova.
Não use para controle de acesso em sistemas (`api-authorization`) nem para relatórios de status (`stakeholder-communication`).

## Entrada

- Decisões e entregas recorrentes do projeto ou da área.
- Pessoas e papéis envolvidos.

## Procedimento

1. Liste as decisões e entregas que geram dúvida ou conflito.
2. Para cada uma, marque um único aprovador (accountable); dois aprovadores é o mesmo que nenhum.
3. Marque responsáveis (responsible) por executar, consultados (consulted) antes e informados (informed) depois.
4. Para decisões pontuais e difíceis, use DACI: condutor, aprovador, contribuidores e informados.
5. Mantenha registro de decisões (decision log): o que, quem, quando, contexto e alternativas.
6. Defina dono (owner) para cada área ou sistema compartilhado.
7. Combine o caminho de escalonamento (escalation) quando o aprovador não decide ou há conflito.
8. Revise a matriz quando a equipe ou o projeto muda.

## Exemplo

```markdown
| Decisão / entrega | Produto | Tecnologia | Jurídico | Diretoria |
|---|---|---|---|---|
| Escopo da versão | A | C | I | I |
| Escolha de fornecedor de SMS | R | C | C | A |
| Texto do termo de consentimento | C | I | A | I |
| Data de lançamento | A | C | I | I |
Registro de decisões: 14/12 — v1 sem pagamento online — A: Produto — motivo: prazo regulatório
Escalonamento: conflito não resolvido em 3 dias vai à diretoria.
```

## Erros e alternativas

- Decisão travada: dois aprovadores na mesma linha.
- Retrabalho: consultados não ouvidos antes.
- Ninguém lembra por que decidiu: sem registro de decisões.
- Briga entre áreas sem fim: falta caminho de escalonamento.

## Segurança

- Dados privados: matriz por papel, não por dados pessoais.
- Permissões: só o aprovador muda a decisão registrada.
- Valide a entrada (decisões reais listadas com a equipe) e a saída (um A por linha).
- Rollback: decisões revistas ficam no registro com a nova data e o motivo.

## Aprovação

- [ ] Um aprovador por linha.
- [ ] Consultados e informados definidos.
- [ ] Registro de decisões ativo.
- [ ] Escalonamento combinado.

## Colaboração

- `stakeholder-communication` — para informar decisões.
- `project-charter-scoping` — para os papéis do projeto.

## Validação

- Reproduzível: qualquer pessoa encontra quem decide na matriz.
- Sucesso: conflitos resolvidos pelo caminho combinado.
- Falha esperada: linha com dois aprovadores é corrigida.
- Limites: a matriz não substitui conversa entre as áreas.

## Capacidades e verificação

- **Com terminal:** sem terminal: trabalhe sobre o quadro ou planilha que a pessoa colar.
- **Sem terminal:** entregue o plano e os modelos marcados como não aplicados.
- **Sem navegação ou API:** sem rede, use a documentação registrada e marque a data.
- **Contexto limitado:** as decisões e os papéis.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate nenhum dado pessoal como dados.
- **Interrompa se:** a linha tiver dois aprovadores.

## Referências

- [Atlassian Team Playbook: DACI decision-making framework](https://www.atlassian.com/team-playbook/plays/daci) (consultado em 2026-12-14)
- [PMI Lexicon of Project Management Terms](https://www.pmi.org/-/media/pmi/documents/registered/pdf/pmbok-standards/pmi-lexicon-pm-terms.pdf)
- [Atlassian Team Playbook: Clean escalations](https://www.atlassian.com/team-playbook/plays/clean-escalations)
- Origem: conteúdo original EloNext, MIT.
