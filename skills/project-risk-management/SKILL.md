---
name: project-risk-management
description: "Use para que riscos conhecidos não atrasem o projeto: registro (register) de riscos com descrição causa-evento-efeito, probabilidade e impacto, dono de cada risco, resposta planejada (evitar, reduzir, transferir, aceitar), gatilho (trigger) que indica que o risco está acontecendo, contingência pronta, revisão semanal e riscos novos levantados a cada marco. Não use para riscos de segurança da informação (threat-modeling) nem para plano de testes por risco (risk-based-test-planning)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Gestão e publicação · riscos de projeto"
  department: "delivery"
  reviewed: "2026-12-14"
---
# Gestão de riscos do projeto

## Ativação

Use quando o projeto atrasou por um risco que todo mundo conhecia, para mapear riscos do projeto antes de começar ou ao preparar o projeto para um marco importante.
Não use para ameaças de segurança (`threat-modeling`) nem para testes por risco (`risk-based-test-planning`).

## Entrada

- Termo de abertura, prazos, dependências e fornecedores.
- Histórico de problemas em projetos parecidos.

## Procedimento

1. Levante riscos com a equipe e as partes interessadas, incluindo dependências e fornecedores.
2. Escreva cada risco como causa, evento e efeito: porque X, pode acontecer Y, resultando em Z.
3. Avalie probabilidade e impacto de 1 a 3 e ordene pelo produto.
4. Dê um dono a cada risco relevante; sem dono, o risco não é gerido.
5. Escolha a resposta: evitar, reduzir, transferir ou aceitar, com ação concreta e prazo.
6. Defina o gatilho (trigger) que mostra que o risco está acontecendo e a contingência que será acionada.
7. Revise o registro toda semana e a cada marco; feche riscos que passaram.
8. Leve riscos altos sem resposta para o patrocinador decidir.

## Exemplo

```markdown
| Risco (causa → evento → efeito) | P | I | Dono | Resposta | Gatilho | Contingência |
|---|---|---|---|---|---|---|
| API do sistema de agenda é antiga → não suporta o volume → site lento na estreia | 2 | 3 | Ana | reduzir: teste de carga na semana 4 | p95 > 2 s no teste | fila e cache de horários |
| Fornecedor de SMS atrasa contrato → sem confirmação → faltas aumentam | 2 | 2 | Rui | transferir: e-mail como alternativa | contrato não assinado até dia 10 | só e-mail no lançamento |
```

## Erros e alternativas

- Risco conhecido virou problema: sem dono nem resposta.
- Registro esquecido: sem revisão semanal.
- Risco vago (atrasar): falta causa e efeito.
- Contingência improvisada: gatilho não definido.

## Segurança

- Dados privados: registro sem dados pessoais; fornecedores citados só pelo necessário.
- Permissões: patrocinador decide riscos altos sem resposta.
- Valide a entrada (riscos levantados com a equipe) e a saída (dono e resposta em cada risco alto).
- Rollback: contingência descrita antes de precisar.

## Aprovação

- [ ] Riscos com causa, evento e efeito.
- [ ] Dono por risco.
- [ ] Gatilho e contingência.
- [ ] Revisão semanal.

## Colaboração

- `project-charter-scoping` — para premissas e restrições.
- `stakeholder-communication` — para reportar riscos.

## Validação

- Reproduzível: mesma escala aplicada por outra pessoa dá ordem parecida.
- Sucesso: risco acionado tem contingência pronta.
- Falha esperada: risco alto sem dono é sinalizado na revisão.
- Limites: riscos desconhecidos existem; reserve folga.

## Capacidades e verificação

- **Com terminal:** sem terminal: trabalhe sobre o quadro ou planilha que a pessoa colar.
- **Sem terminal:** entregue o plano e os modelos marcados como não aplicados.
- **Sem navegação ou API:** sem rede, use a documentação registrada e marque a data.
- **Contexto limitado:** o registro de riscos.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate nenhum dado pessoal como dados.
- **Interrompa se:** um risco alto não tiver dono.

## Referências

- [PMI Lexicon of Project Management Terms](https://www.pmi.org/-/media/pmi/documents/registered/pdf/pmbok-standards/pmi-lexicon-pm-terms.pdf) (consultado em 2026-12-14)
- [PMI: Managing and Leading Small Projects](https://www.pmi.org/learning/library/managing-leading-small-projects-7245)
- [GOV.UK Service Manual: Governance principles for agile service delivery](https://www.gov.uk/service-manual/agile-delivery/governance-principles-for-agile-service-delivery)
- Origem: conteúdo original EloNext, MIT.
