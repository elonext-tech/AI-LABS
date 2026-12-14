## AI-LABS 6.0 · Departamentos

- 20 departamentos em `orchestration/departments.json`. Cada skill própria declara `metadata.department` no `SKILL.md` e conta em um só departamento; o catálogo traz o campo `department` e a área com o nome do departamento. Inventário das 74 skills existentes: IA 8, design 10, 3D e animação 7, frontend 6, cloud 6, qualidade 6, mobile 5, software 4, segurança 4, comunicação 4, publicação 4, backend 3, dados 2, banco de dados 1, jogos 1, automação 1, educação 1, marketing 1, administração 0, finanças 0.
- Lote 1 (inteligência artificial e orquestração), 12 skills novas, escritas depois dos casos de teste: `rag-engineering`, `llm-evaluation`, `prompt-engineering`, `model-routing`, `agent-memory`, `agent-tool-design`, `llm-cost-control`, `mlops-lifecycle`, `structured-output`, `model-fine-tuning`, `llm-observability`, `agent-workflow-design`. O departamento fica com 20 skills.
- Três agentes de IA no contrato 6.0 (missão, competências, limites, skills autorizadas, ferramentas, ativação, entrada, saída, colaboração, permissões mínimas e aprovação): `ai_solution_architect` (planejador, somente leitura), `ai_systems_engineer` (executor) e `ai_evaluation_auditor` (auditor, somente leitura, não aprova trabalho do qual participou). Os 16 perfis `udp_*` ganharam departamento e papel; o contrato deles será revisado no lote de cada departamento.
- Seleção por departamento: `rank(..., department=)`, `orchestration.departments.route()` (departamentos, até 3 skills cada e agentes por papel; `multi` indica colaboração), MCP `list_departments` e `route_task`, `find_skills` com `department`, CLI `labs.py departments`, `labs.py route` e `labs.py search --department`. O orquestrador grava o encaminhamento no estado da tarefa.
- Auditoria de sobreposição `scripts/overlap.py` (nomes, descrições, ativação, texto, seleção, ciclos, agentes redundantes e contrato dos agentes). Gera candidatos, nunca apaga. 54 pares revisados em `docs/skills/overlap-review.json`; duas fronteiras corrigidas (`prompt-engineering` × `image-brief`, `rag-engineering` × `chat-design`). Matriz de responsabilidades em `docs/departments.md`.
- Lote 2 (engenharia de software), 16 skills novas, escritas depois dos casos de teste: `safe-refactoring`, `legacy-migration`, `requirements-engineering`, `architecture-decision-records`, `software-architecture`, `modular-design`, `distributed-systems-design`, `reliability-engineering`, `technical-debt-management`, `domain-driven-design`, `static-analysis`, `type-system-adoption`, `error-handling-design`, `concurrency-engineering`, `cli-tool-design`, `library-api-design`. O departamento fica com 20 skills. Agentes no contrato 6.0: `udp_architecture` (planejador, somente leitura, reescrito), `software_engineer` (executor, novo) e `udp_review` (auditor, somente leitura, reescrito).
- Lote 3 (frontend e desenvolvimento web), 14 skills novas, escritas depois dos casos de teste: `client-routing`, `rendering-strategies`, `css-architecture`, `progressive-web-app`, `frontend-build-tooling`, `web-internationalization`, `web-components`, `browser-compatibility`, `client-side-storage`, `frontend-observability`, `file-upload-ui`, `large-list-rendering`, `third-party-scripts`, `realtime-web-ui`. O departamento fica com 20 skills. Agentes no contrato 6.0: `frontend_architect` (planejador, novo), `udp_frontend` (executor, reescrito) e `frontend_auditor` (auditor, novo).
- Roteamento e benchmark: conjunto `holdout8` (44 consultas) escrito antes de qualquer mudança; `route()` passa a devolver até 5 departamentos (antes 4), com teste que limita a média a 3,5. Routing returns up to 5 departments, guarded by an average-size test.
- Busca da linha de comando: skills próprias ordenadas só pelo BM25 medido, igual a `find_skills`. CLI search ranks first-party skills by BM25 only.
- Lote 12 (jogos e experiências interativas), 19 skills novas, escritas depois dos casos de teste: `game-design-fundamentals`, `unity-engineering`, `godot-engineering`, `unreal-engineering`, `web-game-engines`, `ecs-architecture`, `game-physics-collision`, `multiplayer-netcode`, `game-input-controls`, `game-ai-behavior`, `procedural-content-generation`, `game-balancing-economy`, `game-save-systems`, `game-audio-design`, `game-ui-hud`, `game-performance-profiling`, `game-accessibility`, `playtesting-analytics`, `game-release-ratings`. O departamento fica com 20 skills. Agentes novos no contrato 6.0: `game_designer` (planejador), `game_engineer` (executor) e `game_auditor` (auditor).
- Lote 11 (comunicação e transmissão digital), 16 skills novas, escritas depois dos casos de teste: `sfu-media-servers`, `turn-server-operations`, `adaptive-bitrate-streaming`, `video-transcoding`, `live-ingest-protocols`, `video-player-engineering`, `voice-audio-processing`, `simulcast-bandwidth`, `call-quality-telemetry`, `screen-sharing`, `call-recording`, `chat-messaging-systems`, `live-captions-transcription`, `sip-telephony`, `media-encryption-e2ee`, `media-device-management`. O departamento fica com 20 skills. Agentes novos no contrato 6.0: `communication_architect` (planejador), `communication_engineer` (executor) e `communication_auditor` (auditor).
- Benchmark: conjunto `holdout7` (50 consultas, cinco por departamento concluído), escrito antes de qualquer mudança no mecanismo de seleção e sem executar a busca nelas. Medição: dentro do departamento top-3 45/50, MRR 0,845.
- Lote 10 (cloud e infraestrutura), 14 skills novas, escritas depois dos casos de teste: `docker-containers`, `kubernetes-workloads`, `infrastructure-as-code`, `cloud-iam-least-privilege`, `cloud-networking`, `serverless-functions`, `disaster-recovery-planning`, `dns-tls-certificates`, `autoscaling-capacity`, `environment-management`, `linux-server-operations`, `gitops-deployments`, `load-balancing`, `cloud-migration-planning`. O departamento fica com 20 skills. Agentes no contrato 6.0: `cloud_architect` (planejador, novo), `udp_infrastructure` (executor, reescrito) e `cloud_auditor` (auditor, novo).
- Benchmark: conjunto `holdout6` (48 consultas dos departamentos 1 a 9, escritas depois do lote 9 e antes de qualquer mudança na seleção, sem executar a busca nelas). Testadas palavras vazias em português e inglês, peso do cabeçalho (1,5, 2 e 3) e fator de cobertura dos termos, escolhendo por `dev` e `holdout3` e validando no `holdout6`: ganhos pequenos e inconsistentes (o melhor subiu o `holdout6` de 0,647 para 0,689 de MRR, mas perdeu 2 no top-3 e caiu em `holdout2` e `holdout5`), e o fator de cobertura quebraria a paridade com o índice do portal. Nada foi adotado. O `holdout6` entra no orçamento global e ganha piso dentro do departamento (top-3 41, MRR 0,78, encaminhamento 44).
- Lote 9 (cibersegurança defensiva), 16 skills novas, escritas depois dos casos de teste: `threat-modeling`, `secrets-management`, `vulnerability-management`, `incident-response`, `security-logging-detection`, `browser-security-headers`, `xss-prevention`, `injection-prevention`, `ssrf-prevention`, `csrf-protection`, `supply-chain-security`, `cryptography-practices`, `abuse-rate-limiting`, `secure-file-upload`, `vulnerability-disclosure`, `security-testing-pipeline`. O departamento fica com 20 skills. Agentes no contrato 6.0: `security_architect` (planejador, novo), `security_engineer` (executor, novo) e `udp_security` (auditor, reescrito).
- Lote 8 (desenvolvimento mobile), 15 skills novas, escritas depois dos casos de teste: `ios-app-engineering`, `flutter-engineering`, `react-native-engineering`, `capacitor-hybrid-apps`, `mobile-push-notifications`, `mobile-deep-links`, `mobile-offline-sync`, `app-store-release`, `mobile-performance`, `mobile-accessibility`, `mobile-privacy-permissions`, `mobile-testing`, `mobile-crash-monitoring`, `in-app-purchases`, `mobile-secure-storage`. O departamento fica com 20 skills. Agentes novos no contrato 6.0: `mobile_architect` (planejador), `mobile_engineer` (executor) e `mobile_auditor` (auditor).
- Lote 7 (gráficos 3D e animações), 13 skills novas, escritas depois dos casos de teste: `asset-pipeline-3d`, `pbr-materials`, `skeletal-animation`, `svg-animation`, `lottie-animation`, `canvas-2d-graphics`, `css-animation`, `postprocessing-effects`, `procedural-graphics`, `particle-systems`, `interaction-3d`, `webxr-experiences`, `motion-design`. O departamento fica com 20 skills. Agentes no contrato 6.0: `udp_motion` (planejador, reescrito), `udp_graphics` (executor, reescrito) e `graphics_auditor` (auditor, novo).
- Lote 6 (design e experiência do usuário), 10 skills novas, escritas depois dos casos de teste: `user-interviews`, `usability-testing`, `information-architecture`, `ux-writing`, `wireframing-prototyping`, `data-visualization-design`, `form-design`, `iconography`, `design-handoff`, `heuristic-evaluation`. O departamento fica com 20 skills. Agentes no contrato 6.0: `udp_ux` (planejador, reescrito), `product_designer` (executor, novo) e `udp_accessibility` (auditor, reescrito).
- Benchmark: medição dentro do departamento (`bm25_department`, com acerto do roteamento), conjuntos `holdout3`, `holdout4` e `holdout5` escritos antes de cada mudança, e orçamento de queda por lote para a busca global (`orchestration/benchmark_baseline.json`), por decisão do mantenedor.
- Lote 5 (banco de dados), 19 skills novas, escritas depois dos casos de teste: `sql-query-tuning`, `postgres-maintenance`, `backup-and-recovery`, `replication-failover`, `table-partitioning`, `database-sharding`, `database-security`, `database-upgrade`, `document-database-modeling`, `redis-data-structures`, `full-text-search`, `vector-search`, `time-series-data`, `embedded-sqlite`, `orm-data-access`, `personal-data-retention`, `change-data-capture`, `database-testing`, `locking-and-deadlocks`. O departamento fica com 20 skills. Agentes no contrato 6.0: `database_architect` (planejador, novo), `udp_database` (executor, reescrito) e `database_auditor` (auditor, novo).
- Lote 4 (backend e APIs), 17 skills novas, escritas depois dos casos de teste: `graphql-api-design`, `grpc-services`, `webhook-delivery`, `event-streaming`, `server-caching`, `api-authorization`, `input-validation`, `payment-integration`, `notification-delivery`, `object-storage`, `backend-observability`, `backend-performance`, `data-import-export`, `service-lifecycle`, `realtime-backend`, `backend-for-frontend`, `service-authentication`. O departamento fica com 20 skills. Agentes no contrato 6.0: `backend_architect` (planejador, novo), `udp_backend` (executor, reescrito) e `backend_auditor` (auditor, novo).
- Portal: filtro de área mostra os departamentos com a quantidade real de recursos.
- 20 departments with single-department skill membership, AI batch (12 new skills, 3 agents with an 11-section contract), department routing in BM25/MCP/CLI/orchestrator, overlap audit with reviewed candidates and a generated responsibility matrix.

