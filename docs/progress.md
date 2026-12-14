# Registro de progresso · Progress log

Registro público de continuidade entre agentes (Codex, Claude, Gemini e outros). Não contém credenciais, dados de clientes, instruções privadas nem resultados privados. Checkpoints e notas confidenciais ficam fora do Git, em um diretório privado (veja [orquestração](../orchestration/README.md)).

Public handoff log between agents. No credentials, customer data, private instructions or private results. Keep confidential checkpoints outside Git.

**Como usar / How to use** · Ao começar, leia este arquivo, confira `git log -1` e os PRs abertos. Ao terminar ou ao atingir o limite do provedor, atualize as seções abaixo no mesmo PR do trabalho. Read this file at task start; update it in the same PR before you stop.

## Objetivo original / Original goal

Manter a EloNext AI Labs como biblioteca prática de IA para projetos reais: catálogo bilíngue de skills e agentes, portal estático minimalista, orquestração local entre provedores com aprovação humana, e segurança e privacidade por padrão. Sem publicação ou merge automáticos.

## Identificador e requisitos / Task ID and requirements

- Tarefa atual: `elonext-skills-excellence-2026-12` (protocolo de excelência das skills próprias, 2026-12-13). Auditar e reescrever as 74 skills de `skills/` com avaliação inicial registrada antes das mudanças, pontuação com evidências via `scripts/review.py`, colaboração sem ciclos, carregamento progressivo e casos por skill. Sem aumentar a biblioteca, sem apagar conhecimento, sem declarar compatibilidade não testada.
- Tarefa anterior: `elonext-continuity-2026-12` (protocolo de continuidade autônoma enviado pelo mantenedor em 2026-12-13).
- Requisitos fixos: não apagar funcionalidades nem dados; PRs pequenos para revisão humana, sem merge automático nem force push; não declarar integração sem teste real; nada confidencial no Git; design minimalista do portal preservado.

## Estado atual / Current state

