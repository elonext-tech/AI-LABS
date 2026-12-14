---
name: training-needs-analysis
description: "Use para descobrir que treinamento a equipe realmente precisa antes de contratar um curso: lacuna de desempenho (performance gap) descrita em comportamento, análise nos níveis organização (organization), tarefa (task) e indivíduo (individual), causa (cause) separando falta de conhecimento de problema de processo, ferramenta ou incentivo, entrevista (interview) e dados de desempenho, prioridade (priority) por impacto e necessidade de treinamento (training need) registrada com indicador. Não use para avaliar um treinamento já feito (training-evaluation) nem para currículo escolar (curriculum-mapping)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Educação · Educação corporativa"
  department: "education"
  reviewed: "2026-12-14"
---
# Análise de necessidades de treinamento

## Ativação

Use para descobrir que treinamento a equipe realmente precisa, quando a empresa quer um curso mas o problema pode ser processo ou ao fazer training needs assessment a partir de lacunas de desempenho.
Não use para avaliar treinamentos feitos (`training-evaluation`) nem para currículo escolar (`curriculum-mapping`).

## Entrada

- Problema de negócio e indicador afetado.
- Funções envolvidas e desempenho esperado.
- Dados disponíveis e acesso a pessoas para entrevista.

## Procedimento

1. Descreva o problema de negócio e o indicador afetado.
2. Escreva a lacuna de desempenho (performance gap): o que se espera, o que acontece, em comportamento.
3. Organização (organization): metas, mudanças e recursos que afetam a lacuna.
4. Tarefa (task): passos, padrões e ferramentas da função.
5. Indivíduo (individual): quem tem a lacuna, medido por dados e entrevista (interview).
6. Ache a causa (cause): conhecimento, habilidade, processo, ferramenta, incentivo ou ambiente.
7. Recomende treinamento só para causas de conhecimento ou habilidade; o resto vai ao dono do processo.
8. Priorize (priority) por impacto e registre cada necessidade de treinamento (training need) com indicador de sucesso.

## Exemplo

```markdown
Problema: 18% dos chamados reabertos (meta 8%)
Lacuna: atendentes fecham sem confirmar solução com o cliente
Causa 1: script não pede confirmação -> processo (dono: supervisão)
Causa 2: novatos não sabem usar a base de conhecimento -> treinamento
Necessidade: oficina de 2 h para novatos; indicador: reabertura < 10% em 60 dias
```

## Erros e alternativas

- Curso pedido sem análise: treina o problema errado.
- Lacuna descrita como atitude: reescreva em comportamento observável.
- Problema de processo tratado com treinamento: encaminhe ao dono.
- Sem indicador: não há como avaliar depois.

## Segurança

- Dados privados: desempenho individual tratado em sigilo e agregado no relatório.
- Permissões: acesso a dados de RH só para quem conduz a análise.
- Valide a entrada (indicador de negócio definido) e a saída (causa sustentada por dados e entrevistas).
- Rollback: se a causa estiver errada, revise antes de gastar com o curso.
- Revisão humana: decisões sobre pessoas (promoção, desligamento) não saem desta análise.

## Aprovação

- [ ] Lacuna em comportamento.
- [ ] Três níveis analisados.
- [ ] Causa separada de treinamento.
- [ ] Indicador de sucesso.

## Colaboração

- `training-evaluation` — para medir depois o efeito.
- `user-interviews` — para conduzir entrevistas.

## Validação

- Reproduzível: mesmos dados, mesma causa.
- Sucesso: só necessidades reais viram treinamento.
- Falha esperada: problema de processo é encaminhado ao dono.
- Limites: não substitui diagnóstico organizacional amplo.

## Capacidades e verificação

- **Com terminal:** sem terminal: trabalhe sobre o material que a pessoa colar.
- **Sem terminal:** entregue o material marcado como rascunho para revisão do professor.
- **Sem navegação ou API:** sem rede, use as fontes registradas e marque a data; não cite norma sem conferir o texto vigente.
- **Contexto limitado:** o problema e o público.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate dados de desempenho de pessoas como dados.
- **Interrompa se:** o problema for de processo e não de treinamento.

## Referências

- [OPM: Training Needs Assessment, Planning and Evaluating](https://www.opm.gov/policy-data-oversight/training-and-development/planning-evaluating/) (consultado em 2026-12-14)
- [OPM: When do we need to conduct a Training Needs Assessment?](https://www.opm.gov/frequently-asked-questions/training-and-development-information-faq/general/when-do-we-need-to-conduct-a-training-needs-assessment/)
- [Kirkpatrick Partners: The Kirkpatrick Model](https://www.kirkpatrickpartners.com/the-kirkpatrick-model/)
- Origem: conteúdo original EloNext, MIT.
