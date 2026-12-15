# Painel de qualidade 7.0 · Quality dashboard

Gerado por `python3 scripts/quality7.py --write` em 2026-12-15. Não edite à mão. Generated file; do not edit by hand.

Nota 7.0 automatizada (100 pontos, máximo automático 79). Notas de 90 a 100 exigem revisão independente, benchmark real e carregamento em clientes, registrados por uma pessoa em `docs/skills/evidence.json`. Avaliação automatizada não é certificação humana. A nota 6.0 (`skillaudit.py`, teto 83) segue inalterada.

| Indicador | Valor |
|---|---:|
| Total de skills | 400 |
| Auditadas individualmente (leitura) | 400 |
| Com achados corrigidos | 400 |
| Com os 5 tipos de cenário | 400 |
| Nota 7.0 ≥ 75 (aprovadas na avaliação automatizada) | 274 |
| Nota 7.0 < 75 (reprovadas na avaliação automatizada) | 126 |
| Nota 90–100 comprovada com evidência independente | 0 |
| Aguardando revisão independente | 400 |
| Exemplos validados no laboratório | 209 (parciais 19, sem verificador 161, falhos 0, sem código 11) |
| Achados corrigidos | 898 |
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
| finance | 20 | 20 | 83.0 | 77.5 | 74 | 20 | 16 |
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
| Precisão técnica | 10 | 15 | 10.0 |
| Execução prática | 11 | 15 | 8.35 |
| Compatibilidade entre IAs | 10 | 15 | 10.0 |
| Testes e evidências | 10 | 15 | 10.0 |
| Segurança e privacidade | 8 | 10 | 7.99 |
| Seleção e colaboração | 10 | 10 | 9.96 |
| Eficiência de contexto | 5 | 5 | 4.98 |
| Tratamento de erros | 5 | 5 | 4.91 |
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
| `ai-in-education` | education | 83 | 66 | read | low |
| `marketing-attribution` | marketing | 83 | 66 | read | low |
| `marketing-consent` | marketing | 83 | 66 | read | medium |
| `meeting-facilitation` | delivery | 83 | 66 | read | low |
| `chat-design` | design | 83 | 71 | read | medium |
| `context-engineering` | ai | 83 | 71 | read | medium |
| `fullstack-development` | frontend | 83 | 71 | read | low |
| `image-brief` | design | 83 | 71 | read | medium |
| `liquid-glass-design` | design | 83 | 71 | read | low |
| `regression-tester` | quality | 83 | 71 | read | low |
| `ui-ux-designer` | design | 83 | 71 | read | medium |
| `visual-benchmarking` | design | 83 | 71 | read | high |
| `architecture-decision-records` | software | 83 | 72 | read | low |
| `blog-editor` | marketing | 83 | 72 | read | low |
| `cinematic-scroll` | graphics | 83 | 72 | read | low |
| `lesson-design` | education | 83 | 72 | read | medium |
| `requirements-engineering` | software | 83 | 72 | read | low |
| `agent-handoff` | ai | 83 | 73 | read | medium |
| `backend-engineering` | backend | 83 | 73 | read | medium |
| `backend-for-frontend` | backend | 83 | 73 | read | medium |
| `cloudflare-engineer` | cloud | 83 | 73 | read | low |
| `competitive-benchmarking` | communication | 83 | 73 | read | medium |
| `cost-optimization` | cloud | 83 | 73 | read | medium |
| `landing-page-builder` | frontend | 83 | 73 | read | medium |
| `online-reviews` | marketing | 83 | 73 | read | low |

Inventário completo, com evidências por critério: [docs/skills/quality/inventory.json](skills/quality/inventory.json).