- Atualizado em / Updated: 2026-12-14, por Claude (Opus 5.5), continuando o trabalho do Codex.
- Último commit em `main`: `0186d02` (merge do PR #29). Integrados neste ciclo: #26 (auditoria e linha de base), #27 (grupo 1), #28 (web), #29 (design). O PR final `claude/skills-backend` traz os grupos 4 a 8.
- Ciclo das skills: avaliação inicial de `179dbc3` em [docs/skills/baseline.md](skills/baseline.md) (média 34,3; Experimental 1, Rejected 73; 110.867 caracteres). Depois da reescrita das 74 skills: Professional 49, Approved 25, Rejected 0, média 80,1 (`python3 scripts/skillaudit.py --date 2026-12-13`). 328.126 caracteres no total; núcleo carregado pelo MCP em média 2.719 por skill. Padrão, rubrica e evolução em [docs/skills/README.md](skills/README.md).
- Seleção BM25 com as skills novas: dev 24/24 (MRR 0.972), holdout 28/28 (0.905), holdout2 40/40 (0.921). Ressalva: as descrições em inglês de `webrtc-engineer` e `security-auditor` foram corrigidas depois de ver falhas do holdout2.
- Histórico do ciclo anterior: `2278433` (merge do PR #23), publicado. "pages build and deployment" concluído com sucesso. O workflow "Validate library" disparado manualmente (execução 49176043104) comparou byte a byte `index.html`, os arquivos do portal, `bm25.json`, `catalog.json` e as referências publicadas com o `main`: idênticos. O site foi aberto em https://elonext-tech.github.io/AI-LABS/ com uma região `main`, o link de pular, 217 recursos, a recomendação por BM25 funcionando e nenhum erro no console.
- PRs integrados ao `main` em 2026-12-13, com autorização do mantenedor, nesta ordem: #15, #14, #16, #17, #18, #19, #20, #21, #22. Antes do merge, a combinação inteira foi testada localmente (228 testes, portal, benchmark) e o resultado em `main` é idêntico, byte a byte, à árvore testada.
- PR #23 `claude/portal-bm25` integrado: recomendação do portal com o mesmo índice BM25.
- Aberto e fora do escopo: #6, rascunho automático de descoberta (somente metadados; exige revisão de licença e origem antes de qualquer importação).
- `main` não tem proteção de branch nem rulesets. O mantenedor autorizou aplicar a proteção (2026-12-13), mas a API administrativa é bloqueada no ambiente do agente; os comandos estão em [maintenance.md](maintenance.md). Secret scanning e push protection já estão ativos.
- PR #25 `claude/benchmark-v2`: conjunto `holdout2` (40 consultas escritas antes das mudanças), escopo explícito nas 11 skills sobrepostas, descrições reais em inglês para as 74 skills próprias, MCP `skill_info` e `skill_procedure`, `docs/maintenance.md`.

## Arquivos modificados neste ciclo / Files changed this cycle

Skills: `scripts/skillaudit.py`, `orchestration/skillparts.py`, `orchestration/skill_cases.json`, `orchestration/mcp_server.py` (`skill_procedure` com seções), `docs/skills/` (README, research, baseline, evidence), `tests/test_skills.py`; depois `skills/*/SKILL.md` em grupos. Final: `skills/*/SKILL.md` (74), `catalog.json`, `index.html`, `portal/bm25.json`, `agents/udp_*.toml` (16, só a linha de procedimentos), `orchestration/retrieval.py` (texto de encaminhamento fora do índice), `orchestration/README.md`, `CHANGELOG.md`.

`orchestration/retrieval.py`, `orchestration/benchmark.py`, `orchestration/benchmark_cases.json` (novo), `orchestration/isolate.py`, `orchestration/mcp_server.py`, `orchestration/README.md`, `tests/test_runtime.py`, `tests/runtime_integrations.py`, `CHANGELOG.md`, `AGENTS.md`, `CLAUDE.md` (novo), `docs/progress.md` (novo), `tests/test_progress.py` (novo).

#18: `orchestration/core.py`, `orchestration/providers/__init__.py`, `orchestration/retrieval.py`, `orchestration/dashboard.py`, `orchestration/dashboard_assets/app.js`, `orchestration/README.md`, `tests/test_orchestrator.py`, `tests/test_providers.py`, `GEMINI.md` (novo), `CHANGELOG.md`.

## Decisões técnicas / Technical decisions

1. **BM25 sem rede / Offline BM25.** Seleção de skills por BM25 sobre nome, descrição e texto do `SKILL.md` verificado por hash (`policies.skills`, que também aplica a triagem de injeção). Radicais simples pt/en. Sem embeddings neurais, downloads ou chamadas externas. Os métodos `literal` e `concepts` continuam disponíveis para comparação.
2. **Benchmark honesto.** 52 consultas rotuladas: 24 de ajuste (`dev`) e 28 de validação (`holdout`) escritas antes de qualquer ajuste. Vocabulário só pode ser ampliado a partir de falhas do `dev`. O teste mantém pisos no holdout.
3. **`vector()` inalterado.** A memória por tarefa grava vetores no diário privado. Mudar a tokenização quebraria `recall` em diários existentes, então o BM25 tem tokenização própria.
4. **Docker: código 3 = reprovado.** O CLI do Docker retorna 1 quando o daemon está fora. Antes isso era lido como reprovação válida. Agora só o código 3 reprova e qualquer outro código gera `RuntimeError`.
5. **MCP SDK 1.x e 2.x.** O SDK 2.x renomeou `FastMCP` para `MCPServer` e `isError` para `is_error`. O servidor e o teste aceitam os dois.
6. **Pilha de PRs.** #17 a #22 foram abertos em pilha sobre o #16 e mesclados no `main` em ordem, trocando a base de cada um para `main` antes do merge.
7. **Pausa por limite (#18).** Pausa gravada no diário privado com relógio de parede, porque precisa sobreviver a reinícios. Usa o horário informado pelo provedor, senão 15 min (cota) ou 1 h (gasto), teto de 24 h. Sem novas tentativas em segundo plano: o operador roda `run` de novo. Isso respeita os limites e termos de cada plataforma.
8. **Índice do portal (#23).** O navegador recebe um índice invertido pré-calculado em vez dos textos das skills: mesma pontuação, sem enviar 106 mil caracteres, carregado só ao recomendar.

## Tarefas concluídas / Done

- Contexto recuperado: AGENTS.md, README, CHANGELOG, docs, 17 branches, PRs #6, #14, #15, #16 e últimas execuções do Actions (todas com sucesso).
- Testes de todos os PRs abertos executados localmente: 207 (main, #14, #15) e 215 (#16) passam. Merge de #16 com #15 e de #14 com #15 sem conflitos (`git merge-tree`).
- Benchmark real de seleção de skills com três métodos e medida de contexto.
- Correção de compatibilidade do MCP com o SDK 2.3.0, verificada por stdio real.
- Correção da leitura de falha do Docker no validador isolado.
- Registro de progresso, ponteiros em AGENTS.md e CLAUDE.md.
- #25: holdout2 BM25 top-3 de 36 para 39 de 40, MRR de 0.782 para 0.950; holdout original mantido em 27/28 e 0.893; dev de 0.839 para 0.860. CLI: 25/28 e 39/40. Portal: 27/28 e 39/40. Contexto médio das 3 primeiras: 4.409 caracteres (antes 4.205), porque as notas de escopo aumentaram o texto das skills em ~4%. Notas de escopo (`> `) ficam fora do índice, senão uma skill subia pela tarefa que ela repassa ("video call" caiu para 4º lugar no primeiro ensaio).
- #23: o portal recebe `portal/bm25.json` (índice invertido gerado por `scripts/market.py`); o worker reproduz a tokenização e soma os mesmos pesos do Python (teste com Node compara todas as consultas, tolerância 0,01). Recomendação do estúdio, holdout top-3 de 24 para 27 de 28. Se o índice falhar, volta à busca por palavras.
- #22: `ARCHITECTURE.md` (componentes, fluxo de confiança, orquestração, público e privado) e `ROADMAP.md` (prioridades abertas sem datas).
- #21: auditoria do portal. `tests/portal_browser.py` (Playwright, Chromium) passa em 13 larguras de 320 a 1920 px, com filtros, favoritos, comparação, avaliações, diálogos, demonstração, falha e nova tentativa de referências externas e fundo estático sem WebGL. axe-core 4 (WCAG 2.2 AA + boas práticas) acusava 11 nós fora de regiões porque `<main>` era só a lista de resultados; corrigido. Console sem erros.
- #20: auditoria do histórico: 36 commits e 807 objetos de todas as branches sem credenciais nem arquivos privados (contagens apenas). Workflows já usam ações fixadas por SHA, permissões mínimas e `persist-credentials: false`. Faltava examinar o histórico e o JavaScript do portal no CodeQL.
- #19: busca do CLI unificada; holdout top-3 de 19 para 25 de 28, MRR de 0.602 para 0.847 (só skills próprias).
- #18: pausa por provedor após `quota`/`budget`, provedor em pausa nunca é chamado antes da hora, retomada pelo original por prioridade, painel mostra as pausas, `GEMINI.md`.

## Tarefas pendentes / Pending (por prioridade)

1. Concluído: #14 a #22 integrados.
2. Concluído no #19 e no #23: CLI, controlador, MCP e portal usam a mesma pontuação BM25.
3. Concluído no #25: as 11 skills sobrepostas são distintas (mídia vs. páginas, contrato vs. plataforma, matriz de aparelhos vs. código, desenvolvimento vs. entrega, build vs. promoção vs. índice). Cada uma ganhou uma nota de escopo que aponta a outra; nenhuma foi descontinuada nem apagada.
4. Concluído no #25: descrições reais em inglês. Concluído neste ciclo: as 74 skills no padrão 5.0 com exemplo, critérios e validação. Pendente: revisão independente por pessoa e benchmark com modelo real (registro em `docs/skills/evidence.json`).
8. Aplicar a proteção do `main`, o relato privado e o Dependabot ([maintenance.md](maintenance.md)).
5. Ensaio real Codex ↔ Claude (`--authorize-live-usd`) exige credenciais, Docker e autorização de gasto do mantenedor. Não executado. As integrações com provedores continuam testadas apenas com simulações.
6. Validar o horário de liberação com mensagens reais de cada CLI (hoje só simulado).
7. Copilot, Cursor e OpenCode documentam leitura de `AGENTS.md`; confirmar em cada ferramenta instalada.

## Erros encontrados / Errors found

- `orchestration/mcp_server.py` falhava ao iniciar com o SDK `mcp` 2.x (`ModuleNotFoundError: mcp.server.fastmcp`). Corrigido.
- `tests/runtime_integrations.py` usava `isError`, ausente no SDK 2.x. Corrigido.
- `orchestration/isolate.verify` tratava o código 1 do Docker (daemon indisponível) como reprovação. Corrigido.
- Consulta `site lento no carregamento` (dev) e `chamada de vídeo travando no android` (holdout) ainda não trazem a skill esperada entre as três primeiras. Mantidas como falhas conhecidas.
- Ciclo das skills: com as skills novas, o holdout2 caiu para 38/40 porque o texto "Não use… (outra-skill)" fazia uma skill subir pela tarefa que repassa. Corrigido no índice (o texto de encaminhamento fica fora), sem mudar rótulos nem pisos. Ainda erra no top-1: `3d` (dev, 3º), "shared tokens and inconsistent buttons" (3º, `token-optimization` acima de `design-system`).
- A triagem `scripts/trust.py` bloqueou textos legítimos ("pip install --require-hashes", "JavaScript:", nomes de hooks de instalação) e a checagem de privacidade marcou exemplos com `@`; os textos foram reescritos sem afrouxar as regras.

## Testes executados / Tests run

- `python3 -m unittest discover -s tests` · 222 testes no #17 e 225 no #18 e 227 no #19 e 228 no #20, #21 e #22, 230 no #23, OK (1 pulado), Python 3.13, Linux.
- Ciclo das skills: `python3 -m pytest -q tests` · 237 passaram, 1 pulado; `python3 scripts/skillaudit.py --date 2026-12-13 --strict` sem erros nem ciclos; `python3 scripts/check.py` OK.
- `python3 scripts/check.py` e `python3 .github/verify.py` · OK.
- `python3 -m orchestration.benchmark` · holdout BM25 top-3 27/28, MRR 0.893 (conceitos: 22/28, 0.729).
- `python3 -m tests.runtime_integrations --mcp-only` · MCP stdio OK com `mcp` 2.3.0.
- Portal: `CHROMIUM_PATH=<chrome> python3 tests/portal_browser.py` com o site servido em 127.0.0.1:8086 · OK. axe-core sem violações.
- Não executado: validadores em Docker (sem daemon no ambiente), chamadas reais a provedores, Windows e macOS (cobertos pelo Actions), Firefox e WebKit (navegadores não instalados neste ambiente).

## Reversão / Rollback

Cada PR é independente em commits pequenos. Para desfazer, reverta o merge do PR (`git revert -m 1 <merge>`). O #18 adiciona apenas o campo `cooldowns` ao estado privado; diários antigos continuam válidos e o campo é ignorado após a reversão. O #17 não altera o formato do diário. Para voltar todo o ciclo, `main` antes da integração estava em `6baa2b5`: reverta os merges do mais novo ao mais antigo (#24, #23, #22 … #16, #14, #15), sem reescrever o histórico. O GitHub Pages republica a cada push em `main`.

## Próxima ação recomendada / Recommended next action

Ciclo das skills: integrar o PR final (grupos 4 a 8) após o CI e conferir o Pages pelo workflow "Validate library". Depois, revisão independente de uma amostra de skills por pessoa e, com credenciais e orçamento autorizados, benchmark com modelo real (sem skill / skill antiga / skill nova). Nenhuma skill chega a Elite sem essas evidências.

Ciclo anterior:

Seguir o [ROADMAP.md](../ROADMAP.md): primeiro o item 4 (skills sobrepostas, com aprovação e sem apagar conteúdo) e o item 5 (descrições reais em inglês), medindo com `python3 -m orchestration.benchmark` antes e depois. O item 2 (ensaio real entre provedores) depende de credenciais e limite de gasto do mantenedor.
