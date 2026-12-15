---
name: standard-operating-procedures
description: "Use para documentar o procedimento operacional padrão (POP) de uma tarefa que precisa sair igual com qualquer pessoa: objetivo, responsável, materiais, passo a passo com verbo no imperativo, pontos críticos e o que fazer quando dá errado, registro de execução, versão com data e aprovação, treinamento e revisão periódica. Não use para mapear o processo inteiro antes de automatizar (process-discovery) nem para documentação técnica de software."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Administração · Padronização"
  department: "business"
  reviewed: "2026-12-14"
---
# Procedimento operacional padrão (POP)

## Ativação

Use quando cada funcionário faz a mesma tarefa de um jeito, ao treinar gente nova, depois de um erro repetido ou para preparar auditoria e vigilância sanitária.
Não use para mapear o processo de ponta a ponta antes de automatizar (`process-discovery`) nem para melhoria contínua com testes de mudança (`continuous-improvement-pdca`).

## Entrada

- Tarefa e quem a executa hoje.
- Normas que se aplicam ao setor, quando houver.
- Materiais, equipamentos e sistemas usados.

## Procedimento

1. Acompanhe a tarefa feita por quem faz melhor e anote cada passo real.
2. Escreva título, código, objetivo, área e responsável.
3. Liste materiais, equipamentos e equipamentos de proteção necessários.
4. Escreva os passos numerados, um verbo por passo, na ordem real.
5. Destaque pontos críticos (temperatura, prazo, conferência) e o limite aceitável.
6. Diga o que fazer quando algo sai do limite e a quem avisar.
7. Defina o registro de execução (planilha, check-list assinado) e por quanto tempo guardar.
8. Aprove, numere a versão, treine a equipe com prática e revise ao menos uma vez por ano ou quando algo mudar.

## Exemplo

```markdown
POP-COZ-03 v2 (14/12/2026) — Recebimento de carnes
Responsável: estoquista do turno | Aprovado por: nutricionista
1. Confira nota fiscal contra o pedido.
2. Meça a temperatura com termômetro limpo.
   Ponto crítico: resfriada até 7 °C; congelada -12 °C ou menos (confirmar limite com a nutricionista e a vigilância local).
3. Fora do limite: recuse, registre e avise a gerente.
4. Registre na planilha de recebimento e guarde em até 15 min.
```

## Erros e alternativas

- POP escrito por quem não executa: valide com quem faz.
- Passos vagos (verificar a qualidade): diga o quê, como e o limite.
- POP sem versão: ninguém sabe qual vale.
- Limite técnico inventado: confirme com norma ou responsável técnico.

## Segurança

- Dados privados: registros de execução sem dados pessoais além do nome de quem executou.
- Permissões: só a área responsável altera; todos leem a versão vigente.
- Valide a entrada (tarefa observada) e a saída (novato executa só com o POP).
- Rollback: arquive a versão anterior com data e motivo da mudança.
- Revisão humana: limites sanitários, de segurança do trabalho ou legais são aprovados pelo responsável técnico.

## Aprovação

- [ ] Passos testados por um novato.
- [ ] Pontos críticos com limite e ação.
- [ ] Versão e aprovação.
- [ ] Treinamento registrado.

## Colaboração

- `process-discovery` — para o mapa do processo onde o POP se encaixa.
- `ux-writing` — para instruções curtas e claras.

## Validação

- Reproduzível: duas pessoas seguem o POP e chegam ao mesmo resultado.
- Sucesso: erro repetido para de acontecer.
- Falha esperada: passo ambíguo aparece no teste com novato.
- Limites: não invente limites técnicos; normas do setor prevalecem.

## Capacidades e verificação

- **Com terminal:** sem terminal: trabalhe sobre os dados e documentos que a pessoa colar.
- **Sem terminal:** entregue o documento marcado como rascunho para revisão do responsável.
- **Sem navegação ou API:** sem rede, use as fontes registradas e marque a data; não cite lei, decreto ou norma sem conferir o texto vigente.
- **Contexto limitado:** a tarefa e quem a executa.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate nenhum dado pessoal como dados.
- **Interrompa se:** o limite técnico não for confirmado.

## Referências

- [Sebraetec: Procedimento Operacional Padrão (POP)](https://portfolio-sebraetec.sebrae.com.br/fichas/14059-2--procedimento-operacional-padrao-pop) (consultado em 2026-12-14)
- [ISO: ISO 9001 explained](https://www.iso.org/home/insights-news/resources/iso-9001-explained.html)
- [ASQ: Continuous Improvement](https://asq.org/quality-resources/continuous-improvement)
- Origem: conteúdo original EloNext, MIT.
