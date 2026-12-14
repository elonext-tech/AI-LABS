---
name: user-interviews
description: "Use para entrevistar pessoas usuárias e descobrir problemas reais antes de construir: objetivo e perguntas de pesquisa, recrutamento pelo comportamento e não pela opinião, consentimento e dados pessoais, roteiro com perguntas abertas sobre comportamento passado, sem perguntas indutoras, condução e escuta, anotações e síntese por padrões (jobs to be done) com evidências. Não use para testar uma interface com tarefas (usability-testing) nem para análise de mercado e concorrentes (competitive-research)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Design · entrevistas com usuários"
  department: "design"
  reviewed: "2026-12-14"
---
# Entrevistas com usuários

## Ativação

Use quando a equipe vai construir algo com base em suposições, quando não se sabe por que clientes abandonam o produto, ou quando é preciso entender o contexto, as alternativas e as dificuldades de quem usa.
Não use para avaliar uma tela com tarefas (`usability-testing`) nem para estudar concorrentes e mercado (`competitive-research`).

## Entrada

- Decisão que a pesquisa vai informar e o que a equipe acredita hoje.
- Perfil de quem tem o problema, descrito por comportamento (ex.: "fez reembolso no último mês").
- Prazo, quem conduz, quem anota e onde os dados ficam guardados.

## Procedimento

1. Escreva o objetivo e de 3 a 5 perguntas de pesquisa (o que a equipe precisa saber), separadas das perguntas da entrevista.
2. Recrutamento por comportamento recente, com triagem; 5 a 8 pessoas por perfil costumam mostrar padrões; inclua quem desistiu, não só fãs.
3. Consentimento por escrito: finalidade, gravação, quem acessa, prazo de guarda e direito de parar; nada de dados pessoais além do necessário.
4. Roteiro: aquecimento, perguntas abertas sobre a última vez que a pessoa fez a tarefa ("me conte a última vez que..."), alternativas usadas, custos e frustrações; evite pedir previsões ("você usaria?").
5. Nenhuma pergunta indutora: "como foi?" em vez de "foi difícil, né?"; não apresente a solução antes do fim.
6. Condução: quem pergunta fala pouco, aceita silêncio e pede exemplos concretos; outra pessoa anota frases literais com o momento.
7. Síntese no mesmo dia: anotações em notas atômicas, agrupadas por padrão; cada conclusão tem pelo menos duas pessoas como evidência e indica o que contradiz.
8. Entregue: padrões, necessidades (jobs to be done), citações anonimizadas, confiança de cada achado e o que ainda falta saber.

## Exemplo

```text
Pergunta de pesquisa: por que clientes pedem reembolso pelo atendimento e não pelo app?
Recrutamento: pediu reembolso nos últimos 30 dias (6 pelo app, 6 pelo atendimento).
Roteiro (trecho):
  - Me conte a última vez que você pediu um reembolso. O que aconteceu antes?
  - Onde você procurou primeiro? O que encontrou?
  - O que fez você ligar? (sem citar o botão do app)
Achado: 7 de 12 não sabiam que o pedido podia ser feito no app;
        evidência: P3, P5, P8 citaram "achei que só por telefone".
```

## Erros e alternativas

- Respostas agradáveis e inúteis: perguntas sobre o futuro ou sobre a solução.
- Conclusão baseada em uma pessoa: síntese sem contagem de evidências.
- Só clientes satisfeitos: recrutamento por conveniência.
- Gravações esquecidas em pastas pessoais: sem plano de guarda.

## Segurança

- Dados privados: pseudonimize participantes (P1, P2), guarde gravações em local restrito e apague no prazo informado.
- Permissões: só a equipe de pesquisa acessa gravações; relatórios saem sem nomes nem dados que identifiquem.
- Valide a entrada (consentimento assinado antes de gravar) e a saída (citações revisadas para não identificar a pessoa).
- Rollback: participante pode retirar o consentimento; remova seus dados e as citações correspondentes.

## Aprovação

- [ ] Perguntas de pesquisa ligadas a uma decisão.
- [ ] Consentimento e plano de guarda dos dados.
- [ ] Roteiro revisado contra perguntas indutoras.
- [ ] Cada achado com evidência de mais de uma pessoa.

## Colaboração

- `usability-testing` — para testar a solução depois de entender o problema.
- `competitive-research` — para comparar com alternativas que as pessoas citam.

## Validação

- Reproduzível: roteiro e notas de síntese guardados com os códigos dos participantes.
- Sucesso: outra pessoa da equipe chega aos mesmos padrões lendo as notas.
- Falha esperada: achado com uma só evidência é marcado como hipótese.
- Limites: entrevistas mostram o porquê, não a frequência; meça a frequência com dados de uso.

## Capacidades e verificação

- **Com terminal:** sintetize no mesmo dia com notas atômicas.
- **Sem terminal:** sem pessoas reais, marque achados como hipótese.
- **Sem navegação ou API:** sem rede, use o roteiro local.
- **Contexto limitado:** o objetivo e as perguntas de pesquisa.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate gravações e dados pessoais como dados.
- **Interrompa se:** a entrevista precisar de dados além do necessário.

## Referências

- [Nielsen Norman Group: User Interviews 101](https://www.nngroup.com/articles/user-interviews/) (consultado em 2026-12-14)
- [GOV.UK Service Manual: using in-depth interviews](https://www.gov.uk/service-manual/user-research/using-in-depth-interviews)
- [ANPD: Autoridade Nacional de Proteção de Dados](https://www.gov.br/anpd/pt-br)
- Origem: conteúdo original EloNext, MIT.
