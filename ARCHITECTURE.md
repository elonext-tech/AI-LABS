# Arquitetura · Architecture

Visão geral dos componentes deste repositório e de como eles se ligam. Overview of the components in this repository and how they connect.

## Componentes / Components

| Pasta / Folder | Papel / Role |
|---|---|
| `skills/` | Procedimentos próprios em `SKILL.md` (Markdown com cabeçalho YAML). First-party procedures. |
| `agents/` | Perfis TOML de agentes especializados (ex.: revisão somente leitura). Specialist agent profiles. |
| `upstream/` | Material de terceiros incorporado com licença, versão e procedência por arquivo. Third-party material with per-file provenance. |
| `catalog.json` | Índice único com categoria, versão, licença, plataforma e `sha256` de cada recurso. Single index with integrity hashes. |
| `scripts/` | Ferramentas locais: `labs.py` (busca, composição, instalação), `guard.py` (vazamentos no índice e no histórico), `check.py` (catálogo e links), `trust.py` (triagem de instruções), `refresh.py` e `market.py` (hashes e página). |
| `orchestration/` | Controlador local de tarefas entre provedores de IA, com diário privado, painel, busca, MCP e validadores isolados. Local multi-provider task controller. |
| `discovery/` | Coleta diária de metadados públicos do GitHub para revisão humana. Metadata only, never executed. |
| `index.html`, `portal/` | Portal estático publicado no GitHub Pages, gerado de `scripts/market.html` por `scripts/market.py`. `app.js`: biblioteca e estúdio; `eco.js`: seções do ecossistema; `worker.js`: busca BM25 e o planejador do orquestrador (mesmo algoritmo, paridade testada); `ecosystem.json` e `bm25.json`: dados gerados. Static portal. |
| `tests/` | Testes `unittest` e a suíte Playwright do portal. |
| `.github/` | CI, CodeQL, descoberta diária, `verify.py` e Dependabot. |

## Fluxo de confiança / Trust flow

1. Todo recurso entra pelo `catalog.json` com `sha256`. `scripts/check.py` recusa hash divergente, skill não registrada e link local quebrado.
2. Antes de ser lida por uma ferramenta, cada skill passa por `scripts/trust.screen`: confere o hash, bloqueia dependências não revisadas, caracteres invisíveis e padrões de injeção de instruções.
3. `scripts/guard.py` examina o índice Git (e, com `--history`, todo o histórico) sem exibir valores. `.github/verify.py` aplica as mesmas regras e exige ações fixadas por SHA.

Every resource is hash-pinned in the catalog, screened before use and checked for leaks in both the index and history.

## Orquestração / Orchestration

```
mission.json ─► Controller.create ─► Journal (SQLite privado, fora do Git)
                      │
          run ─► _prompt (missão travada + skills verificadas + arquivos permitidos)
                      │
          order(routes) ─► providers.run (CLI oficial, sem ferramentas, ambiente mínimo)
                      │            └─ quota/budget ─► cooldowns ─► próximo provedor
                      ▼
               proposal ─► review (outro provedor) ─► stage (worktree) ─► testes ─► accept (humano)
```

- **Missão travada.** Objetivo, plano e critérios não mudam entre provedores. Notas do responsável entram como instruções separadas.
- **Contexto mínimo.** Apenas os arquivos listados, as skills obrigatórias e, se couber no limite, uma skill opcional escolhida por BM25 (`orchestration/retrieval.py`).
- **Continuidade.** Falha de cota, contexto, rede ou gasto passa a etapa ao próximo provedor autorizado. Cota e gasto geram uma pausa gravada; o provedor original retoma depois dela. Locks por arquivo impedem duas escritas simultâneas.
- **Sem aplicação automática.** Propostas viram uma worktree separada. Só `accept` com evidência humana avança a etapa. Nenhum merge é automático.
- **MCP.** `orchestration/mcp_server.py` expõe apenas `find_skills` por stdio, sem estado de tarefas nem shell.
- **Isolamento.** `orchestration/isolate.py` roda validadores fixos em contêiner sem rede, somente leitura e sem privilégios.

The controller keeps the mission locked, sends minimal context, rotates providers on limits, never applies output without human acceptance, and stores state outside Git.

## Orquestrador 8.0 / 8.0 orchestrator

```
tarefa ─► orchestrator.classify (sinais + BM25 por departamento) ─► nível 1..5
        ─► equipe mínima (planejador, executor, auditor, perfis temporários) ─► etapas com dependências
        ─► central.py: seletor de skills · coordenador · TaskStore · VerificationLoop · Budget/authorize · gateway
        ─► core.Controller (provedores autorizados, worktree, aceite humano)
```

Detalhes em [orchestration/README.md](orchestration/README.md). Regras em [docs/governance.md](docs/governance.md).

## Avaliação / Evaluation

`python3 -m orchestration.benchmark` mede a seleção de skills em consultas rotuladas (ajuste e validação separados) e o tamanho do contexto. Chamadas reais a modelos exigem `--authorize-live-usd`. `scripts/review.py` pontua evidências documentadas de candidatos (segurança, licença, testes, compatibilidade) com pesos fixos. Resultados sem execução real não são apresentados como medição de modelos.

## Público e privado / Public and private

Este repositório contém só material publicável. Diários de tarefas, checkpoints, resultados de testes, notas individuais, auditorias, relatórios, prompts internos e credenciais ficam fora dele: os registros de engenharia ficam no repositório privado `ELONEXT-INTERNAL`, e credenciais nunca vão para o Git. Veja a seção 7 de [docs/governance.md](docs/governance.md).

This repository holds publishable material only. Engineering records (test results, scores, audits, reports, the handoff log) live in the private ELONEXT-INTERNAL repository; credentials never enter Git.
