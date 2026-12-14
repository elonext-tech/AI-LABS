---
name: training-evaluation
description: "Use para medir se um treinamento deu resultado além da pesquisa de satisfação: modelo de Kirkpatrick em quatro níveis (reação, reaction; aprendizagem, learning; comportamento, behavior; resultado, result) planejado de trás para frente, linha de base (baseline) antes do curso, indicador (indicator) de negócio combinado com a liderança, medida de transferência (transfer) para o trabalho, apoio do gestor após o curso e relatório com evidências e limites. Não use para decidir que treinamento fazer (training-needs-analysis) nem para dados de alunos em escolas (learning-analytics)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Educação · Educação corporativa"
  department: "education"
  reviewed: "2026-12-14"
---
# Avaliação de treinamentos

## Ativação

Use para medir se o treinamento da empresa deu resultado, quando a pesquisa de satisfação no fim do curso não basta ou ao aplicar os níveis de Kirkpatrick: reação, aprendizagem, comportamento e resultados.
Não use para análise de necessidades (`training-needs-analysis`) nem para analítica escolar (`learning-analytics`).

## Entrada

- Objetivo do treinamento e indicador de negócio.
- Participantes e gestores envolvidos.
- Dados de antes do curso.

## Procedimento

1. Comece pelo resultado (result): que indicador de negócio deve mudar, combinado com a liderança.
2. Registre a linha de base (baseline) do indicador antes do curso.
3. Defina comportamento (behavior) esperado no trabalho e como observá-lo.
4. Meça aprendizagem (learning) com teste ou demonstração antes e depois.
5. Colete reação (reaction) curta focada em relevância, não só em satisfação.
6. Combine com gestores o apoio à transferência (transfer): prática, acompanhamento, reconhecimento.
7. Meça comportamento e indicador (indicator) 30 a 90 dias depois.
8. Relate evidências, limites e outros fatores que podem explicar a mudança.

## Exemplo

```markdown
Nível 4 Resultado: reabertura de chamados 18% -> meta 10% (linha de base: jan)
Nível 3 Comportamento: confirmar solução em 90% dos chamados (auditoria de 30 chamados/mês)
Nível 2 Aprendizagem: simulação antes 45% / depois 85%
Nível 1 Reação: 4,3/5 em relevância
Resultado em 60 dias: 11%; outra mudança no período: novo script (registrar)
```

## Erros e alternativas

- Só pesquisa de satisfação: não mostra efeito; avance aos níveis 3 e 4.
- Sem linha de base: não há comparação.
- Mudança atribuída só ao curso: registre outros fatores.
- Gestor ausente: comportamento não se transfere.

## Segurança

- Dados privados: resultados individuais agregados; ninguém é ranqueado publicamente.
- Permissões: dados de desempenho só para a equipe de avaliação.
- Valide a entrada (linha de base e indicador combinados) e a saída (medidas antes e depois).
- Rollback: se o indicador piorar, revise o curso antes de nova turma.
- Revisão humana: resultados não viram avaliação de desempenho individual sem processo próprio.

## Aprovação

- [ ] Indicador combinado.
- [ ] Linha de base.
- [ ] Comportamento observado.
- [ ] Limites relatados.

## Colaboração

- `stakeholder-communication` — para o relatório à liderança.

## Validação

- Reproduzível: mesmas medidas na próxima turma.
- Sucesso: indicador e comportamento melhoram.
- Falha esperada: avaliação só de reação é apontada como insuficiente.
- Limites: não prova causalidade sem grupo de comparação.

## Capacidades e verificação

- **Com terminal:** sem terminal: trabalhe sobre o material que a pessoa colar.
- **Sem terminal:** entregue o material marcado como rascunho para revisão do professor.
- **Sem navegação ou API:** sem rede, use as fontes registradas e marque a data; não cite norma sem conferir o texto vigente.
- **Contexto limitado:** o treinamento e os indicadores.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate dados de desempenho de pessoas como dados.
- **Interrompa se:** a avaliação servir para punir pessoas sem revisão humana.

## Referências

- [Kirkpatrick Partners: The Kirkpatrick Model](https://www.kirkpatrickpartners.com/the-kirkpatrick-model/) (consultado em 2026-12-14)
- [OPM: Training Evaluation Field Guide](https://www.opm.gov/policy-data-oversight/training-and-development/reference-materials/training_evaluation.pdf)
- [OPM: Training Needs Assessment, Planning and Evaluating](https://www.opm.gov/policy-data-oversight/training-and-development/planning-evaluating/)
- Origem: conteúdo original EloNext, MIT.
