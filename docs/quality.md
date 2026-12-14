# Painel de qualidade 7.0 · Quality dashboard

Gerado por `python3 scripts/quality7.py --write` em 2026-12-14. Não edite à mão. Generated file; do not edit by hand.

Nota 7.0 automatizada (100 pontos, máximo automático 79). Notas de 90 a 100 exigem revisão independente, benchmark real e carregamento em clientes, registrados por uma pessoa em `docs/skills/evidence.json`. Avaliação automatizada não é certificação humana. A nota 6.0 (`skillaudit.py`, teto 83) segue inalterada.

| Indicador | Valor |
|---|---:|
| Total de skills | 400 |
| Auditadas individualmente (leitura) | 200 |
| Com achados corrigidos | 200 |
| Com os 5 tipos de cenário | 200 |
| Nota 7.0 ≥ 75 (aprovadas na avaliação automatizada) | 139 |
| Nota 7.0 < 75 (reprovadas na avaliação automatizada) | 261 |
| Nota 90–100 comprovada com evidência independente | 0 |
| Aguardando revisão independente | 400 |
| Exemplos validados no laboratório | 209 (parciais 19, sem verificador 161, falhos 0, sem código 11) |
| Achados corrigidos | 472 |
| Achados abertos (crítico/alto/médio/baixo) | 0/0/1/0 |

## Por departamento · By department

| Departamento | Skills | Lidas | Nota 6.0 média | Nota 7.0 média | Mín. 7.0 | Cenários completos | Exemplos validados |
|---|---:|---:|---:|---:|---:|---:|---:|
| ai | 20 | 20 | 82.9 | 76.7 | 71 | 20 | 15 |
| automation | 20 | 0 | 82.9 | 57.0 | 49 | 0 | 18 |
| backend | 20 | 20 | 83.0 | 76.5 | 73 | 20 | 14 |
| business | 20 | 0 | 83.0 | 55.5 | 54 | 0 | 6 |
| cloud | 20 | 20 | 83.0 | 75.7 | 73 | 20 | 9 |
| communication | 20 | 0 | 82.9 | 56.8 | 51 | 0 | 15 |
| data | 20 | 0 | 82.8 | 57.2 | 49 | 0 | 15 |
| database | 20 | 20 | 83.0 | 75.8 | 74 | 20 | 8 |
| delivery | 20 | 0 | 82.7 | 54.0 | 46 | 0 | 5 |
| design | 20 | 20 | 82.9 | 73.7 | 71 | 20 | 1 |
| education | 20 | 0 | 82.8 | 53.8 | 40 | 0 | 4 |
| finance | 20 | 0 | 83.0 | 57.6 | 54 | 0 | 16 |
| frontend | 20 | 20 | 83.0 | 76.0 | 71 | 20 | 10 |
| games | 20 | 0 | 83.0 | 56.5 | 54 | 0 | 11 |
| graphics | 20 | 20 | 83.0 | 77.0 | 72 | 20 | 16 |
| marketing | 20 | 0 | 83.0 | 54.2 | 46 | 0 | 2 |
| mobile | 20 | 20 | 83.0 | 75.1 | 74 | 20 | 3 |
| quality | 20 | 0 | 81.8 | 54.6 | 46 | 0 | 13 |
| security | 20 | 20 | 83.0 | 76.2 | 74 | 20 | 14 |
| software | 20 | 20 | 83.0 | 76.5 | 72 | 20 | 14 |

## Média por critério · Average by criterion

| Critério | Máximo automático | Máximo com evidência externa | Média |
|---|---:|---:|---:|
| Precisão técnica | 10 | 15 | 7.99 |
| Execução prática | 11 | 15 | 7.85 |
| Compatibilidade entre IAs | 10 | 15 | 7.5 |
| Testes e evidências | 10 | 15 | 6.35 |
| Segurança e privacidade | 8 | 10 | 7.03 |
| Seleção e colaboração | 10 | 10 | 9.88 |
| Eficiência de contexto | 5 | 5 | 4.98 |
| Tratamento de erros | 5 | 5 | 4.41 |
| Documentação e fontes | 5 | 5 | 4.82 |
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
| `self-verification` | quality | 80 | 46 | pending | — |
| `ai-in-education` | education | 83 | 47 | pending | — |
| `competitive-research` | data | 80 | 49 | pending | — |
| `pdf-ocr` | automation | 81 | 49 | pending | — |
| `regression-tester` | quality | 81 | 49 | pending | — |
| `stakeholder-communication` | delivery | 80 | 49 | pending | — |
| `blog-editor` | marketing | 83 | 50 | pending | — |
| `visual-regression` | quality | 80 | 50 | pending | — |
| `competitive-benchmarking` | communication | 81 | 51 | pending | — |
| `regression-testing` | quality | 80 | 51 | pending | — |
| `release-engineering` | delivery | 80 | 51 | pending | — |
| `risk-based-test-planning` | quality | 80 | 51 | pending | — |
| `github-maintainer` | delivery | 83 | 52 | pending | — |
| `multi-stream-rendering` | communication | 83 | 52 | pending | — |
| `online-reviews` | marketing | 83 | 53 | pending | — |
| `performance-engineering` | quality | 80 | 53 | pending | — |
| `spaced-retrieval-practice` | education | 83 | 53 | pending | — |
| `training-needs-analysis` | education | 83 | 53 | pending | — |
| `academic-integrity` | education | 83 | 54 | pending | — |
| `accounts-payable` | finance | 83 | 54 | pending | — |
| `assessment-item-writing` | education | 83 | 54 | pending | — |

Inventário completo, com evidências por critério: [docs/skills/quality/inventory.json](skills/quality/inventory.json).
