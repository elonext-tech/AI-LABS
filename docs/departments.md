# Departamentos e responsabilidades · Departments and responsibilities

Gerado por `python3 scripts/overlap.py --write-matrix`. Não edite à mão. Generated file; do not edit by hand.

Progresso real da expansão 6.0: **400 de 400 skills próprias**, **60 de 60 agentes** associados a um papel, **20 de 20 departamentos completos** (20 skills e os três papéis). A meta de quantidade foi atingida; revisão humana independente continua pendente.

Real progress: 400/400 first-party skills, 60/60 agents with a role, 20/20 complete departments.

Papéis: planejador (requisitos, diagnóstico, plano e critérios), executor (implementação e integração) e auditor (revisão independente, sem aprovar o próprio trabalho). Cada skill conta em um só departamento; a colaboração entre departamentos aparece na segunda tabela.

Agentes no contrato 6.0 (11 seções): departamentos `ai`, `software`, `frontend`, `backend`, `database`, `design`, `graphics`, `mobile`, `security`, `cloud`, `communication`, `games`, `automation`, `quality`, `delivery`, `education`, `marketing`, `business`, `data`, `finance`. Os perfis `udp_*` seguem no formato 4.0 até o lote do seu departamento.

## Matriz · Matrix

| # | Departamento | Skills | Meta | Planejador | Executor | Auditor | Skills próprias |
|---:|---|---:|---:|---|---|---|---|
| 1 | Inteligência artificial e orquestração | 20 | 20 | `ai_solution_architect` | `ai_systems_engineer` | `ai_evaluation_auditor` | `agent-handoff`, `agent-memory`, `agent-tool-design`, `agent-workflow-design`, `checkpoint-recovery`, `context-engineering`, `cross-agent-review`, `llm-cost-control`, `llm-evaluation`, `llm-observability`, `mlops-lifecycle`, `model-fine-tuning`, `model-routing`, `multi-ai-orchestration`, `prompt-engineering`, `rag-engineering`, `structured-output`, `token-optimization`, `udp-learn`, `udp-universal-v6` |
| 2 | Engenharia de software | 20 | 20 | `udp_architecture` | `software_engineer` | `udp_review` | `architecture-decision-records`, `cli-tool-design`, `code-preservation`, `concurrency-engineering`, `distributed-systems-design`, `domain-driven-design`, `error-handling-design`, `legacy-migration`, `library-api-design`, `modular-design`, `project-preservation`, `reliability-engineering`, `requirements-engineering`, `root-cause-analysis`, `safe-refactoring`, `software-architecture`, `static-analysis`, `technical-debt-management`, `technology-update-audit`, `type-system-adoption` |
| 3 | Frontend e desenvolvimento web | 20 | 20 | `frontend_architect` | `udp_frontend` | `frontend_auditor` | `browser-compatibility`, `client-routing`, `client-side-storage`, `css-architecture`, `file-upload-ui`, `frontend-build-tooling`, `frontend-engineering`, `frontend-observability`, `fullstack-development`, `interactive-portfolio`, `landing-page-builder`, `large-list-rendering`, `professional-web-builder`, `progressive-web-app`, `realtime-web-ui`, `rendering-strategies`, `responsive-design`, `third-party-scripts`, `web-components`, `web-internationalization` |
| 4 | Backend e APIs | 20 | 20 | `backend_architect` | `udp_backend` | `backend_auditor` | `api-authorization`, `api-engineering`, `backend-engineering`, `backend-for-frontend`, `backend-observability`, `backend-performance`, `data-import-export`, `event-streaming`, `graphql-api-design`, `grpc-services`, `input-validation`, `notification-delivery`, `object-storage`, `payment-integration`, `realtime-backend`, `saas-development`, `server-caching`, `service-authentication`, `service-lifecycle`, `webhook-delivery` |
| 5 | Banco de dados | 20 | 20 | `database_architect` | `udp_database` | `database_auditor` | `backup-and-recovery`, `change-data-capture`, `database-architecture`, `database-security`, `database-sharding`, `database-testing`, `database-upgrade`, `document-database-modeling`, `embedded-sqlite`, `full-text-search`, `locking-and-deadlocks`, `orm-data-access`, `personal-data-retention`, `postgres-maintenance`, `redis-data-structures`, `replication-failover`, `sql-query-tuning`, `table-partitioning`, `time-series-data`, `vector-search` |
| 6 | Design e experiência do usuário | 20 | 20 | `udp_ux` | `product_designer` | `udp_accessibility` | `accessibility-engineering`, `advanced-ui-ux`, `chat-design`, `data-visualization-design`, `design-handoff`, `design-system`, `form-design`, `heuristic-evaluation`, `iconography`, `image-brief`, `information-architecture`, `liquid-glass-design`, `premium-web-design`, `typography-engineering`, `ui-ux-designer`, `usability-testing`, `user-interviews`, `ux-writing`, `visual-benchmarking`, `wireframing-prototyping` |
| 7 | Gráficos 3D e animações | 20 | 20 | `udp_motion` | `udp_graphics` | `graphics_auditor` | `asset-pipeline-3d`, `canvas-2d-graphics`, `cinematic-scroll`, `css-animation`, `gsap-motion`, `interaction-3d`, `lottie-animation`, `motion-design`, `motion-performance`, `parallax-engineering`, `particle-systems`, `pbr-materials`, `postprocessing-effects`, `procedural-graphics`, `shader-development`, `skeletal-animation`, `svg-animation`, `threejs-engineering`, `webgl-webgpu`, `webxr-experiences` |
| 8 | Desenvolvimento mobile | 20 | 20 | `mobile_architect` | `mobile_engineer` | `mobile_auditor` | `android-engineer`, `android-signing`, `android-updater`, `app-store-release`, `capacitor-hybrid-apps`, `flutter-engineering`, `in-app-purchases`, `ios-app-engineering`, `mobile-accessibility`, `mobile-app-engineering`, `mobile-crash-monitoring`, `mobile-deep-links`, `mobile-offline-sync`, `mobile-performance`, `mobile-privacy-permissions`, `mobile-push-notifications`, `mobile-secure-storage`, `mobile-testing`, `react-native-engineering`, `udp-android-oauth-check` |
| 9 | Cibersegurança defensiva | 20 | 20 | `security_architect` | `security_engineer` | `udp_security` | `abuse-rate-limiting`, `authentication-security`, `browser-security-headers`, `cryptography-practices`, `csrf-protection`, `dependency-intelligence`, `incident-response`, `injection-prevention`, `secrets-management`, `secure-file-upload`, `security-audit`, `security-auditor`, `security-logging-detection`, `security-testing-pipeline`, `ssrf-prevention`, `supply-chain-security`, `threat-modeling`, `vulnerability-disclosure`, `vulnerability-management`, `xss-prevention` |
| 10 | Cloud e infraestrutura | 20 | 20 | `cloud_architect` | `udp_infrastructure` | `cloud_auditor` | `autoscaling-capacity`, `cloud-iam-least-privilege`, `cloud-migration-planning`, `cloud-networking`, `cloudflare-engineer`, `cloudflare-engineering`, `cost-optimization`, `deployment-engineering`, `disaster-recovery-planning`, `dns-tls-certificates`, `docker-containers`, `environment-management`, `firebase-engineering`, `firebase-zero-cost`, `gitops-deployments`, `infrastructure-as-code`, `kubernetes-workloads`, `linux-server-operations`, `load-balancing`, `serverless-functions` |
| 11 | Comunicação e transmissão digital | 20 | 20 | `communication_architect` | `communication_engineer` | `communication_auditor` | `adaptive-bitrate-streaming`, `call-quality-telemetry`, `call-recording`, `chat-messaging-systems`, `competitive-benchmarking`, `live-captions-transcription`, `live-ingest-protocols`, `media-device-management`, `media-encryption-e2ee`, `multi-stream-rendering`, `performance-engineer`, `screen-sharing`, `sfu-media-servers`, `simulcast-bandwidth`, `sip-telephony`, `turn-server-operations`, `video-player-engineering`, `video-transcoding`, `voice-audio-processing`, `webrtc-engineer` |
| 12 | Jogos e experiências interativas | 20 | 20 | `game_designer` | `game_engineer` | `game_auditor` | `ecs-architecture`, `game-accessibility`, `game-ai-behavior`, `game-audio-design`, `game-balancing-economy`, `game-design-fundamentals`, `game-input-controls`, `game-loop`, `game-performance-profiling`, `game-physics-collision`, `game-release-ratings`, `game-save-systems`, `game-ui-hud`, `godot-engineering`, `multiplayer-netcode`, `playtesting-analytics`, `procedural-content-generation`, `unity-engineering`, `unreal-engineering`, `web-game-engines` |
| 13 | Automação e produtividade | 20 | 20 | `automation_architect` | `automation_engineer` | `automation_auditor` | `airflow-pipelines`, `automation-error-recovery`, `background-job-queues`, `browser-automation`, `chatops-bots`, `document-generation`, `github-actions-workflows`, `google-apps-script`, `human-in-the-loop-approvals`, `mcp-servers`, `n8n-workflows`, `pdf-ocr`, `process-discovery`, `saas-api-integrations`, `scheduled-jobs`, `shell-scripting`, `task-runners`, `temporal-durable-workflows`, `web-scraping`, `workflow-monitoring` |
| 14 | Testes, qualidade e desempenho | 20 | 20 | `udp_performance` | `udp_testing` | `quality_auditor` | `api-testing`, `automated-testing`, `bug-reporting-triage`, `chaos-engineering`, `code-coverage-analysis`, `contract-testing`, `exploratory-testing`, `load-testing`, `memory-leak-profiling`, `mutation-testing`, `performance-engineering`, `property-based-testing`, `quality-metrics`, `regression-tester`, `regression-testing`, `risk-based-test-planning`, `self-verification`, `service-virtualization-mocking`, `test-data-management`, `visual-regression` |
| 15 | Gestão de projetos e publicação | 20 | 20 | `delivery_manager` | `delivery_coordinator` | `udp_release` | `backlog-management`, `capacity-planning-teams`, `change-management-adoption`, `cross-team-dependencies`, `estimation-forecasting`, `feature-flags`, `github-maintainer`, `kanban-flow`, `meeting-facilitation`, `okr-goal-setting`, `project-charter-scoping`, `project-risk-management`, `raci-decision-rights`, `release-check`, `release-engineering`, `release-manager`, `retrospectives`, `roadmap-planning`, `scrum-practices`, `stakeholder-communication` |
| 16 | Educação | 20 | 20 | `learning_designer` | `education_developer` | `education_auditor` | `academic-integrity`, `ai-in-education`, `assessment-item-writing`, `curriculum-mapping`, `digital-credentials`, `educational-video`, `elearning-packaging`, `formative-feedback`, `learning-analytics`, `lesson-design`, `lms-course-setup`, `lti-tool-integration`, `project-based-learning`, `rubric-grading`, `spaced-retrieval-practice`, `student-data-privacy`, `training-evaluation`, `training-needs-analysis`, `tutoring-mentoring`, `universal-design-learning` |
| 17 | Marketing e produção de conteúdo | 20 | 20 | `marketing_strategist` | `marketing_specialist` | `udp_seo` | `blog-editor`, `brand-voice`, `content-strategy`, `conversion-rate-optimization`, `email-deliverability`, `ga4-analytics`, `influencer-marketing`, `keyword-search-intent`, `lifecycle-email`, `local-seo`, `marketing-attribution`, `marketing-consent`, `online-reviews`, `press-relations`, `search-ads`, `social-ads`, `social-media-calendar`, `structured-data-markup`, `technical-seo`, `utm-campaign-tracking` |
| 18 | Administração empresarial | 20 | 20 | `business_planner` | `business_operations` | `business_auditor` | `balanced-scorecard`, `business-model-canvas`, `business-plan`, `compliance-program`, `consumer-rights-cdc`, `continuous-improvement-pdca`, `contract-management`, `customer-satisfaction-nps`, `customer-service-sac`, `employee-onboarding`, `inventory-control`, `iso9001-quality-system`, `lgpd-governance`, `performance-review`, `purchasing-procurement`, `recruitment-selection`, `sales-pipeline-crm`, `standard-operating-procedures`, `strategic-planning-swot`, `supplier-management` |
| 19 | Análise de dados e pesquisa de mercado | 20 | 20 | `udp_research` | `data_analyst` | `data_auditor` | `cohort-retention-analysis`, `competitive-research`, `customer-segmentation`, `data-cleaning-pandas`, `data-dictionary`, `data-quality-checks`, `descriptive-statistics`, `exploratory-data-analysis`, `hypothesis-testing`, `ibge-public-data`, `market-sizing`, `predictive-model-evaluation`, `qualitative-market-research`, `regression-analysis`, `reproducible-notebooks`, `sampling-design`, `spreadsheet-report`, `sql-analytics-queries`, `survey-questionnaire-design`, `time-series-forecasting` |
| 20 | Gestão financeira | 20 | 20 | `finance_planner` | `finance_operations` | `finance_auditor` | `accounts-payable`, `accounts-receivable`, `balance-sheet-analysis`, `bank-reconciliation`, `business-budgeting`, `business-credit-financing`, `cash-flow-management`, `cost-accounting`, `electronic-invoicing`, `financial-ratios`, `financial-statements-sme`, `income-statement-dre`, `internal-financial-controls`, `investment-appraisal`, `monthly-financial-close`, `payment-fraud-prevention`, `product-pricing-markup`, `tax-regime-planning`, `treasury-cash-investments`, `working-capital-cycle` |