## Skills 5.0

- Avaliação estrutural das 74 skills próprias (`scripts/skillaudit.py`), com evidências por critério e nota calculada por `scripts/review.py`. Linha de base registrada antes da reescrita: média 34,3 (Experimental 1, Rejected 73). Casos por skill (consultas e conceitos) em `orchestration/skill_cases.json`. MCP `skill_procedure` carrega só o núcleo da skill e as demais seções sob demanda.
- Grupo 1 reescrito no padrão 5.0 (ativação, entrada, procedimento, exemplo, erros, segurança, aprovação, colaboração, validação, referências): `cloudflare-engineering`, `cloudflare-engineer`, `performance-engineering`, `performance-engineer`, `regression-testing`, `regression-tester`, `security-audit`, `security-auditor`, `release-check`, `release-engineering`, `release-manager`. Escopos separados e encaminhamentos sem ciclos.
- Grupo 2 (web): `frontend-engineering`, `fullstack-development`, `accessibility-engineering`, `responsive-design`, `visual-regression`, `landing-page-builder`, `professional-web-builder`, `interactive-portfolio`.
- Grupo 3 (design): `premium-web-design`, `design-system`, `typography-engineering`, `liquid-glass-design`, `visual-benchmarking`, `advanced-ui-ux`, `ui-ux-designer`, `image-brief`, `chat-design`.
- Grupo 4 (3D e animação): `threejs-engineering`, `shader-development`, `webgl-webgpu`, `gsap-motion`, `cinematic-scroll`, `parallax-engineering`, `motion-performance`, `game-loop`. Licença do GSAP atualizada (Standard "No Charge", 2025).
- Grupo 5 (mobile e vídeo): `webrtc-engineer`, `multi-stream-rendering`, `android-engineer`, `android-signing`, `udp-android-oauth-check`, `android-updater`, `mobile-app-engineering`, `competitive-benchmarking`. Inclui `targetSdk` exigido pela Play desde 31/08/2026 (API 36), `foregroundServiceType` e Credential Manager.
- Grupo 6 (backend, dados e nuvem): `api-engineering`, `backend-engineering`, `database-architecture`, `saas-development`, `authentication-security`, `firebase-engineering`, `firebase-zero-cost`, `cost-optimization`, `deployment-engineering`, `github-maintainer`, `pdf-ocr`, `spreadsheet-report`.
- Grupo 7 (IA e continuidade): `agent-handoff`, `checkpoint-recovery`, `context-engineering`, `cross-agent-review`, `multi-ai-orchestration`, `token-optimization`, `udp-learn`, `udp-universal-v6` (planejamento e seleção de skills).
- Grupo 8 (qualidade, preservação, pesquisa e conteúdo): `automated-testing`, `self-verification`, `root-cause-analysis`, `code-preservation`, `project-preservation`, `competitive-research`, `dependency-intelligence`, `technology-update-audit`, `blog-editor`, `lesson-design`. Pares sobrepostos separados por escopo (código × aplicativo, passagem × retomada, contexto × tokens, testes × verificação final).
- Seleção BM25: além das notas `> `, ficam fora do índice a cláusula "Não use…" da descrição, as linhas "Não use…" e a seção `## Colaboração`, porque apontam para outras skills. Descrições em inglês de `webrtc-engineer` e `security-auditor` corrigidas para traduzir fielmente o texto em português (essa correção foi feita depois de ver falhas do holdout2, então esse conjunto deixou de ser totalmente cego).
- Os 16 agentes `udp_*` indicam as skills de procedimento da sua área e pedem só o núcleo via `skill_procedure`. Permissões e `sandbox_mode` inalterados.
- Todas as 74 skills no padrão 5.0: Professional 49, Approved 25, nenhuma Rejected, média 80,1 (antes: Experimental 1, Rejected 73). Nota máxima possível sem revisão independente: 83.
- Structural audit of the 74 first-party skills with per-criterion evidence scored by `scripts/review.py`. Baseline recorded before the rewrite: mean 34.3. Per-skill cases in `orchestration/skill_cases.json`. MCP `skill_procedure` returns the core sections by default and the rest on request.

