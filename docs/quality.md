# Painel de qualidade 7.0 · Quality dashboard

Gerado por `python3 scripts/quality7.py --write` em 2026-12-14. Não edite à mão. Generated file; do not edit by hand.

Nota 7.0 automatizada (100 pontos, máximo automático 79). Notas de 90 a 100 exigem revisão independente, benchmark real e carregamento em clientes, registrados por uma pessoa em `docs/skills/evidence.json`. Avaliação automatizada não é certificação humana. A nota 6.0 (`skillaudit.py`, teto 83) segue inalterada.

| Indicador | Valor |
|---|---:|
| Total de skills | 400 |
| Auditadas individualmente (leitura) | 280 |
| Com achados corrigidos | 280 |
| Com os 5 tipos de cenário | 280 |
| Nota 7.0 ≥ 75 (aprovadas na avaliação automatizada) | 205 |
| Nota 7.0 < 75 (reprovadas na avaliação automatizada) | 195 |
| Nota 90–100 comprovada com evidência independente | 0 |
| Aguardando revisão independente | 400 |
| Exemplos validados no laboratório | 209 (parciais 19, sem verificador 161, falhos 0, sem código 11) |
| Achados corrigidos | 648 |
| Achados abertos (crítico/alto/médio/baixo) | 0/0/1/0 |

## Por departamento · By department

| Departamento | Skills | Lidas | Nota 6.0 média | Nota 7.0 média | Mín. 7.0 | Cenários completos | Exemplos validados |
|---|---:|---:|---:|---:|---:|---:|---:|
| ai | 20 | 20 | 83.0 | 76.8 | 71 | 20 | 15 |
| automation | 20 | 20 | 83.0 | 77.2 | 74 | 20 | 18 |
| backend | 20 | 20 | 83.0 | 76.5 | 73 | 20 | 14 |
| business | 20 | 0 | 83.0 | 55.5 | 54 | 0 | 6 |
| cloud | 20 | 20 | 83.0 | 75.7 | 73 | 20 | 9 |
| communication | 20 | 20 | 83.0 | 77.0 | 73 | 20 | 15 |
| data | 20 | 0 | 82.8 | 57.2 | 49 | 0 | 15 |
| database | 20 | 20 | 83.0 | 75.8 | 74 | 20 | 8 |
| delivery | 20 | 0 | 82.7 | 54.0 | 46 | 0 | 5 |
| design | 20 | 20 | 83.0 | 73.7 | 71 | 20 | 1 |
| education | 20 | 0 | 82.8 | 53.8 | 40 | 0 | 4 |
| finance | 20 | 0 | 83.0 | 57.6 | 54 | 0 | 16 |
| frontend | 20 | 20 | 83.0 | 76.0 | 71 | 20 | 10 |
| games | 20 | 20 | 83.0 | 76.6 | 74 | 20 | 11 |
| graphics | 20 | 20 | 83.0 | 77.0 | 72 | 20 | 16 |
| marketing | 20 | 0 | 83.0 | 54.2 | 46 | 0 | 2 |
| mobile | 20 | 20 | 83.0 | 75.1 | 74 | 20 | 3 |
| quality | 20 | 20 | 83.0 | 76.5 | 71 | 20 | 13 |
| security | 20 | 20 | 83.0 | 76.2 | 74 | 20 | 14 |
| software | 20 | 20 | 83.0 | 76.5 | 72 | 20 | 14 |

## Média por critério · Average by criterion

| Critério | Máximo automático | Máximo com evidência externa | Média |
|---|---:|---:|---:|
| Precisão técnica | 10 | 15 | 8.79 |
| Execução prática | 11 | 15 | 8.05 |
| Compatibilidade entre IAs | 10 | 15 | 8.5 |
| Testes e evidências | 10 | 15 | 7.84 |
| Segurança e privacidade | 8 | 10 | 7.42 |
| Seleção e colaboração | 10 | 10 | 9.92 |
| Eficiência de contexto | 5 | 5 | 4.98 |
| Tratamento de erros | 5 | 5 | 4.61 |
| Documentação e fontes | 5 | 5 | 4.83 |
| Manutenção | 5 | 5 | 5.0 |

