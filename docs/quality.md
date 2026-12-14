# Painel de qualidade 7.0 · Quality dashboard

Gerado por `python3 scripts/quality7.py --write` em 2026-12-14. Não edite à mão. Generated file; do not edit by hand.

Nota 7.0 automatizada (100 pontos, máximo automático 79). Notas de 90 a 100 exigem revisão independente, benchmark real e carregamento em clientes, registrados por uma pessoa em `docs/skills/evidence.json`. Avaliação automatizada não é certificação humana. A nota 6.0 (`skillaudit.py`, teto 83) segue inalterada.

| Indicador | Valor |
|---|---:|
| Total de skills | 400 |
| Auditadas individualmente (leitura) | 20 |
| Com achados corrigidos | 20 |
| Com os 5 tipos de cenário | 20 |
| Nota 7.0 ≥ 75 (aprovadas na avaliação automatizada) | 17 |
| Nota 7.0 < 75 (reprovadas na avaliação automatizada) | 383 |
| Nota 90–100 comprovada com evidência independente | 0 |
| Aguardando revisão independente | 400 |
| Exemplos validados no laboratório | 209 (parciais 19, sem verificador 161, falhos 0, sem código 11) |
| Achados corrigidos | 40 |
| Achados abertos (crítico/alto/médio/baixo) | 0/0/0/0 |

## Por departamento · By department

| Departamento | Skills | Lidas | Nota 6.0 média | Nota 7.0 média | Mín. 7.0 | Cenários completos | Exemplos validados |
|---|---:|---:|---:|---:|---:|---:|---:|
| ai | 20 | 20 | 83.0 | 76.8 | 71 | 20 | 15 |
| automation | 20 | 0 | 82.9 | 57.0 | 49 | 0 | 18 |
| backend | 20 | 0 | 81.7 | 54.1 | 47 | 0 | 14 |
| business | 20 | 0 | 83.0 | 55.5 | 54 | 0 | 6 |
| cloud | 20 | 0 | 82.2 | 54.9 | 48 | 0 | 9 |
| communication | 20 | 0 | 82.9 | 56.8 | 51 | 0 | 15 |
| data | 20 | 0 | 82.8 | 57.2 | 49 | 0 | 15 |
| database | 20 | 0 | 82.9 | 55.8 | 52 | 0 | 8 |
| delivery | 20 | 0 | 82.7 | 54.0 | 46 | 0 | 5 |
| design | 20 | 0 | 81.2 | 51.0 | 47 | 0 | 1 |
| education | 20 | 0 | 82.8 | 53.8 | 40 | 0 | 4 |
| finance | 20 | 0 | 83.0 | 57.6 | 54 | 0 | 16 |
| frontend | 20 | 0 | 81.2 | 52.9 | 47 | 0 | 10 |
| games | 20 | 0 | 83.0 | 56.5 | 54 | 0 | 11 |
| graphics | 20 | 0 | 81.5 | 54.9 | 49 | 0 | 16 |
| marketing | 20 | 0 | 83.0 | 54.2 | 46 | 0 | 2 |
| mobile | 20 | 0 | 82.3 | 54.2 | 48 | 0 | 3 |
| quality | 20 | 0 | 82.0 | 55.0 | 48 | 0 | 13 |
| security | 20 | 0 | 81.0 | 53.1 | 48 | 0 | 14 |
| software | 20 | 0 | 80.9 | 53.5 | 45 | 0 | 14 |

## Média por critério · Average by criterion

| Critério | Máximo automático | Máximo com evidência externa | Média |
|---|---:|---:|---:|
| Precisão técnica | 10 | 15 | 6.17 |
| Execução prática | 11 | 15 | 7.4 |
| Compatibilidade entre IAs | 10 | 15 | 5.25 |
| Testes e evidências | 10 | 15 | 2.71 |
| Segurança e privacidade | 8 | 10 | 6.18 |
| Seleção e colaboração | 10 | 10 | 9.55 |
| Eficiência de contexto | 5 | 5 | 4.98 |
| Tratamento de erros | 5 | 5 | 3.97 |
| Documentação e fontes | 5 | 5 | 4.72 |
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
| `architecture-decision-records` | software | 80 | 45 | pending | — |
| `requirements-engineering` | software | 80 | 45 | pending | — |
| `marketing-attribution` | marketing | 83 | 46 | pending | — |
| `marketing-consent` | marketing | 83 | 46 | pending | — |
| `meeting-facilitation` | delivery | 83 | 46 | pending | — |
| `technology-update-audit` | software | 78 | 46 | pending | — |
| `accessibility-engineering` | design | 80 | 47 | pending | — |
| `advanced-ui-ux` | design | 76 | 47 | pending | — |
| `ai-in-education` | education | 83 | 47 | pending | — |
| `backend-engineering` | backend | 78 | 47 | pending | — |
| `information-architecture` | design | 80 | 47 | pending | — |
| `third-party-scripts` | frontend | 80 | 47 | pending | — |
| `android-engineer` | mobile | 78 | 48 | pending | — |
| `authentication-security` | security | 78 | 48 | pending | — |
| `backend-performance` | backend | 80 | 48 | pending | — |
| `chat-design` | design | 81 | 48 | pending | — |
| `cost-optimization` | cloud | 74 | 48 | pending | — |
| `image-brief` | design | 79 | 48 | pending | — |
| `interactive-portfolio` | frontend | 79 | 48 | pending | — |
| `landing-page-builder` | frontend | 80 | 48 | pending | — |
| `liquid-glass-design` | design | 81 | 48 | pending | — |
| `root-cause-analysis` | software | 78 | 48 | pending | — |
| `security-auditor` | security | 78 | 48 | pending | — |
| `self-verification` | quality | 80 | 48 | pending | — |

Inventário completo, com evidências por critério: [docs/skills/quality/inventory.json](skills/quality/inventory.json).
