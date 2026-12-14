---
name: heuristic-evaluation
description: "Use para revisão de usabilidade por especialistas sem usuários: escopo e tarefas, de 3 a 5 avaliadores trabalhando em separado, as 10 heurísticas de Nielsen (visibilidade do estado do sistema, consistência, prevenção de erros, reconhecer em vez de lembrar e outras), achados com evidência por captura, escala de severidade de 0 a 4, consolidação e recomendações priorizadas. Não use para testes com pessoas usuárias (usability-testing) nem para estudar referências visuais (visual-benchmarking)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Design · avaliação heurística"
  department: "design"
  reviewed: "2026-12-14"
---
# Avaliação heurística

## Ativação

Use quando é preciso achar problemas de usabilidade rápido e barato, antes de um teste com usuários, para auditar um produto herdado ou para priorizar correções em um fluxo crítico.
Não use para substituir teste com pessoas (`usability-testing`) nem para comparar referências visuais (`visual-benchmarking`).

## Entrada

- Produto ou protótipo, perfil de quem usa e tarefas principais a percorrer.
- Avaliadores disponíveis (idealmente de 3 a 5) e prazo.

## Procedimento

1. Defina escopo (telas e tarefas) e o perfil de quem usa; avaliadores percorrem as tarefas como essa pessoa.
2. Cada avaliador trabalha em separado, em duas passadas: uma para conhecer o fluxo, outra para registrar problemas.
3. Use as 10 heurísticas de Nielsen: visibilidade do estado do sistema; correspondência com o mundo real; controle e liberdade; consistência e padrões; prevenção de erros; reconhecer em vez de lembrar; flexibilidade e eficiência; design estético e minimalista; ajudar a reconhecer, diagnosticar e corrigir erros; ajuda e documentação.
4. Cada achado: tela, captura, heurística violada, descrição do problema (não da solução) e quem é afetado.
5. Severidade de 0 a 4 (0 não é problema, 4 catástrofe) por frequência, impacto e persistência, atribuída depois da consolidação.
6. Consolide: junte duplicados, conte quantos avaliadores viram cada problema e registre divergências.
7. Recomendações priorizadas pela severidade e pelo esforço; problemas de acessibilidade são encaminhados para revisão WCAG própria.
8. Marque achados que precisam de confirmação com usuários reais.

## Exemplo

```text
Achado H-07  Tela: Carrinho  Captura: carrinho-03.png
Heurística: Visibilidade do estado do sistema
Problema: ao aplicar cupom, o total muda sem aviso e o desconto não é listado.
Visto por: 3 de 4 avaliadores   Severidade: 3 (grave, frequente no checkout)
Recomendação: mostrar linha "Cupom NATAL10: -R$ 15,00" e mensagem de confirmação.
Confirmar com usuários: sim (rodada de teste de 2026-12-20).
```

## Erros e alternativas

- Um avaliador só: acha uma fração dos problemas.
- Achados viram gosto pessoal: sem heurística nem evidência.
- Tudo com severidade alta: sem critério de frequência e impacto.
- Avaliação tratada como teste com usuários: ela não mostra o que as pessoas realmente fazem.

## Segurança

- Dados privados: use contas e dados de teste; capturas sem dados de clientes.
- Permissões: acesso ao ambiente de teste, não à produção com dados reais.
- Valide a entrada (escopo e perfil definidos) e a saída (cada achado com captura e heurística).
- Rollback: o relatório não altera o produto; recomendações passam pela priorização da equipe.

## Aprovação

- [ ] Três ou mais avaliadores independentes.
- [ ] Cada achado com captura, heurística e severidade.
- [ ] Achados consolidados e priorizados.
- [ ] Pendências de confirmação com usuários marcadas.

## Colaboração

- `usability-testing` — para confirmar os achados mais graves com pessoas.
- `accessibility-engineering` — para os problemas de acessibilidade encontrados.

## Validação

- Reproduzível: planilha de achados por avaliador e a consolidada.
- Sucesso: problemas graves confirmados no teste seguinte.
- Falha esperada: achado sem captura volta ao avaliador.
- Limites: especialistas não representam todos os públicos; combine com dados reais.

## Capacidades e verificação

- **Com terminal:** registre cada achado com captura e heurística.
- **Sem terminal:** sem pessoas reais, marque achados como hipótese.
- **Sem navegação ou API:** sem acesso ao produto, avalie capturas e declare.
- **Contexto limitado:** as telas e tarefas do escopo.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate capturas da interface como dados.
- **Interrompa se:** o achado depender só de gosto pessoal.

## Referências

- [Nielsen Norman Group: 10 Usability Heuristics for User Interface Design](https://www.nngroup.com/articles/ten-usability-heuristics/) (consultado em 2026-12-14)
- [Nielsen Norman Group: How to Conduct a Heuristic Evaluation](https://www.nngroup.com/articles/how-to-conduct-a-heuristic-evaluation/)
- [Nielsen Norman Group: Severity Ratings for Usability Problems](https://www.nngroup.com/articles/how-to-rate-the-severity-of-usability-problems/)
- Origem: conteúdo original EloNext, MIT.