## Compatibilidade por plataforma · Platform compatibility

Classificação: validada, simulada, parcialmente compatível, não testada ou incompatível. Nenhum cliente foi testado com modelo real nesta fase (exige credenciais e orçamento autorizados).

| Plataforma | Situação | Evidência |
|---|---|---|
| ChatGPT | não testada | instruções neutras e capacidades declaradas; sem execução registrada |
| Codex | parcialmente compatível | formato Agent Skills e empacotamento verificados por testes estruturais; carregamento real não testado |
| Claude | não testada | instruções neutras e capacidades declaradas; sem execução registrada |
| Claude Code | parcialmente compatível | formato Agent Skills e empacotamento verificados por testes estruturais; carregamento real não testado |
| Gemini | não testada | instruções neutras e capacidades declaradas; sem execução registrada |
| Gemini CLI | não testada | instruções neutras e capacidades declaradas; sem execução registrada |
| Copilot | não testada | instruções neutras e capacidades declaradas; sem execução registrada |
| Cursor | não testada | instruções neutras e capacidades declaradas; sem execução registrada |
| Windsurf | não testada | instruções neutras e capacidades declaradas; sem execução registrada |
| Cline | não testada | instruções neutras e capacidades declaradas; sem execução registrada |
| OpenCode | não testada | instruções neutras e capacidades declaradas; sem execução registrada |
| DeepSeek | não testada | instruções neutras e capacidades declaradas; sem execução registrada |
| Qwen | não testada | instruções neutras e capacidades declaradas; sem execução registrada |
| Llama | não testada | instruções neutras e capacidades declaradas; sem execução registrada |
| Mistral | não testada | instruções neutras e capacidades declaradas; sem execução registrada |

## Pior nota 7.0 · Lowest 7.0 scores

| Skill | Departamento | 6.0 | 7.0 | Leitura | Prioridade |
|---|---|---:|---:|---|---|
| `lesson-design` | education | 78 | 40 | pending | — |
| `marketing-attribution` | marketing | 83 | 46 | pending | — |
| `marketing-consent` | marketing | 83 | 46 | pending | — |
| `meeting-facilitation` | delivery | 83 | 46 | pending | — |
| `ai-in-education` | education | 83 | 47 | pending | — |
| `competitive-research` | data | 80 | 49 | pending | — |
| `stakeholder-communication` | delivery | 80 | 49 | pending | — |
| `blog-editor` | marketing | 83 | 50 | pending | — |
| `release-engineering` | delivery | 80 | 51 | pending | — |
| `github-maintainer` | delivery | 83 | 52 | pending | — |
| `online-reviews` | marketing | 83 | 53 | pending | — |
| `spaced-retrieval-practice` | education | 83 | 53 | pending | — |
| `training-needs-analysis` | education | 83 | 53 | pending | — |
| `academic-integrity` | education | 83 | 54 | pending | — |
| `accounts-payable` | finance | 83 | 54 | pending | — |
| `assessment-item-writing` | education | 83 | 54 | pending | — |
| `backlog-management` | delivery | 83 | 54 | pending | — |
| `bank-reconciliation` | finance | 83 | 54 | pending | — |
| `brand-voice` | marketing | 83 | 54 | pending | — |
| `business-model-canvas` | business | 83 | 54 | pending | — |
| `business-plan` | business | 83 | 54 | pending | — |
| `capacity-planning-teams` | delivery | 83 | 54 | pending | — |
| `compliance-program` | business | 83 | 54 | pending | — |
| `consumer-rights-cdc` | business | 83 | 54 | pending | — |
| `conversion-rate-optimization` | marketing | 83 | 54 | pending | — |

Inventário completo, com evidências por critério: [docs/skills/quality/inventory.json](skills/quality/inventory.json).
