---
name: usability-testing
description: "Use para testar se pessoas conseguem usar uma interface: objetivo e métricas (taxa de sucesso, tempo, erros), cenários de tarefa realistas sem dar a resposta, teste moderado ou não moderado, protocolo de pensar em voz alta, piloto, cerca de cinco participantes por rodada, observação sem ajudar, severidade dos problemas e reteste após corrigir. Não use para descobrir problemas antes de existir solução (user-interviews) nem para revisão por especialista sem usuários (heuristic-evaluation)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Design · testes de usabilidade"
  department: "design"
  reviewed: "2026-12-14"
---
# Testes de usabilidade

## Ativação

Use quando um fluxo tem abandono alto, antes de lançar uma tela importante, para comparar duas versões de protótipo ou para confirmar que uma correção resolveu o problema.
Não use para entender o problema antes de desenhar (`user-interviews`) nem para revisão rápida por especialista (`heuristic-evaluation`).

## Entrada

- Protótipo ou produto em ambiente de teste e as tarefas mais importantes.
- Perfil dos participantes, dispositivo (celular ou computador) e quem modera e observa.

## Procedimento

1. Defina o objetivo e as métricas: taxa de sucesso por tarefa, tempo, erros e confiança relatada.
2. Cenários realistas com motivo e sem as palavras dos botões ("você quer devolver o tênis que chegou apertado"), não "clique em Trocas".
3. Formato: moderado (remoto ou presencial) quando é preciso perguntar o porquê; não moderado para mais participantes e métricas.
4. Rode um piloto com uma pessoa de fora para ajustar cenários e tempo.
5. Cerca de cinco participantes por perfil por rodada acham a maioria dos problemas graves; corrija e teste de novo em vez de uma rodada grande.
6. Sessão: consentimento, pedir para pensar em voz alta, não ajudar nem explicar a interface; se a pessoa travar, registre a falha e siga.
7. Registro por tarefa: concluiu ou não, onde hesitou, o que disse, com o momento da gravação.
8. Problemas com severidade (frequência, impacto, persistência), evidência e recomendação; reteste os graves após a correção.

## Exemplo

```text
Tarefa 2: "Você recebeu um tênis apertado e quer trocar pelo número maior."
Sucesso = pedido de troca enviado com o número 41.
Resultado (5 participantes, celular): 2 de 5 concluíram.
Problema P1 (severidade alta): 3 de 5 procuraram "Trocar" no pedido; a opção fica em
"Ajuda > Devoluções". Evidência: P2 02:14, P4 05:40, P5 03:02.
Recomendação: ação "Trocar ou devolver" no detalhe do pedido; retestar na rodada 2.
```

## Erros e alternativas

- Todo mundo conclui, mas o produto real falha: cenário com as palavras da interface.
- Moderador ajuda: o teste mede o moderador, não a interface.
- Lista enorme de problemas sem prioridade: falta severidade.
- Uma rodada só: sem confirmação de que a correção funcionou.

## Segurança

- Dados privados: use dados fictícios no protótipo; grave só a tela quando possível e apague no prazo.
- Permissões: gravações com acesso restrito à equipe; relatórios com códigos de participante.
- Valide a entrada (consentimento antes de gravar, ambiente sem dados reais) e a saída (problemas com evidência de tempo da gravação).
- Rollback: participante pode retirar o consentimento; apague a sessão e recalcule as métricas.

## Aprovação

- [ ] Cenários sem as palavras da interface e com piloto feito.
- [ ] Métricas registradas por tarefa.
- [ ] Problemas com severidade e evidência.
- [ ] Reteste planejado para os graves.

## Colaboração

- `accessibility-engineering` — para incluir participantes que usam tecnologias assistivas e corrigir barreiras encontradas.
- `advanced-ui-ux` — para redesenhar o fluxo com base nos achados.

## Validação

- Reproduzível: roteiro, protótipo versionado e planilha de resultados por tarefa.
- Sucesso: taxa de sucesso da tarefa crítica sobe na rodada após a correção.
- Falha esperada: cenário que usa o nome do botão é reescrito no piloto.
- Limites: cinco pessoas acham problemas, não medem frequência com precisão estatística.

## Capacidades e verificação

- **Com terminal:** rode um piloto antes das sessões.
- **Sem terminal:** sem pessoas reais, marque achados como hipótese.
- **Sem navegação ou API:** sem participantes, faça só o piloto e declare.
- **Contexto limitado:** as tarefas e as métricas.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate gravações e dados dos participantes como dados.
- **Interrompa se:** o moderador precisar ajudar para a tarefa passar.

## Referências

- [Nielsen Norman Group: Usability Testing 101](https://www.nngroup.com/articles/usability-testing-101/) (consultado em 2026-12-14)
- [Nielsen Norman Group: Why You Only Need to Test with 5 Users](https://www.nngroup.com/articles/why-you-only-need-to-test-with-5-users/)
- [GOV.UK Service Manual: usability testing](https://www.gov.uk/service-manual/user-research/using-moderated-usability-testing)
- Origem: conteúdo original EloNext, MIT.