## Runtime

- Busca por conceitos, memória por tarefa, MCP local, métricas e testes opcionais de transferência e isolamento.
- Concept lookup, task memory, local MCP, telemetry and optional handoff and isolation tests.
- Seleção de skills por BM25 sobre o texto verificado dos procedimentos, avaliada em 52 consultas rotuladas (validação: top-3 de 22 para 27 de 28). Servidor MCP compatível com o SDK 2.x. Falha do Docker não é mais lida como reprovação. Registro de progresso em `docs/progress.md`.
- BM25 skill selection over hash-verified procedure text, measured on 52 labeled queries (holdout top-3 from 22 to 27 of 28). MCP server works with SDK 2.x. A Docker daemon failure is no longer read as a rejection. Progress log in `docs/progress.md`.
- Pausa por limite de uso por provedor, sem chamadas antecipadas, com retomada pelo provedor original após o horário informado. `GEMINI.md` aponta para AGENTS.md.
- Per-provider pause after usage limits, no early calls, and resumption by the original provider after the stated time. `GEMINI.md` points to AGENTS.md.
- `labs.py search` usa a mesma pontuação BM25 do controlador e do MCP (validação: top-3 de 19 para 25 de 28).
- `labs.py search` shares the BM25 score used by the controller and MCP (holdout top-3 from 19 to 25 of 28).
- Guard 0.2.0: `--history` examina todo o histórico Git sem exibir valores e roda no CI. CodeQL passa a analisar também JavaScript.
- Guard 0.2.0: `--history` scans all reachable Git history without printing values and runs in CI. CodeQL now also analyzes JavaScript.
- Portal: região principal (`main`) envolve o conteúdo, link para pular ao conteúdo, lista de resultados em `#results`. axe-core sem violações em 320 e 1440 px. Visual inalterado.
- Portal: a single `main` landmark wraps the content, skip link added, results list moved to `#results`. No axe-core violations at 320 and 1440 px. Visual design unchanged.
- `ARCHITECTURE.md` e `ROADMAP.md` em português e inglês. / Bilingual architecture overview and roadmap.
- Portal: a recomendação do estúdio usa o mesmo índice BM25 (`portal/bm25.json`, gerado por `scripts/market.py`), com os mesmos pesos do Python e retorno à busca por palavras se o índice falhar. Validação: top-3 de 24 para 27 de 28.
- Portal: the studio recommendation uses the same BM25 index generated by `scripts/market.py`, matching Python scores, with keyword fallback. Holdout top-3 from 24 to 27 of 28.
- Skills: descrições técnicas reais em inglês para as 74 skills próprias; escopo explícito com encaminhamento nos 11 pares sobrepostos (Cloudflare, desempenho, regressão, segurança, entrega). Novo conjunto de validação `holdout2` com 40 consultas: BM25 top-3 de 36 para 39, MRR de 0.782 para 0.950. Notas de escopo (`> `) não entram no índice.
- Skills: real English descriptions for all 74 first-party skills and explicit scope notes for the 11 overlapping skills. New 40-query `holdout2` set: BM25 top-3 from 36 to 39, MRR from 0.782 to 0.950. Scope notes are excluded from the index.
- MCP: `skill_info` e `skill_procedure`, somente leitura, com validação de nome e testes por stdio. / MCP: read-only `skill_info` and `skill_procedure` with name validation and stdio tests.

