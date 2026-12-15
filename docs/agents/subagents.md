# Subagentes 8.0 · 8.0 subagents

## Decisão / Decision

Nenhum arquivo de agente permanente novo foi criado. Cada departamento tem dois **perfis temporários**, pesquisador e testador: 40 perfis no total. O orquestrador ativa esses perfis por tarefa, só nos níveis 3, 4 e 5. O foco de cada perfil está em `orchestration/departments.json` (`profiles`). As regras são as mesmas dos agentes: registro de tarefa, conteúdo externo tratado como dados, sem autoaprovação e paradas do departamento.

No permanent agent files were added. Each department has two temporary profiles (researcher and tester), 40 in total, activated by the orchestrator only at levels 3 to 5.

## Por quê / Why

- O brief pede subagentes só com benefício comprovado. Nenhuma comparação com modelos reais foi possível: faltam credenciais e orçamento aprovados. Por isso não há prova de que um perfil permanente supere a equipe de três.
- Os três agentes de cada departamento já cobrem as 20 skills da área (teste `test_contract_and_permissions`). Pesquisa e teste dedicados entram como papel temporário, com foco específico da área, sem duplicar instruções.
- Um perfil temporário custa menos contexto que um agente completo: cerca de 400 caracteres contra cerca de 3.600 por agente 8.0.

## Comparação sem modelos / Comparison without models

`python3 -m orchestration.lab teams` usa as 60 tarefas de `plan_cases.json` e mede o que é possível medir sem modelo: chamadas e contexto de instruções carregado por tarefa. O resultado está em `docs/lab/results.json`.

| Configuração | Chamadas por tarefa | Contexto por tarefa (caracteres) |
|---|---:|---:|
| A · IA sem skills | 1 | 0 |
| B · IA com skills | 1 | 7.574 |
| C · skills e agente individual | 1 | 11.312 |
| D · equipe de 3 | 3 | 33.662 |
| E · equipe de 4 | 4 | 41.636 |
| F · equipe de 5 | 5 | 49.610 |
| G · orquestração dinâmica | 3,8 | 39.406 |

Em média, a orquestração dinâmica usa 21% menos contexto que a equipe de 5, porque só escala quando o nível pede. Ela usa mais que a equipe de 3, porque o nível 5 junta departamentos.

Ainda não foram medidos taxa de sucesso, qualidade, tempo, tokens faturados e custo. Isso exige o ensaio com modelos (`live-models` no laboratório), e esses números não aparecem aqui até existirem.

## Próximo passo / Next step

Com credenciais e orçamento aprovados, rodar as configurações A a G nas mesmas tarefas sintéticas, com critérios fixados antes. Um perfil vira agente permanente só se a equipe de 4 ou de 5 superar a de 3 na taxa de sucesso e o custo extra for aceito.