## Colaboração entre departamentos · Cross-department collaboration

Arestas da seção Colaboração das skills que apontam para outro departamento. O grafo não tem ciclos.

| De → para | Colaborações |
|---|---:|
| Inteligência artificial e orquestração → Automação e produtividade | 1 |
| Inteligência artificial e orquestração → Backend e APIs | 1 |
| Inteligência artificial e orquestração → Cloud e infraestrutura | 1 |
| Inteligência artificial e orquestração → Análise de dados e pesquisa de mercado | 1 |
| Inteligência artificial e orquestração → Testes, qualidade e desempenho | 2 |
| Inteligência artificial e orquestração → Cibersegurança defensiva | 1 |
| Inteligência artificial e orquestração → Engenharia de software | 1 |
| Automação e produtividade → Inteligência artificial e orquestração | 1 |
| Automação e produtividade → Backend e APIs | 12 |
| Automação e produtividade → Cloud e infraestrutura | 3 |
| Automação e produtividade → Análise de dados e pesquisa de mercado | 3 |
| Automação e produtividade → Banco de dados | 1 |
| Automação e produtividade → Design e experiência do usuário | 1 |
| Automação e produtividade → Frontend e desenvolvimento web | 1 |
| Automação e produtividade → Testes, qualidade e desempenho | 1 |
| Automação e produtividade → Cibersegurança defensiva | 8 |
| Automação e produtividade → Engenharia de software | 5 |
| Backend e APIs → Cloud e infraestrutura | 2 |
| Backend e APIs → Banco de dados | 4 |
| Backend e APIs → Frontend e desenvolvimento web | 3 |
| Backend e APIs → Cibersegurança defensiva | 7 |
| Backend e APIs → Engenharia de software | 4 |
| Administração empresarial → Automação e produtividade | 2 |
| Administração empresarial → Cloud e infraestrutura | 1 |
| Administração empresarial → Análise de dados e pesquisa de mercado | 4 |
| Administração empresarial → Banco de dados | 1 |
| Administração empresarial → Gestão de projetos e publicação | 3 |
| Administração empresarial → Design e experiência do usuário | 3 |
| Administração empresarial → Marketing e produção de conteúdo | 4 |
| Administração empresarial → Cibersegurança defensiva | 2 |
| Administração empresarial → Engenharia de software | 1 |
| Cloud e infraestrutura → Backend e APIs | 6 |
| Cloud e infraestrutura → Banco de dados | 1 |
| Cloud e infraestrutura → Gestão de projetos e publicação | 2 |
| Cloud e infraestrutura → Cibersegurança defensiva | 9 |
| Cloud e infraestrutura → Engenharia de software | 2 |
| Comunicação e transmissão digital → Backend e APIs | 4 |
| Comunicação e transmissão digital → Cloud e infraestrutura | 2 |
| Comunicação e transmissão digital → Banco de dados | 3 |
| Comunicação e transmissão digital → Design e experiência do usuário | 2 |
| Comunicação e transmissão digital → Frontend e desenvolvimento web | 1 |
| Comunicação e transmissão digital → Desenvolvimento mobile | 1 |
| Comunicação e transmissão digital → Cibersegurança defensiva | 3 |
| Análise de dados e pesquisa de mercado → Inteligência artificial e orquestração | 1 |
| Análise de dados e pesquisa de mercado → Automação e produtividade | 1 |
| Análise de dados e pesquisa de mercado → Backend e APIs | 1 |
| Análise de dados e pesquisa de mercado → Comunicação e transmissão digital | 1 |
| Análise de dados e pesquisa de mercado → Banco de dados | 2 |
| Análise de dados e pesquisa de mercado → Design e experiência do usuário | 2 |
| Análise de dados e pesquisa de mercado → Marketing e produção de conteúdo | 3 |
| Análise de dados e pesquisa de mercado → Engenharia de software | 1 |
| Banco de dados → Inteligência artificial e orquestração | 1 |
| Banco de dados → Backend e APIs | 8 |
| Banco de dados → Frontend e desenvolvimento web | 2 |
| Banco de dados → Testes, qualidade e desempenho | 1 |
| Banco de dados → Cibersegurança defensiva | 1 |
| Banco de dados → Engenharia de software | 4 |
| Gestão de projetos e publicação → Backend e APIs | 1 |
| Gestão de projetos e publicação → Design e experiência do usuário | 1 |
| Gestão de projetos e publicação → Desenvolvimento mobile | 1 |
| Gestão de projetos e publicação → Testes, qualidade e desempenho | 5 |
| Gestão de projetos e publicação → Cibersegurança defensiva | 3 |
| Gestão de projetos e publicação → Engenharia de software | 3 |
| Design e experiência do usuário → Inteligência artificial e orquestração | 1 |
| Design e experiência do usuário → Backend e APIs | 1 |
| Design e experiência do usuário → Comunicação e transmissão digital | 1 |
| Design e experiência do usuário → Análise de dados e pesquisa de mercado | 2 |
| Design e experiência do usuário → Frontend e desenvolvimento web | 4 |
| Design e experiência do usuário → Gráficos 3D e animações | 2 |
| Design e experiência do usuário → Testes, qualidade e desempenho | 2 |
| Design e experiência do usuário → Cibersegurança defensiva | 1 |
| Educação → Backend e APIs | 1 |
| Educação → Banco de dados | 1 |
| Educação → Gestão de projetos e publicação | 1 |
| Educação → Design e experiência do usuário | 2 |
| Educação → Cibersegurança defensiva | 1 |
| Gestão financeira → Administração empresarial | 7 |
| Gestão financeira → Análise de dados e pesquisa de mercado | 2 |
| Gestão financeira → Cibersegurança defensiva | 1 |
| Frontend e desenvolvimento web → Backend e APIs | 4 |
| Frontend e desenvolvimento web → Cloud e infraestrutura | 3 |
| Frontend e desenvolvimento web → Banco de dados | 1 |
| Frontend e desenvolvimento web → Gestão de projetos e publicação | 1 |
| Frontend e desenvolvimento web → Design e experiência do usuário | 11 |
| Frontend e desenvolvimento web → Gráficos 3D e animações | 1 |
| Frontend e desenvolvimento web → Testes, qualidade e desempenho | 12 |
| Frontend e desenvolvimento web → Cibersegurança defensiva | 3 |
| Frontend e desenvolvimento web → Engenharia de software | 1 |
| Jogos e experiências interativas → Cloud e infraestrutura | 1 |
| Jogos e experiências interativas → Banco de dados | 2 |
| Jogos e experiências interativas → Design e experiência do usuário | 3 |
| Jogos e experiências interativas → Frontend e desenvolvimento web | 1 |
| Jogos e experiências interativas → Gráficos 3D e animações | 3 |
| Jogos e experiências interativas → Desenvolvimento mobile | 5 |
| Jogos e experiências interativas → Cibersegurança defensiva | 1 |
| Jogos e experiências interativas → Engenharia de software | 1 |
| Gráficos 3D e animações → Design e experiência do usuário | 6 |
| Gráficos 3D e animações → Testes, qualidade e desempenho | 1 |
| Marketing e produção de conteúdo → Backend e APIs | 1 |
| Marketing e produção de conteúdo → Análise de dados e pesquisa de mercado | 1 |
| Marketing e produção de conteúdo → Banco de dados | 1 |
| Marketing e produção de conteúdo → Design e experiência do usuário | 2 |
| Marketing e produção de conteúdo → Frontend e desenvolvimento web | 4 |
| Desenvolvimento mobile → Backend e APIs | 4 |
| Desenvolvimento mobile → Comunicação e transmissão digital | 1 |
| Desenvolvimento mobile → Banco de dados | 3 |
| Desenvolvimento mobile → Gestão de projetos e publicação | 1 |
| Desenvolvimento mobile → Design e experiência do usuário | 3 |
| Desenvolvimento mobile → Frontend e desenvolvimento web | 1 |
| Desenvolvimento mobile → Testes, qualidade e desempenho | 1 |
| Desenvolvimento mobile → Cibersegurança defensiva | 1 |
| Testes, qualidade e desempenho → Backend e APIs | 5 |
| Testes, qualidade e desempenho → Cloud e infraestrutura | 2 |
| Testes, qualidade e desempenho → Comunicação e transmissão digital | 3 |
| Testes, qualidade e desempenho → Banco de dados | 2 |
| Testes, qualidade e desempenho → Gestão de projetos e publicação | 1 |
| Testes, qualidade e desempenho → Design e experiência do usuário | 3 |
| Testes, qualidade e desempenho → Gráficos 3D e animações | 1 |
| Testes, qualidade e desempenho → Cibersegurança defensiva | 2 |
| Testes, qualidade e desempenho → Engenharia de software | 8 |
| Cibersegurança defensiva → Backend e APIs | 8 |
| Cibersegurança defensiva → Cloud e infraestrutura | 1 |
| Cibersegurança defensiva → Banco de dados | 4 |
| Cibersegurança defensiva → Gestão de projetos e publicação | 1 |
| Cibersegurança defensiva → Frontend e desenvolvimento web | 3 |
| Cibersegurança defensiva → Engenharia de software | 3 |
| Engenharia de software → Backend e APIs | 4 |
| Engenharia de software → Cloud e infraestrutura | 2 |
| Engenharia de software → Banco de dados | 2 |
| Engenharia de software → Gestão de projetos e publicação | 2 |
| Engenharia de software → Design e experiência do usuário | 1 |
| Engenharia de software → Testes, qualidade e desempenho | 6 |
| Engenharia de software → Cibersegurança defensiva | 1 |