# 0.1.0

Primeira edição do Guard e do guia Release Check. Validação local do catálogo, documentação e índice Git.

Initial Guard and Release Check guide. Local validation of the catalog, documentation and Git index.

# 4.0.0 • Experimental

Biblioteca bilíngue, seleção e composição local, pacote Codex, perfis TOML, descoberta diária e coordenação por propostas. Os recursos importados de PM Skills conservam a licença MIT e a versão da origem. Guard permanece na linha 0.1.0.

Bilingual library, offline marketplace, selection and composition, Codex bundle, TOML profiles, daily discovery and proposal-based handoffs. The PM Skills adaptations retain upstream licensing and version information. Guard remains on 0.1.0.

## Curadoria / Curation

Adicionados seis procedimentos de engenharia e produtividade de Matt Pocock em edição documental MIT, com exemplos e proveniência.

Added six MIT engineering and productivity guides by Matt Pocock with supporting materials and per-file provenance.

## 2026-12-13 · Biblioteca / Library
- Pesquisa local, fichas agrupadas, filtros, exemplos e ilustração 3D sem chamadas externas.
- Offline search, grouped entries, filters, plugin examples and a local 3D illustration.
- Índice de referências separado dos recursos instaláveis. External references are listed separately from installable resources.

## 2026-12-13 · Isolation / Isolamento
- Verificação individual de integridade e estrutura das skills, triagem local de instruções e dependências e bloqueio de memória em repositórios Git.
- Per-skill document checks, input screening and private state isolation. Portability checks run on Linux, macOS and Windows.

## 2026-12-13 · Estúdio / Studio
- Portal modular com WebGL, favoritos, avaliação local, comparação, demonstração e links individuais por origem.
- Smaller HTML entry point, deferred external index, browser tasks and optional on-device conversation.

- Portal • Portfólio, fonte compacta, referências sob demanda e exportação estática / Portfolio, compact font, on-demand references and static export.

- Navegação móvel completa, painel ativo e detalhes dos produtos / Full mobile navigation, active panel and product details.

## Não publicado / Unreleased

- Conduta, contribuição, segurança e avisos de terceiros em português e inglês. Licença MIT preservada.
- Conduct, contribution, security and third-party notices in Portuguese and English. MIT license unchanged.
