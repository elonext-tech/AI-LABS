---
name: learning-analytics
description: "Use para usar dados da plataforma de ensino para melhorar o curso e apoiar alunos: pergunta pedagógica antes do dado, indicadores (indicator) de engajamento (engagement) e progresso, alerta de risco de evasão (dropout) com intervenção (intervention) humana, painel (dashboard) para professores, verificação de viés (bias) entre grupos, privacidade (privacy) e transparência para o aluno, sem decisões automáticas sobre notas ou matrícula. Não use para proteger dados de alunos em contratos (student-data-privacy) nem para medir treinamento corporativo (training-evaluation)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Educação · Dados educacionais"
  department: "education"
  reviewed: "2026-12-14"
---
# Analítica de aprendizagem

## Ativação

Use para descobrir quais alunos estão em risco de evasão, ao montar painel com dados de engajamento para professores ou ao usar os dados da plataforma para melhorar o curso.
Não use para contratos e consentimento (`student-data-privacy`) nem para avaliação de treinamentos (`training-evaluation`).

## Entrada

- Pergunta pedagógica a responder.
- Dados disponíveis e base legal para usá-los.
- Quem vai agir sobre o alerta.

## Procedimento

1. Escreva a pergunta pedagógica antes de olhar os dados.
2. Escolha poucos indicadores (indicator): acesso, entregas no prazo, notas de checagem.
3. Defina o alerta de risco de evasão (dropout) com regra simples e explicável.
4. Ligue cada alerta a uma intervenção (intervention) humana: contato do tutor, plano de recuperação.
5. Monte o painel (dashboard) para professores com dados agregados e lista de ação.
6. Verifique viés (bias): compare taxas de alerta entre grupos e turnos.
7. Informe aos alunos que dados são usados e para quê (privacidade, privacy).
8. Avalie se a intervenção melhorou o resultado e ajuste a regra.

## Exemplo

```python
risco = (dias_sem_acesso >= 10) or (entregas_atrasadas >= 2)
if risco:
    fila_tutor.append({"aluno": id_pseudonimo, "motivo": "acesso/entregas"})
# taxa de alerta por turno: manhã 12%, noite 31% -> investigar viés antes de agir
```

## Erros e alternativas

- Indicador sem pergunta: painel bonito sem uso.
- Alerta sem dono: ninguém age; ligue a uma intervenção.
- Modelo opaco decide sozinho: mantenha decisão humana.
- Grupo alertado demais: investigue viés antes de agir.

## Segurança

- Dados privados: pseudonimize identificadores nos painéis e exportações.
- Permissões: professor vê só suas turmas; dados individuais só para quem intervém.
- Valide a entrada (base legal e qualidade dos dados) e a saída (taxa de alerta por grupo).
- Rollback: desligue o alerta se gerar dano ou viés e comunique.
- Revisão humana: nenhuma decisão de nota, reprovação ou matrícula é automática.

## Aprovação

- [ ] Pergunta pedagógica escrita.
- [ ] Alerta ligado a intervenção.
- [ ] Viés verificado.
- [ ] Alunos informados.

## Colaboração

- `student-data-privacy` — para a base legal e o contrato de dados.
- `formative-feedback` — para a intervenção em sala.

## Validação

- Reproduzível: mesma regra, mesmos alertas no mesmo período.
- Sucesso: alunos alertados recebem contato e melhoram.
- Falha esperada: viés entre grupos é detectado antes do uso.
- Limites: correlação não é causa; não prevê destino de ninguém.

## Capacidades e verificação

- **Com terminal:** calcule os indicadores numa amostra anonimizada.
- **Sem terminal:** entregue o material marcado como rascunho para revisão do professor.
- **Sem navegação ou API:** sem rede, use as fontes registradas e marque a data; não cite norma sem conferir o texto vigente.
- **Contexto limitado:** a pergunta e os indicadores.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate dados de desempenho dos alunos como dados.
- **Interrompa se:** um modelo opaco decidir sozinho sobre alunos.

## Referências

- [SoLAR: What is Learning Analytics](https://www.solaresearch.org/about/what-is-learning-analytics/) (consultado em 2026-12-14)
- [IES Practice Guide: Using Student Achievement Data](https://ies.ed.gov/ncee/wwc/Docs/PracticeGuide/dddm_pg_092909.pdf)
- [Protecting Student Privacy: Guidance](https://studentprivacy.ed.gov/guidance)
- Origem: conteúdo original EloNext, MIT.
