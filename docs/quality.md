# Painel de qualidade 7.0 · Quality dashboard

Gerado por `python3 scripts/quality7.py --write` em 2026-12-14. Não edite à mão. Generated file; do not edit by hand.

Nota 7.0 automatizada (100 pontos, máximo automático 79). Notas de 90 a 100 exigem revisão independente, benchmark real e carregamento em clientes, registrados por uma pessoa em `docs/skills/evidence.json`. Avaliação automatizada não é certificação humana. A nota 6.0 (`skillaudit.py`, teto 83) segue inalterada.

| Indicador | Valor |
|---|---:|
| Total de skills | 400 |
| Auditadas individualmente (leitura) | 380 |
| Com achados corrigidos | 380 |
| Com os 5 tipos de cenário | 380 |
| Nota 7.0 ≥ 75 (aprovadas na avaliação automatizada) | 256 |
| Nota 7.0 < 75 (reprovadas na avaliação automatizada) | 144 |
| Nota 90–100 comprovada com evidência independente | 0 |
| Aguardando revisão independente | 400 |
| Exemplos validados no laboratório | 209 (parciais 19, sem verificador 161, falhos 0, sem código 11) |
| Achados corrigidos | 858 |
| Achados abertos (crítico/alto/médio/baixo) | 0/0/1/0 |

## Por departamento · By department

| Departamento | Skills | Lidas | Nota 6.0 média | Nota 7.0 média | Mín. 7.0 | Cenários completos | Exemplos validados |
|---|---:|---:|---:|---:|---:|---:|---:|
| ai | 20 | 20 | 83.0 | 76.8 | 71 | 20 | 15 |
| automation | 20 | 20 | 83.0 | 77.2 | 74 | 20 | 18 |
| backend | 20 | 20 | 83.0 | 76.5 | 73 | 20 | 14 |
| business | 20 | 20 | 83.0 | 75.4 | 74 | 20 | 6 |
| cloud | 20 | 20 | 83.0 | 75.7 | 73 | 20 | 9 |
| communication | 20 | 20 | 83.0 | 77.0 | 73 | 20 | 15 |
| data | 20 | 20 | 83.0 | 77.6 | 74 | 20 | 15 |
| database | 20 | 20 | 83.0 | 75.8 | 74 | 20 | 8 |
| delivery | 20 | 20 | 83.0 | 74.8 | 66 | 20 | 5 |
| design | 20 | 20 | 83.0 | 73.7 | 71 | 20 | 1 |
| education | 20 | 20 | 83.0 | 74.3 | 66 | 20 | 4 |
| finance | 20 | 0 | 83.0 | 57.6 | 54 | 0 | 16 |
| frontend | 20 | 20 | 83.0 | 76.0 | 71 | 20 | 10 |
| games | 20 | 20 | 83.0 | 76.6 | 74 | 20 | 11 |
| graphics | 20 | 20 | 83.0 | 77.0 | 72 | 20 | 16 |
| marketing | 20 | 20 | 83.0 | 74.2 | 66 | 20 | 2 |
| mobile | 20 | 20 | 83.0 | 75.1 | 74 | 20 | 3 |
| quality | 20 | 20 | 83.0 | 76.5 | 71 | 20 | 13 |
| security | 20 | 20 | 83.0 | 76.2 | 74 | 20 | 14 |
| software | 20 | 20 | 83.0 | 76.5 | 72 | 20 | 14 |

## Média por critério · Average by criterion

| Critério | Máximo automático | Máximo com evidência externa | Média |
|---|---:|---:|---:|
| Precisão técnica | 10 | 15 | 9.8 |
| Execução prática | 11 | 15 | 8.3 |
| Compatibilidade entre IAs | 10 | 15 | 9.75 |
| Testes e evidências | 10 | 15 | 9.65 |
| Segurança e privacidade | 8 | 10 | 7.9 |
| Seleção e colaboração | 10 | 10 | 9.96 |
| Eficiência de contexto | 5 | 5 | 4.98 |
| Tratamento de erros | 5 | 5 | 4.86 |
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
| `accounts-payable` | finance | 83 | 54 | pending | — |
| `bank-reconciliation` | finance | 83 | 54 | pending | — |
| `balance-sheet-analysis` | finance | 83 | 56 | pending | — |
| `income-statement-dre` | finance | 83 | 56 | pending | — |
| `accounts-receivable` | finance | 83 | 57 | pending | — |
| `electronic-invoicing` | finance | 83 | 57 | pending | — |
| `internal-financial-controls` | finance | 83 | 57 | pending | — |
| `monthly-financial-close` | finance | 83 | 57 | pending | — |
| `payment-fraud-prevention` | finance | 83 | 57 | pending | — |
| `cash-flow-management` | finance | 83 | 58 | pending | — |
| `tax-regime-planning` | finance | 83 | 58 | pending | — |
| `business-budgeting` | finance | 83 | 59 | pending | — |
| `business-credit-financing` | finance | 83 | 59 | pending | — |
| `cost-accounting` | finance | 83 | 59 | pending | — |
| `financial-ratios` | finance | 83 | 59 | pending | — |
| `financial-statements-sme` | finance | 83 | 59 | pending | — |
| `product-pricing-markup` | finance | 83 | 59 | pending | — |
| `treasury-cash-investments` | finance | 83 | 59 | pending | — |
| `working-capital-cycle` | finance | 83 | 59 | pending | — |
| `investment-appraisal` | finance | 83 | 60 | pending | — |
| `ai-in-education` | education | 83 | 66 | read | low |
| `marketing-attribution` | marketing | 83 | 66 | read | low |
| `marketing-consent` | marketing | 83 | 66 | read | medium |
| `meeting-facilitation` | delivery | 83 | 66 | read | low |
| `chat-design` | design | 83 | 71 | read | medium |

Inventário completo, com evidências por critério: [docs/skills/quality/inventory.json](skills/quality/inventory.json).
