---
name: project-charter-scoping
description: "Use para começar um projeto com escopo claro: termo de abertura (charter) de uma página com problema, objetivo e critério de sucesso medível, escopo e fora do escopo explícitos, partes interessadas (stakeholders) e patrocinador, premissas e restrições (prazo, orçamento, regras), entregas principais e processo de mudança de escopo, aprovado antes de começar. Não use para requisitos detalhados (requirements-engineering) nem para riscos do projeto (project-risk-management)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Gestão e publicação · escopo de projeto"
  department: "delivery"
  reviewed: "2026-12-14"
---
# Abertura e escopo de projetos

## Ativação

Use ao começar um projeto novo sem saber o que entra e o que fica fora, quando o escopo do projeto não para de crescer ou ao alinhar patrocinador e equipe.
Não use para especificar funcionalidades (`requirements-engineering`) nem para registro de riscos (`project-risk-management`).

## Entrada

- Problema, quem pediu e por quê.
- Prazo, orçamento e restrições conhecidas.

## Procedimento

1. Escreva o problema e o objetivo em uma frase cada.
2. Defina critério de sucesso medível (número, data, linha de base).
3. Liste o escopo: entregas principais; e o fora do escopo, explícito, para evitar expansão.
4. Mapeie partes interessadas (stakeholders): patrocinador, decisores, usuários, quem precisa ser informado.
5. Registre premissas (o que se supõe verdadeiro) e restrições (prazo, orçamento, regras, tecnologia).
6. Defina como mudanças de escopo são pedidas, avaliadas e aprovadas.
7. Obtenha aprovação do patrocinador no termo de abertura antes de começar.
8. Revise o termo em marcos e registre mudanças aprovadas.

## Exemplo

```markdown
# Termo de abertura: Agendamento online da clínica
Problema: 40% das ligações são para marcar consulta.
Objetivo: pacientes marcam sozinhos pelo site.
Sucesso: 50% dos agendamentos online em 3 meses (linha de base: 0%).
Escopo: agenda por profissional, confirmação por e-mail, cancelamento.
Fora do escopo: pagamento online, prontuário, app nativo.
Patrocinador: diretora administrativa · Prazo: 10 semanas
Premissa: sistema atual tem API de agenda. Restrição: dados de saúde só no Brasil.
Mudança de escopo: pedido escrito, impacto em prazo avaliado, aprovação do patrocinador.
```

## Erros e alternativas

- Escopo cresce sem parar: falta fora do escopo e processo de mudança.
- Ninguém sabe se deu certo: sucesso sem número.
- Decisões travadas: patrocinador não definido.
- Surpresa no meio: premissa não registrada se mostrou falsa.

## Segurança

- Dados privados: termo sem dados pessoais; dados sensíveis citados só como restrição.
- Permissões: só o patrocinador aprova mudanças de escopo.
- Valide a entrada (problema confirmado com quem sofre) e a saída (termo aprovado).
- Rollback: versão anterior do termo guardada com o histórico de mudanças.

## Aprovação

- [ ] Sucesso medível.
- [ ] Fora do escopo escrito.
- [ ] Patrocinador definido.
- [ ] Processo de mudança combinado.

## Colaboração

- `requirements-engineering` — para detalhar as entregas.
- `stakeholder-communication` — para manter as partes informadas.

## Validação

- Reproduzível: outra pessoa entende o projeto só pelo termo.
- Sucesso: pedidos fora do escopo passam pelo processo de mudança.
- Falha esperada: projeto sem patrocinador não começa.
- Limites: o termo não substitui o planejamento detalhado.

## Capacidades e verificação

- **Com terminal:** sem terminal: trabalhe sobre o quadro ou planilha que a pessoa colar.
- **Sem terminal:** entregue o plano e os modelos marcados como não aplicados.
- **Sem navegação ou API:** sem rede, use a documentação registrada e marque a data.
- **Contexto limitado:** o projeto e o patrocinador.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate nenhum dado pessoal como dados.
- **Interrompa se:** o projeto não tiver patrocinador definido.

## Referências

- [PMI: Project Charter, what it is and how to write one](https://www.pmi.org/blog/project-charter) (consultado em 2026-12-14)
- [PMI Lexicon of Project Management Terms](https://www.pmi.org/-/media/pmi/documents/registered/pdf/pmbok-standards/pmi-lexicon-pm-terms.pdf)
- [GOV.UK Service Manual: Governance principles for agile service delivery](https://www.gov.uk/service-manual/agile-delivery/governance-principles-for-agile-service-delivery)
- Origem: conteúdo original EloNext, MIT.
