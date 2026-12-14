# Pesquisa de referências · Reference research

Fontes lidas em clones rasos, sem executar código, em 2026-12-13. Apenas técnicas e estruturas foram comparadas. Nenhum texto foi copiado. Cada fonte mantém sua licença.

Sources were read from shallow clones without running any code. Only techniques and structure were compared; no text was copied.

| Repositório | Revisão | Licença | Skills | O que foi observado |
|---|---|---|---:|---|
| [anthropics/skills](https://github.com/anthropics/skills) | `c82f95b` | por skill (LICENSE.txt) | 20 | árvores de decisão, reconhecimento antes da ação, arquivos de referência sob demanda |
| [cloudflare/skills](https://github.com/cloudflare/skills) | `a1a43d2` | Apache-2.0 | 25 | consultar a documentação atual em vez de memória, tabela de antipadrões, inspeção do projeto antes do comando |
| [firebase/agent-skills](https://github.com/firebase/agent-skills) | `2b37ae2` | Apache-2.0 | 15 | auditoria de regras com lista obrigatória e escala de severidade |
| [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) | `18e8440` | ver repositório | 9 | regras por prioridade, documento compilado separado do índice |
| [obra/superpowers](https://github.com/obra/superpowers) | `522986d` | MIT | 15 | "lei de ferro", sinais de alerta, verificação antes de declarar conclusão |
| [microsoft/skills](https://github.com/microsoft/skills) | `97ff865` | MIT | 216 | modos de criação e revisão, formato fixo de saída, checklist rápido |

Mediana de tamanho dessas 300 skills: 8.671 caracteres. A média das skills EloNext antes da revisão era 1.498. A meta adotada (até 6.500 por arquivo e núcleo carregado sob demanda) busca a profundidade das referências com menos contexto.

## Técnicas adotadas · Techniques adopted

1. Conferir a versão instalada e a documentação oficial antes de afirmar APIs (Cloudflare, Firebase).
2. Reconhecer o ambiente antes de agir e registrar a evidência do resultado (Anthropic, Superpowers).
3. Não declarar conclusão sem a saída do comando de verificação (Superpowers).
4. Antipadrões e sinais de alerta em forma de lista curta (Cloudflare, Superpowers).
5. Material extenso fora do núcleo, carregado sob demanda (especificação Agent Skills, Anthropic, Vercel).

## Comparação por skill · Per-skill comparison

As linhas abaixo são acrescentadas quando cada grupo é revisado. Uma skill só aparece aqui depois de comparada com uma referência equivalente lida nesta pesquisa.

| Skill EloNext | Referência lida | Técnica aproveitada | Diferença mantida |
|---|---|---|---|
| `cloudflare-engineering` | cloudflare/skills `workers-best-practices`, `wrangler` | inspecionar a versão do Wrangler e os tipos gerados antes de agir; streaming em vez de bufferizar; `waitUntil`; `nodejs_compat` só quando necessário | inclui custo, ambientes, rollback por versões e segurança em uma só página; sem arquivos de referência externos |
| `performance-engineering` | cloudflare/skills `web-perf` | quantificar impacto, ser específico e não recomendar mudança sem ganho | independente de MCP do navegador; exige linha de base com dispersão e dados de campo |
| `regression-testing` | obra/superpowers `test-driven-development` | o teste de regressão precisa falhar pelo motivo certo antes da correção | foco em impacto sobre consumidores, linha de base e `git bisect`, não no ciclo TDD completo |
| `frontend-engineering` | vercel-labs/agent-skills `react-best-practices` | regras por prioridade: eliminar cascatas de requisições e reduzir bundle antes de micro-otimizações | independente de framework; inclui corrida de respostas, foco e estado na URL |
| `visual-regression` | anthropics/skills `webapp-testing` | reconhecer a página estabilizada antes de agir ou capturar | referências versionadas, máscaras e limiar justificado |
| `accessibility-engineering` | vercel-labs/agent-skills `web-design-guidelines` | revisar contra uma fonte de regras atual, não de memória | usa WCAG 2.2 e ARIA APG como fonte; teste manual obrigatório além do automático |
| `premium-web-design` | anthropics/skills `frontend-design`; microsoft/skills `frontend-design-review` | plano de tokens antes do código, revisão do plano contra o briefing para eliminar escolhas padrão, crítica por capturas, ousadia concentrada em um elemento | lista própria de sinais de página genérica; piso de acessibilidade e direitos de imagem como critério de aprovação |
| `mobile-app-engineering` | vercel-labs/agent-skills `react-native-skills` | prioridade para virtualização de listas e animação só de transformação e opacidade | cobre também permissões, armazenamento seguro, deep links e requisitos de privacidade das lojas, para várias pilhas |

## Lote 6.0 · 1: Inteligência artificial e orquestração

Consultado em 2026-12-14, só leitura das páginas, sem executar código. Nenhum texto foi copiado; os exemplos das skills são originais. Fontes de redes sociais não foram usadas como prova técnica. Problemas reais priorizados: respostas sem base em RAG, JSON inválido quebrando sistemas, faturas de API sem explicação, agentes em laço, ferramentas chamadas com argumentos errados e memória que mistura usuários.

Consulted 2026-12-14, pages read only. No text copied; examples are original.

| Skill EloNext | Referência lida (data) | Técnica aproveitada | Diferença mantida |
|---|---|---|---|
| `rag-engineering` | Anthropic, *Contextual retrieval* (2026-12-14); arXiv 2510.13975 (classificação de erros de RAG) | contexto curto por pedaço, BM25 + embeddings, reranking de muitos candidatos | filtro de permissão e versão antes do ranking, gabarito com lote de validação e reindexação por hash |
| `llm-evaluation` | Anthropic, *Define success criteria / develop tests* (2026-12-14); OpenAI, *Evaluation best practices* | critérios específicos e mensuráveis, correção por código antes de juiz, muitos casos automáticos | calibração do juiz com concordância humana, repetições com intervalo de confiança e porta no CI |
| `prompt-engineering` | Anthropic, *Prompt engineering overview* (2026-12-14); OpenAI e Google, guias de prompt | critérios e testes antes de escrever; exemplos, tags, raciocínio; às vezes trocar de modelo resolve | regras sempre com o motivo, casos de teste versionados com o prompt |
| `model-routing` | RouteLLM, arXiv 2406.18665 (resumo lido em 2026-12-14); arXiv 2410.10347 | roteador entre modelo forte e fraco treinado com preferências, custo reduzido mais de 2× em benchmarks | regras por tarefa antes de classificador, verificador mais confiável que o modelo barato, fallback com limite de tentativas |
| `agent-memory` | OpenAI Cookbook, *Context personalization / long-term memory notes* (2026-12-14); Anthropic, *Memory tool* | escopo global × sessão, precedência (mensagem atual > sessão > global), consolidação com poda, não guardar dados pessoais nem texto com cara de instrução | proveniência e expiração por fato, filtro de escopo antes da busca, apagar inclusive cópias derivadas (LGPD) |
| `agent-tool-design` | Anthropic, *Writing tools for agents* (2026-12-14); especificação MCP 2026-07-28, *Tools* | consolidar ferramentas por tarefa, prefixos por domínio, respostas curtas com paginação, erros acionáveis, `isError` × erro de protocolo, `outputSchema` | separação leitura/escrita com idempotência e confirmação humana; versão nova para mudança incompatível |
| `llm-cost-control` | Anthropic, *Prompt caching* e *Batch processing* (2026-12-14); OpenAI, *Batch API* e *Prompt caching* | ordem do prefixo cacheado, campos de uso de cache gravado e lido, lote com prazo maior e preço menor | reconciliação com a fatura, orçamento por funcionalidade com degradação planejada e verificação de qualidade |
| `mlops-lifecycle` | Google Cloud, *MLOps: continuous delivery and automation pipelines* (2026-12-14); Google, *Rules of ML*; MLflow; scikit-learn, *Common pitfalls* | níveis 0/1/2, validação de dados e modelo, metadados para linhagem, gatilhos de retreino, vazamento | linha de base obrigatória, porta com segmentos críticos, PSI como exemplo executável |
| `structured-output` | OpenAI, *Structured outputs* (2026-12-14); Anthropic, *Structured outputs*; JSON Schema 2020-12 | `additionalProperties: false`, todos os campos em `required` com `null` permitido, recusa detectável, resposta incompleta | validação de negócio no servidor mesmo com modo estrito, uma nova tentativa e fila de revisão humana |
| `model-fine-tuning` | Hugging Face PEFT, *LoRA* (2026-12-14); OpenAI, *Supervised fine-tuning*; Google, *Gemini fine-tuning* | `r`, `lora_alpha`, `target_modules`, mescla do adaptador | provar a necessidade contra prompt e RAG, licença e direitos dos dados, divisão por hash sem vazamento |
| `llm-observability` | OpenTelemetry, repositório `semantic-conventions-genai` (2026-12-14) | atributos `gen_ai.*`, status Development, captura de mensagens opt-in, `error.type` estável | taxonomia de falhas própria, custo por span, amostragem de 100% dos erros |
| `agent-workflow-design` | Anthropic, *Building effective agents* (2026-12-14); Google Cloud, *Choose a design pattern for agentic AI*; OpenAI, *Agents* | começar simples, padrões de fluxo, agentes só quando os passos são imprevisíveis, limites de iteração | condições de parada por objetivo, passos, tempo e custo; estado salvo por etapa; medição contra a versão simples |

Licenças: páginas de documentação consultadas como referência, sem reprodução. Artigos do arXiv citados pelo identificador. Repositório de convenções do OpenTelemetry sob Apache-2.0.

## Lote 6.0 · 2: Engenharia de software

Consultado em 2026-12-14, só leitura das páginas, sem executar código. Nenhum texto foi copiado; os exemplos são originais. Problemas reais priorizados: refatoração que muda comportamento, reescrita total de legado que nunca termina, requisitos sem critério de aceite, decisões esquecidas, ciclos entre módulos, tempestade de novas tentativas, alertas que acordam sem impacto, dívida técnica sem prioridade, avisos de lint ignorados, `any` espalhado, erros engolidos, condições de corrida, CLIs que quebram scripts e APIs de biblioteca quebradas sem aviso.

Consulted 2026-12-14, pages read only. No text copied; examples are original.

| Skill EloNext | Referência lida (data) | Técnica aproveitada | Diferença mantida |
|---|---|---|---|
| `safe-refactoring` | refactoring.com, *Catalog*; Fowler, *ParallelChange* e *BranchByAbstraction*; Microsoft Learn, refatoração no Visual Studio (2026-12-14) | refatorações nomeadas, expandir-migrar-contrair, abstração intermediária | testes de caracterização antes do primeiro passo e um commit reversível por refatoração |
| `legacy-migration` | Fowler, *StranglerFigApplication*; Microsoft Learn, *Strangler Fig pattern* (2026-12-14) | fachada que roteia por fatia, substituição incremental | reconciliação de dados por fatia, critério de corte e retorno medido |
| `requirements-engineering` | ISO/IEC/IEEE 29148:2018 (página do padrão); Cucumber, *Gherkin reference*; Microsoft Learn, *Identify and rate flows* (2026-12-14) | características de bom requisito, Dado/Quando/Então, criticidade de fluxos | rastreabilidade requisito → teste e lista de perguntas abertas no próprio documento |
| `architecture-decision-records` | adr.github.io; Fowler, *ArchitectureDecisionRecord*; Microsoft Learn, *Architecture decision record* (2026-12-14) | contexto, decisão, consequências, status e substituição | gatilho objetivo para registrar e revisão na data marcada |
| `software-architecture` | c4model.com; Microsoft Learn, *Architecture styles*; Fowler, *MonolithFirst* e *MicroservicePremium* (2026-12-14) | visões C4, estilos com prós e contras, custo dos microsserviços | opção mínima contra alternativa com atributos de qualidade medidos |
| `modular-design` | import-linter; dependency-cruiser (MIT); ArchUnit (2026-12-14) | regras de dependência verificadas em teste | direção de dependência explícita, linha de base de violações sem crescimento |
| `distributed-systems-design` | AWS Builders' Library, *Timeouts, retries and backoff with jitter*; Microsoft Learn, *Circuit Breaker* e *Saga* (2026-12-14) | tempo limite, novas tentativas com jitter, disjuntor, compensação | orçamento de tentativas por camada e chave de idempotência obrigatória |
| `reliability-engineering` | Google SRE, *Service level objectives*, *Alerting on SLOs* e *Postmortem culture* (2026-12-14) | SLI, SLO, orçamento de erro, alerta por taxa de consumo (14,4), pós-incidente sem culpa | SLO ligado a fluxo crítico do usuário e política escrita do orçamento |
| `technical-debt-management` | Fowler, *TechnicalDebt* e *TechnicalDebtQuadrant* (2026-12-14) | juros da dívida, quadrante deliberada/imprudente | custo de atraso estimado com evidência e trava contra dívida nova |
| `domain-driven-design` | Fowler, *BoundedContext* e *DDD_Aggregate*; Microsoft Learn, *Domain analysis* (2026-12-14) | linguagem ubíqua, contextos, agregados como fronteira de consistência | testes nomeados em termos do domínio e mapa de contextos versionado |
| `static-analysis` | Semgrep docs; ESLint, *Configure*; Ruff; GitHub, *SARIF support for code scanning* (2026-12-14) | regras configuráveis, saída SARIF, alertas no PR | linha de base e porta só para achados novos; supressão com motivo |
| `type-system-adoption` | mypy, *Using mypy with an existing codebase*; TypeScript, *Migrating from JavaScript*; Python `typing` (2026-12-14) | adoção gradual, rigor por módulo | tipos primeiro nas fronteiras e contagem de erros que só pode cair |
| `error-handling-design` | RFC 9457 (Problem Details); Google AIP-193; Python, *Errors and exceptions* (2026-12-14) | formato de erro de API, códigos canônicos, exceções encadeadas | classificação esperado × inesperado e mensagem sem segredo |
| `concurrency-engineering` | Go, *Data race detector*; Clang, *ThreadSanitizer*; Python, `asyncio` tasks (2026-12-14) | detectores de corrida, cancelamento e tempo limite em tarefas | teste determinístico com barreira e repetição antes de declarar corrigido |
| `cli-tool-design` | clig.dev; no-color.org; Python `argparse` (2026-12-14) | ajuda, códigos de saída, stdout × stderr, `NO_COLOR` | saída legível por máquina estável e padrão seguro para ação destrutiva |
| `library-api-design` | semver.org; Keep a Changelog; API Extractor; Python `warnings` (2026-12-14) | versão maior para quebra, changelog, relatório de API, aviso de descontinuação | período de descontinuação com nota de migração e teste da API pública |

Licenças: páginas de documentação consultadas como referência, sem reprodução. dependency-cruiser sob MIT, citado sem uso de código. ISO 29148 consultada só na página pública do padrão; o texto do padrão é pago e não foi lido.

## Lote 6.0 · 3: Frontend e desenvolvimento web

Consultado em 2026-12-14, só leitura das páginas, sem executar código de terceiros. Nenhum texto foi copiado; os exemplos são originais. Problemas reais priorizados: botão voltar e links profundos quebrados em SPA, página em branco até o JavaScript carregar, erros de hidratação, CSS com `!important` em cascata, PWA que prende usuários em versão antiga, chave de API no bundle, datas e plurais errados por idioma, componentes que não enviam valor em formulário, sites que quebram no Safari, dados locais apagados pelo navegador, erros de produção sem pilha legível, envio de arquivos que recomeça do zero, tabelas que travam com milhares de linhas, terceiros carregados antes do consentimento e WebSocket em laço de reconexão.

Consulted 2026-12-14, pages read only. No text copied; examples are original.

| Skill EloNext | Referência lida (data) | Técnica aproveitada | Diferença mantida |
|---|---|---|---|
| `client-routing` | MDN, *History API* e *scrollRestoration*; MDN, *View Transition API* (2026-12-14) | `pushState`/`popstate`, restauração manual de rolagem, transições entre documentos | fallback do servidor, foco e título por rota, redirecionamento só interno |
| `rendering-strategies` | web.dev, *Rendering on the Web* (atualizado em 2026-01-05); React, *hydrateRoot*; MDN, *Cache-Control* (2026-12-14) | SSR, SSG, CSR, streaming, hidratação parcial; causas de diferença de hidratação | tabela por rota com cache, personalização e motivo; nunca cache público para resposta com sessão |
| `css-architecture` | MDN, *@layer* e *Specificity*; Stylelint (MIT) (2026-12-14) | ordem de camadas, estilo fora de camada vence, `:where()` com peso zero, terceiros em camada | medição antes e depois, `!important` só em camada de sobrescritas com motivo |
| `progressive-web-app` | web.dev, *Learn PWA* e *Update*; W3C, *Web Application Manifest* (Working Draft de 2026-12-04); MDN, *Service Worker API* | estado `waiting`, risco de `skipWaiting` automático, `clients.claim`, membros do manifest | aviso de nova versão antes de ativar e worker de remoção como reversão |
| `frontend-build-tooling` | Vite, *Env variables and modes* e *Building for production*; web.dev, *Baseline* (2026-12-14) | prefixo `VITE_` público, alvo Baseline por padrão, `base` para subdiretório | busca de chaves no `dist/` que bloqueia o deploy e orçamento de tamanho no CI |
| `web-internationalization` | MDN, *Intl*; W3C, *Structural markup and right-to-left text*; Google Search Central, *Localized versions* (2026-12-14) | `Intl.*`, `dir="auto"`, propriedades lógicas, `hreflang` recíproco com `x-default` | regra de plural do pt-BR (0 cai em `one`) conferida em Node e tratada com caso explícito |
| `web-components` | MDN, *Web Components*; web.dev, *More capable form controls*; WHATWG HTML, *custom elements* (2026-12-14) | `formAssociated`, `attachInternals`, `setFormValue`, `setValidity`, slots | teste em dois consumidores reais e versão semântica da API do componente |
| `browser-compatibility` | web.dev, *Baseline*; Browserslist (MIT); MDN, *@supports* (2026-12-14) | Newly e Widely available (30 meses), consultas `baseline widely available` | matriz em três níveis com dados próprios de uso e registro de exceções |
| `client-side-storage` | web.dev, *Storage for the web*; MDN, *Storage quotas and eviction criteria*; MDN, *IndexedDB* (2026-12-14) | cota, `QuotaExceededError`, best effort × persistente, despejo do Safari após 7 dias | banco separado por usuário, migração em cadeia e limpeza no logout |
| `frontend-observability` | GoogleChrome `web-vitals` (Apache-2.0); MDN, *unhandledrejection* e *sendBeacon* (2026-12-14) | `onLCP`, `onINP`, `onCLS`, envio no `visibilitychange` | limpeza de dados pessoais testada e alerta por taxa de erro por versão |
| `file-upload-ui` | MDN, *Using files from web applications*; tus 1.0 (MIT); OWASP, *File Upload Cheat Sheet* (2026-12-14) | `accept`, `multiple`, URLs de objeto revogadas, retomada por deslocamento, validação real no servidor | limites lidos de configuração única e área temporária para envios abandonados |
| `large-list-rendering` | web.dev, *content-visibility*; web.dev, *Virtualize long lists* (2019); WAI-ARIA APG, *Grid* (2026-12-14) | `content-visibility: auto`, janela com overscan, `aria-rowcount`/`aria-rowindex` | escolha pela tarefa do usuário e busca própria quando a virtualização esconde linhas |
| `third-party-scripts` | web.dev, *Efficiently load third-party JavaScript* (2019); Chrome for Developers, *Third-party facades*; MDN, *Subresource Integrity* (2026-12-14) | `async`/`defer`, `preconnect`, fachadas, `integrity` com `crossorigin` | inventário com dono e consentimento, CSP em modo de relato antes de bloquear |
| `realtime-web-ui` | MDN, *Using server-sent events* e *WebSocket API*; AWS Builders' Library, *Timeouts, retries and backoff with jitter* (2026-12-14) | reconexão nativa do SSE, limite de 6 conexões sem HTTP/2, WebSocket sem backpressure | número de sequência por canal, retomada pelo último id e pausa com a aba oculta |

Licenças: páginas de documentação consultadas como referência, sem reprodução. Browserslist, Stylelint e tus sob MIT; `web-vitals` sob Apache-2.0; citados sem uso de código. O manifest do W3C é rascunho de trabalho e pode mudar.

## Lote 6.0 · 4: Backend e APIs

Consultado em 2026-12-14, só leitura das páginas, sem executar código de terceiros. Nenhum texto foi copiado; os exemplos são originais. Problemas reais priorizados: consultas GraphQL que derrubam o servidor, protobuf alterado que quebra clientes, webhooks duplicados e forjados, eventos fora de ordem e lag crescente, cache com dado velho ou de outro cliente, troca de id na URL expondo dados (BOLA), atribuição em massa, cobrança dupla e pedido não liberado, e-mail no spam e descadastro ignorado, bucket público, logs sem correlação ou com dados pessoais, pool de conexões esgotado, importação que duplica e CSV que executa fórmulas, erros a cada deploy, conexões em tempo real entre instâncias, telas com muitas chamadas e chaves fixas entre serviços.

Consulted 2026-12-14, pages read only. No text copied; examples are original.

| Skill EloNext | Referência lida (data) | Técnica aproveitada | Diferença mantida |
|---|---|---|---|
| `graphql-api-design` | OWASP, *GraphQL Cheat Sheet*; GraphQL, *Pagination*; DataLoader (MIT) (2026-12-14) | limites de profundidade, custo e lote, introspecção desligada, conexões com cursor, lote por requisição | consultas persistidas para apps próprios e remoção de campo só com uso medido zero |
| `grpc-services` | Protocol Buffers, *proto3 language guide*; gRPC, *Deadlines*; Buf, *Breaking change detection* (2026-12-14) | `reserved` para números e nomes, compatibilidade de tipos, deadline sem padrão e propagação | `buf breaking` como porta do CI e `v2` em paralelo para mudança incompatível |
| `webhook-delivery` | Stripe, *Webhooks*; Standard Webhooks; OWASP, *SSRF Prevention* (2026-12-14) | corpo bruto, HMAC com timestamp e tolerância de 5 min, comparação em tempo constante, ordem não garantida, duplicatas por id, novas tentativas por dias | lados emissor e receptor no mesmo procedimento, com rotação de dois segredos e bloqueio de IPs internos |
| `event-streaming` | Apache Kafka, *Introduction*; Redis, *Pub/Sub*; CloudEvents (2026-12-14) | ordem por chave dentro da partição, retenção por tópico, Pub/Sub no máximo uma vez × Streams | offset confirmado após processar com registro de id e alerta por idade do evento |
| `server-caching` | AWS, *Caching best practices*; RFC 9111; Redis (2026-12-14) | cache-aside, write-through, TTL com aleatoriedade contra thundering herd | tenant na chave, invalidação após o commit, cache negativo e funcionamento com o cache fora do ar |
| `api-authorization` | OWASP API Security Top 10 2023, *API1 BOLA*; OWASP, *Authorization Cheat Sheet*; NIST SP 800-162 (2026-12-14) | checagem em toda função que usa id do cliente, negar por padrão, ABAC/ReBAC, testes de autorização | matriz de permissões como especificação dos testes parametrizados |
| `input-validation` | OWASP, *Input Validation* e *Mass Assignment*; JSON Schema (2026-12-14) | sintático e semântico, lista de permitidos, normalização antes de validar, DTO | mesmo esquema em rota, fila e importação e endurecimento gradual com registro |
| `payment-integration` | Stripe, *Idempotent requests* e *Webhooks*; PCI SSC (PCI DSS v4.0.1) (2026-12-14) | chave de idempotência (comparação de parâmetros, 24 h na API v1), confirmação por webhook, ordem não garantida | máquina de estados com transições válidas e conciliação diária; regras de Pix e boleto deixadas para a documentação do PSP e revisão profissional |
| `notification-delivery` | Gmail, *Email sender guidelines*; RFC 8058; RFC 9989 (DMARC, maio de 2026) (2026-12-14) | SPF, DKIM 2048, DMARC alinhado, descadastro em um clique, taxa de spam abaixo de 0,3% | catálogo de notificações com tipo e supressão automática por canal |
| `object-storage` | Amazon S3, *Presigned URLs*, *Block Public Access* e *Lifecycle* (2026-12-14) | URL pré-assinada como credencial de portador, validade limitada pela credencial, bloqueio público em quatro ajustes | chave gerada pelo sistema, conferência do objeto depois do envio e exclusão ligada ao dado de origem |
| `backend-observability` | OpenTelemetry, *Traces*; W3C *Trace Context* (Recomendação); OWASP, *Logging Cheat Sheet* (2026-12-14) | spans e propagação `traceparent`, lista de dados a excluir dos logs | rótulos de baixa cardinalidade e remoção de dados sensíveis na aplicação e no coletor |
| `backend-performance` | Brendan Gregg, *Flame Graphs*; HikariCP, *About Pool Sizing*; Grafana k6 (2026-12-14) | leitura pela largura, pool pequeno, limites de aprovação no teste de carga | carga só em ambiente autorizado e regressão de p95 no CI |
| `data-import-export` | OWASP, *CSV Injection*; RFC 4180; Python `csv` (2026-12-14) | caracteres perigosos (`=`, `+`, `-`, `@`, tab, CR, LF), apóstrofo e aspas | relatório por linha, prévia, upsert por chave natural e reversão por id da importação |
| `service-lifecycle` | Kubernetes, *Liveness, Readiness and Startup Probes*; Twelve-Factor, *Config* (2026-12-14) | sondas separadas, configuração por variáveis de ambiente | configuração validada na inicialização e encerramento com atraso para o balanceador |
| `realtime-backend` | RFC 6455; OWASP, *WebSocket Security*; Redis, *Pub/Sub* (2026-12-14) | checagem de Origin, autenticação na primeira mensagem, limites de tamanho e taxa, Pub/Sub no máximo uma vez | histórico curto por canal para retomada e fila limitada por conexão |
| `backend-for-frontend` | Microsoft Learn, *Backends for Frontends*; RFC 10017 (BCP 212, OAuth para apps no navegador); Sam Newman, *BFF* (2026-12-14) | quando usar e quando não, dono da equipe do cliente, tokens no servidor com cookie | resposta parcial com tempo limite por serviço e nenhuma regra de negócio no BFF |
| `service-authentication` | RFC 9700; RFC 8705; SPIFFE (2026-12-14) | tokens com público restrito, vinculados ao remetente por mTLS ou DPoP, SVIDs de curta duração | inventário de credenciais de máquina e asserção de cliente sem segredo compartilhado |

Licenças: páginas de documentação consultadas como referência, sem reprodução. DataLoader sob MIT, citado sem uso de código. RFC 7489 (DMARC) foi substituída pela RFC 9989 em 2026; a skill cita a nova.

## Lote 6.0 · 5: Banco de dados

Consultado em 2026-12-14, só leitura das páginas, sem executar código de terceiros. Nenhum texto foi copiado; os exemplos são originais. Problemas reais priorizados: consulta lenta sem saber por quê, tabelas inchadas e risco de wraparound, backup nunca restaurado, réplica atrasada e failover sem fencing, tabelas de eventos enormes, banco que não escala, aplicação como superusuário, upgrade de versão maior, documentos que crescem sem limite, Redis que perde dados, busca que não entende acentos, busca vetorial com filtro que devolve pouco, séries temporais sem retenção, `database is locked` no SQLite, N+1 no ORM, exclusão de dados pessoais, escrita dupla em banco e fila, testes com mock do banco e deadlocks.

Consulted 2026-12-14, pages read only. No text copied; examples are original.

| Skill EloNext | Referência lida (data) | Técnica aproveitada | Diferença mantida |
|---|---|---|---|
| `sql-query-tuning` | PostgreSQL, *Using EXPLAIN* e *pg_stat_statements*; MySQL, *Slow Query Log* (2026-12-14) | ANALYZE executa a consulta, BUFFERS, estimativa × real | priorizar pelo tempo total e paginação por chave no lugar de OFFSET |
| `postgres-maintenance` | PostgreSQL, *Routine Vacuuming*, *Automatic Vacuuming*, *REINDEX* (2026-12-14) | autovacuum por tabela, congelamento contra wraparound, REINDEX CONCURRENTLY | diagnóstico começa por transações longas e slots parados |
| `backup-and-recovery` | PostgreSQL, *Continuous Archiving and PITR*, *pg_basebackup*, *Backup and Restore* (2026-12-14) | arquivamento do WAL, `recovery_target_time` | restaurar ao lado e copiar só o perdido; ensaio cronometrado contra o RTO |
| `replication-failover` | PostgreSQL, *High Availability* e *Synchronous Replication*; Patroni (MIT) (2026-12-14) | modos síncrono e assíncrono, `pg_stat_replication` | read-your-writes pela posição do WAL e fencing antes de promover |
| `table-partitioning` | PostgreSQL, *Table Partitioning* e *ALTER TABLE* (2026-12-14) | range, list, hash, default, pruning, DETACH CONCURRENTLY | alerta na partição default e migração com a tabela antiga preservada |
| `database-sharding` | Citus (documentação); Vitess, *Sharding* (2026-12-14) | chave de distribuição, tabelas de referência, resharding | provar antes que alternativas não bastam e roteador central único |
| `database-security` | PostgreSQL, *Row Security Policies* e *Database Roles*; OWASP, *Database Security Cheat Sheet* (2026-12-14) | FORCE ROW LEVEL SECURITY, dono e BYPASSRLS ignoram políticas, TLS e menor privilégio | `SET LOCAL` do tenant com pool de conexões |
| `database-upgrade` | PostgreSQL, *pg_upgrade* e notas da versão 18; MySQL, *Upgrading MySQL* (2026-12-14) | `--check`, `--link`; PG 18 preserva estatísticas do otimizador, exceto as estendidas | ensaio completo cronometrado e plano de volta antes de começar |
| `document-database-modeling` | MongoDB, *Data Modeling* e *Schema Validation*; OWASP, *Injection Prevention* (2026-12-14) | embutir × referenciar, limite de 16 MB, `$jsonSchema` | campo de versão do esquema e migração gradual |
| `redis-data-structures` | Redis, *Data types*, *Persistence*, *Key eviction* (2026-12-14) | sorted sets, RDB × AOF, políticas de remoção | instâncias separadas para dados e cache e conferência da licença da versão |
| `full-text-search` | PostgreSQL, *Full Text Search*, *unaccent*, *pg_trgm*; OpenSearch (2026-12-14) | tsvector com pesos, GIN, websearch_to_tsquery | conjunto de buscas rotuladas antes de mudar e filtro de permissão na consulta |
| `vector-search` | pgvector README (licença PostgreSQL); anúncio do pgvector 0.8.0; PostgreSQL, *Index Types* (2026-12-14) | HNSW × IVFFlat, `hnsw.ef_search`, iterative index scans contra overfiltering | gabarito de recall por busca exata e versão do modelo em cada vetor |
| `time-series-data` | PostgreSQL, *BRIN Indexes* e *Date/Time Types*; TimescaleDB (2026-12-14) | BRIN para inserção em ordem, timestamptz | resumo recalculado pela janela de dados atrasados |
| `embedded-sqlite` | SQLite, *WAL*, *PRAGMA*, *STRICT tables*, *Appropriate uses* (2026-12-14) | WAL, `busy_timeout`, `foreign_keys` desligado por padrão, `user_version` | migrações testadas a partir de cada versão publicada do app |
| `orm-data-access` | Django, *Database access optimization*; SQLAlchemy, *Relationship Loading*; OWASP, *Query Parameterization* (2026-12-14) | select_related, prefetch_related, selectinload, `lazy="raise"` | limite de consultas por requisição como teste |
| `personal-data-retention` | Lei 13.709/2018 (LGPD), texto compilado (arts. 5, 12, 13, 15, 16, 18); ANPD; OWASP, *User Privacy Protection* (2026-12-14) | término do tratamento e eliminação com exceções, anonimização × pseudonimização | prazos só com revisão jurídica, inventário de cópias e reaplicação de exclusões após restaurar |
| `change-data-capture` | Debezium, *Outbox Event Router* (Apache 2.0); PostgreSQL, *Logical Replication*; Microservices.io, *Transactional outbox* (2026-12-14) | outbox na mesma transação, CDC pelo log | alerta e limite de WAL retido por slot |
| `database-testing` | Testcontainers, *Getting started* (MIT); PostgreSQL, *Non-Durable Settings*; Django, *Testing tools* (2026-12-14) | banco real em contêiner, configurações não duráveis só em teste | migrações testadas com dados representativos e testes de concorrência |
| `locking-and-deadlocks` | PostgreSQL, *Explicit Locking*, *SELECT* e *Client Connection Defaults* (2026-12-14) | níveis de lock, FOR UPDATE SKIP LOCKED, lock_timeout | ordem fixa de bloqueio documentada e migração que desiste em vez de travar |

Licenças: documentação consultada como referência, sem reprodução. Patroni (MIT), pgvector (licença PostgreSQL), Debezium (Apache 2.0) e Testcontainers (MIT) citados sem uso de código. A licença do Redis mudou entre versões; a skill manda conferir a da versão usada. A skill de dados pessoais não é parecer jurídico e exige revisão humana.

## Lote 6.0 · 6: Design e experiência do usuário

Consultado em 2026-12-14. Páginas da Nielsen Norman Group e do W3C foram localizadas por busca e citadas por título e endereço; o ambiente do agente não abre esses hosts diretamente, então nenhum texto foi copiado e os fatos usados são os amplamente documentados (10 heurísticas, escala de severidade 0 a 4, cerca de cinco participantes por rodada, critérios WCAG 2.2). Problemas reais priorizados: construir sem entender o problema, telas que ninguém testou, menus com termos internos, textos confusos, discussão de cores antes do fluxo, gráficos que enganam, formulários que travam, ícones sem nome acessível, entrega com estados faltando e revisões sem critério.

Consulted 2026-12-14. NN/g and W3C pages were located by search and cited by title and URL; no text copied.

| Skill EloNext | Referência (data) | Técnica aproveitada | Diferença mantida |
|---|---|---|---|
| `user-interviews` | NN/g, *User Interviews 101*; GOV.UK Service Manual, *Using in-depth interviews*; ANPD (2026-12-14) | perguntas sobre comportamento passado, sem perguntas indutoras | perguntas de pesquisa ligadas a uma decisão e achado só com duas ou mais evidências |
| `usability-testing` | NN/g, *Usability Testing 101* e *Why You Only Need to Test with 5 Users*; GOV.UK, *Using moderated usability testing* (2026-12-14) | cenários sem as palavras da interface, pensar em voz alta, rodadas pequenas | severidade por frequência, impacto e persistência e reteste obrigatório dos graves |
| `information-architecture` | NN/g, *Card Sorting* e *Tree Testing*; W3C WCAG 2.4.5 *Multiple Ways* (2026-12-14) | card sorting aberto e fechado, tree testing antes do visual | vocabulário tirado das buscas internas e do atendimento |
| `ux-writing` | GOV.UK, *Writing for GOV.UK*; NN/g, *Error-Message Guidelines*; Material Design 3, *UX writing best practices* (2026-12-14) | linguagem simples, botões com verbo, mensagem de erro com o que fazer | glossário com termos proibidos e textos fora do código |
| `wireframing-prototyping` | NN/g, *Low Fidelity vs. High Fidelity*; Figma, *Guide to prototyping*; GOV.UK Service Manual, *Design* (2026-12-14) | fidelidade pela pergunta | todos os estados por tela e alternativas que mudam uma decisão por vez |
| `data-visualization-design` | W3C WAI, *Complex Images*; WCAG 1.4.11 e 1.4.1; NN/g, *Choosing Chart Types* (2026-12-14) | tipo de gráfico pelo contexto, contraste 3:1, cor não é único sinal | título com a conclusão e tabela equivalente |
| `form-design` | WCAG 1.3.5 *Identify Input Purpose*; GOV.UK Design System, *Error summary*; W3C WAI, *Forms Tutorial*; HTML Standard, *autofill* (2026-12-14) | autocomplete, resumo de erros com foco, rótulos | formatos brasileiros tolerantes (CPF, CEP, telefone) sem máscara rígida |
| `iconography` | WCAG 2.5.8 e 1.4.11; Material Design 3, *Icons*; NN/g, *Usability Testing of Icons* (2026-12-14) | alvo mínimo de 24 px, contraste 3:1, grade de ícones | um significado por ícone e SVG de usuário tratado como não confiável |
| `design-handoff` | Figma, *Guide to Dev Mode*; Design Tokens Community Group, *Format*; W3C WAI, *Designing for Web Accessibility* (2026-12-14) | especificação por tokens, anotações de acessibilidade | status por tela, critérios de aceite e design QA por severidade |
| `heuristic-evaluation` | NN/g, *10 Usability Heuristics*, *How to Conduct a Heuristic Evaluation*, *Severity Ratings* (2026-12-14) | 10 heurísticas, avaliadores independentes, severidade 0 a 4 | achados marcados para confirmação com usuários |

Licenças: documentação e artigos consultados como referência, sem reprodução de texto ou imagens.

## Lote 6.0 · 7: Gráficos 3D e animações

Consultado em 2026-12-14. Especificações da Khronos, W3C e WHATWG e documentação do three.js, MDN e web.dev, citadas por título e endereço, sem cópia de texto ou código. Problemas reais priorizados: modelos pesados demais para celular, cores e materiais errados, personagens com transições bruscas, animações que travam a rolagem, efeitos caros sem medição, canvas borrado, interação 3D sem teclado e experiências imersivas que causam desconforto.

Consulted 2026-12-14. Khronos, W3C and WHATWG specifications plus three.js, MDN and web.dev documentation, cited by title and URL; no text or code copied.

| Skill EloNext | Referência (data) | Técnica aproveitada | Diferença mantida |
|---|---|---|---|
| `asset-pipeline-3d` | Khronos, *glTF 2.0 Specification*, *KTX*, *glTF-Validator*; glTF Transform, *CLI* (2026-12-14) | glTF ou GLB validado, texturas KTX2, compressão de malha | orçamento por perfil de dispositivo e licença registrada por asset |
| `pbr-materials` | Khronos, *glTF 2.0, Materials*; three.js, *Color management* e *MeshStandardMaterial* (2026-12-14) | metal e rugosidade, espaço de cor por mapa, tone mapping | comparação com referência sob a mesma iluminação e custo por material |
| `skeletal-animation` | three.js, *AnimationMixer* e *AnimationAction*; Khronos, *glTF 2.0, Skins* (2026-12-14) | clips, ações, crossfade e pesos | máquina de estados explícita e limite de ossos por dispositivo |
| `svg-animation` | W3C, *SVG 2*; MDN, *stroke-dashoffset* e *Web Animations API* (2026-12-14) | desenho de traço, Web Animations API | escolha da técnica pelo caso e nome acessível para o desenho |
| `lottie-animation` | Lottie Animation Community, *Lottie Specification*; dotLottie; W3C, WCAG 2.2.2 *Pause, Stop, Hide* (2026-12-14) | formato aberto e versão compactada, controle de pausa | decisão entre Lottie, vídeo e CSS com orçamento de tamanho |
| `canvas-2d-graphics` | WHATWG, *HTML Standard, canvas*; MDN, *Optimizing canvas* e *OffscreenCanvas* (2026-12-14) | devicePixelRatio, camadas, OffscreenCanvas | desenho só quando algo muda e alternativa acessível obrigatória |
| `css-animation` | W3C, *CSS View Transitions Level 1*; MDN, *@starting-style*; web.dev, *Animations guide* (2026-12-14) | transform e opacity, View Transitions, animação de entrada | duração e easing por tokens e versão com movimento reduzido |
| `postprocessing-effects` | three.js, *Post-processing* e *EffectComposer*; pmndrs, *postprocessing* (2026-12-14) | ordem de passes, bloom seletivo, saída em sRGB | custo por efeito medido e desligamento por perfil |
| `procedural-graphics` | three.js, *InstancedMesh*; MDN, *Web Workers API*; W3C, *WebGPU* (2026-12-14) | instâncias, geração fora da thread principal | semente registrada para reproduzir cada resultado |
| `particle-systems` | three.js, *Points* e *InstancedMesh*; W3C, *WebGPU* (2026-12-14) | Points, instâncias, atualização na GPU | orçamento de partículas por dispositivo e pool sem alocação por quadro |
| `interaction-3d` | three.js, *Raycaster* e *OrbitControls*; W3C, *Pointer Events Level 3*; WCAG 2.1.1 *Keyboard* (2026-12-14) | seleção por raio, controles de câmera, eventos de ponteiro | equivalente por teclado e lista fora do canvas |
| `webxr-experiences` | W3C, *WebXR Device API* e *WebXR Hit Test*; three.js, *WebXRManager*; MDN, *WebXR Device API* (2026-12-14) | detecção de suporte, sessão por gesto, hit test | regras de conforto e versão 2D completa |
| `motion-design` | Material Design 3, *Motion*; W3C, WCAG 2.3.3 *Animation from Interactions*; NN/g, *The Role of Animation and Motion in UX* (2026-12-14) | propósito do movimento, tokens de duração e easing | critérios de aceite comuns a design e engenharia |

Licenças: especificações e documentação consultadas como referência, sem reprodução de texto, imagens ou código.

## Lote 6.0 · 8: Desenvolvimento mobile

Consultado em 2026-12-14. Documentação oficial do Android Developers, Apple Developer, Play Console Help, Firebase, Flutter, React Native e Capacitor. As páginas do Android e da Apple foram abertas diretamente; as do Flutter, React Native, Capacitor, Firebase e Play Console Help foram localizadas por busca, porque o ambiente do agente não abre esses hosts. Tudo é citado por título e endereço, sem cópia de texto. Problemas reais priorizados: app que perde dados em segundo plano, listas lentas, site levado à loja com falhas, push que não chega, links que não abrem o app, dados duplicados ao sincronizar, rejeição na loja, ANR, leitores de tela, permissões demais, testes instáveis, falhas ilegíveis, compras não liberadas e tokens em texto puro.

Consulted 2026-12-14. Official Android, Apple, Play Console, Firebase, Flutter, React Native and Capacitor documentation, cited by title and URL; no text copied.

| Skill EloNext | Referência (data) | Técnica aproveitada | Diferença mantida |
|---|---|---|---|
| `ios-app-engineering` | Apple Developer, *scenePhase*, *Restoring your app's state with SwiftUI*, *Managing your app's life cycle*, *TestFlight* (2026-12-14) | salvar ao entrar em background, restauração de estado | reprodução obrigatória em aparelho real e teste contra a volta do problema |
| `flutter-engineering` | Flutter, *Performance best practices*, *Approaches to state management*, *Platform channels*, *Performance profiling* (2026-12-14) | widgets const, medição em profile, method channel | atualização de pacotes em passos com changelog lido |
| `react-native-engineering` | React Native, *Performance Overview*, *Optimizing FlatList Configuration*, *New Architecture is here* (2026-12-14) | configuração da FlatList, medição em release, nova arquitetura | compatibilidade de cada biblioteca conferida antes de atualizar |
| `capacitor-hybrid-apps` | Android Developers, *Trusted Web Activities*, *Verify Android App Links*; Capacitor, *Configuration*, *Android Plugin Guide* (2026-12-14) | assetlinks, cap sync, allowNavigation | critério explícito para escolher TWA ou Capacitor |
| `mobile-push-notifications` | Android Developers, *Notification runtime permission*, *Notification channels*; Firebase, *FCM registration management*; Apple, *Registering your app with APNs* (2026-12-14) | permissão no contexto, renovação de token, canais | teste nos três estados do app e nada sensível no texto |
| `mobile-deep-links` | Android Developers, *App Links*, *Verify Android App Links*; Apple, *Supporting universal links*, *Supporting associated domains* (2026-12-14) | links verificados, arquivos de associação | parâmetros tratados como entrada externa e ação nunca executada só pelo link |
| `mobile-offline-sync` | Android Developers, *Build an offline-first app*, *Room*; Apple, *Managing model data in your app* (2026-12-14) | banco local como fonte, envio em segundo plano | fila com id do aparelho para envio idempotente e regra de conflito por entidade |
| `app-store-release` | Play Console Help, *Staged rollouts*, *Prepare and roll out a release*; Apple, *App Review Guidelines*, *TestFlight* (2026-12-14) | faixas de teste, lançamento gradual | critérios numéricos de avanço e pausa definidos antes |
| `mobile-performance` | Android Developers, *App startup time*, *ANRs*, *Baseline Profiles*; Apple, *Reducing your app's launch time* (2026-12-14) | Macrobenchmark, Perfetto, Instruments | aparelho de entrada como referência e orçamento com teste |
| `mobile-accessibility` | Android Developers, *Make apps more accessible*; Apple, *Accessibility*, *Scaling fonts automatically* (2026-12-14) | rótulos, alvos de toque, fonte do sistema | teste por pessoa com leitor de tela nos fluxos principais |
| `mobile-privacy-permissions` | Play Console Help, *Data safety section*; Apple, *Privacy manifest files*, *App Tracking Transparency*; Android Developers, *Request runtime permissions* (2026-12-14) | permissão no uso, formulários das lojas, privacy manifest | inventário único que alimenta os formulários e base legal com revisão humana |
| `mobile-testing` | Android Developers, *Espresso*, *Testing your Compose layout*, *Instrumented tests*; Apple, *XCUIApplication* (2026-12-14) | testes de interface com seletores estáveis | matriz de aparelhos tirada dos dados reais e quarentena registrada |
| `mobile-crash-monitoring` | Android Developers, *Android vitals*; Firebase, *Readable crash reports* (Android e Apple); Apple, *Diagnosing issues using crash reports* (2026-12-14) | mapping e dSYM, taxa sem falhas | prioridade por usuários afetados e breadcrumbs sem dados pessoais |
| `in-app-purchases` | Android Developers, *Integrate the Google Play Billing Library*, *Fight fraud and abuse*; Apple, *StoreKit*, *In-App Purchase* (2026-12-14) | verificação no servidor, acknowledge, restaurar | direito de acesso no servidor ligado à transação de origem |
| `mobile-secure-storage` | Android Developers, *Android Keystore system*, *Biometric authentication*; Apple, *Keychain services*, *Local Authentication* (2026-12-14) | Keystore, Keychain, biometria ligada a chave | limpeza total ao sair e servidor como defesa final |

Licenças: documentação consultada como referência, sem reprodução de texto, imagens ou código. Decisões de privacidade e base legal exigem revisão humana.

## Lote 6.0 · 9: Cibersegurança defensiva

Consultado em 2026-12-14. OWASP Cheat Sheet Series, NIST, FIRST, CISA, SLSA, Sigstore, ZAP, W3C, MDN, web.dev, GitHub Docs, RFC Editor e ANPD, localizados por busca porque o ambiente do agente não abre esses hosts diretamente, e citados por título e endereço sem cópia de texto. O conteúdo é só defensivo: nenhuma skill ensina a atacar sistemas de terceiros. Decisões legais (notificação à ANPD, porto seguro, aceite de risco) ficam com pessoas responsáveis. Problemas reais priorizados: segredos no repositório, alertas sem prioridade, incidentes sem roteiro, invasões não detectadas, CSP que quebra o site, XSS, injeção, SSRF, CSRF, artefatos sem origem, criptografia mal usada, robôs no login, upload malicioso, relatos de pesquisadores perdidos e testes de segurança que viram ruído.

Consulted 2026-12-14. Defensive-only content from OWASP, NIST, FIRST, CISA, SLSA, Sigstore, ZAP, W3C, MDN, web.dev, GitHub Docs, RFC Editor and ANPD, cited by title and URL; no text copied.

| Skill EloNext | Referência (data) | Técnica aproveitada | Diferença mantida |
|---|---|---|---|
| `threat-modeling` | OWASP Cheat Sheets *Threat Modeling*, *Abuse Case*, *Secure Product Design* (2026-12-14) | quatro perguntas, STRIDE, diagrama de fluxo de dados | cada ameaça com teste e risco residual aceito por pessoa responsável |
| `secrets-management` | OWASP *Secrets Management*; GitHub Docs *Push protection*, *Secret scanning* (2026-12-14) | cofre, rotação, varredura com bloqueio no push | revogar antes de limpar o histórico |
| `vulnerability-management` | FIRST *CVSS v4.0 User Guide*, *EPSS FAQ*; CISA *KEV Catalog* (2026-12-14) | CVSS para gravidade, EPSS e KEV para urgência | alcance comprovado e exceções com data de revisão |
| `incident-response` | NIST *SP 800-61 Rev. 3* (notícia da revisão) e *CSRC Incident Response*; ANPD *Regulamento de Comunicação de Incidente de Segurança* (2026-12-14) | contenção, erradicação, recuperação e lições | decisão sobre comunicar a ANPD com encarregado e jurídico; o agente só reúne fatos |
| `security-logging-detection` | OWASP *Logging*, *Logging Vocabulary*; NIST *CSRC Incident Response* (2026-12-14) | eventos obrigatórios, formato estruturado | alertas testados com evento simulado e responsável |
| `browser-security-headers` | OWASP *Content Security Policy*, *HTTP Headers*; MDN *CSP* (2026-12-14) | CSP com nonce, report-only, HSTS | HSTS preload só depois de validar subdomínios |
| `xss-prevention` | OWASP *Cross Site Scripting Prevention*, *DOM based XSS Prevention*; MDN *Trusted Types API* (2026-12-14) | codificação por contexto, sanitização, Trusted Types | exceções ao escape automático listadas e justificadas |
| `injection-prevention` | OWASP *SQL Injection Prevention*, *Injection Prevention*, *Input Validation* (2026-12-14) | consulta parametrizada, sem shell | lista de permitidos para colunas e ordenação |
| `ssrf-prevention` | OWASP *Server Side Request Forgery Prevention*, *Webhook Security*, *Secure Cloud Architecture* (2026-12-14) | checagem do IP resolvido, bloqueio de metadados | conexão no IP verificado contra DNS rebinding |
| `csrf-protection` | OWASP *Cross-Site Request Forgery Prevention*; W3C *Fetch Metadata Request Headers*; web.dev *Fetch Metadata* (2026-12-14) | SameSite, token, Origin e Sec-Fetch-Site | teste a partir de outra origem obrigatório |
| `supply-chain-security` | SLSA *Security levels*; Sigstore *Signing overview*; GitHub Docs *Artifact attestations*; OWASP *CI CD Security* (2026-12-14) | proveniência, assinatura, ações por SHA | verificação antes de implantar, não só assinatura |
| `cryptography-practices` | OWASP *Cryptographic Storage*, *Key Management*, *Transport Layer Security* (2026-12-14) | AEAD, Argon2id, KMS e TLS atual | algoritmos e parâmetros registrados para migração |
| `abuse-rate-limiting` | OWASP *Bot Management and Anti-Automation*, *Business Logic Security*; RFC 6585 (429) (2026-12-14) | limites por várias chaves, 429 com Retry-After | modo de observação antes de bloquear e métricas de falso positivo |
| `secure-file-upload` | OWASP *File Upload*, *Server Side Document and Media Rendering*, *HTTP Headers* (2026-12-14) | tipo pelo conteúdo, armazenamento privado, varredura | SVG tratado como código e imagens reprocessadas |
| `vulnerability-disclosure` | OWASP *Vulnerability Disclosure*; RFC 9116; GitHub Docs *Private vulnerability reporting* (2026-12-14) | política, security.txt, relato privado | porto seguro escrito pelo jurídico, não improvisado |
| `security-testing-pipeline` | ZAP *Baseline Scan*; OWASP *CI CD Security*; GitHub Docs *Secret scanning* (2026-12-14) | SAST, DAST, linha de base | bloqueio só para achados novos e graves, sem desligar regras |

Licenças: documentação consultada como referência (OWASP sob CC BY-SA, citada sem reprodução), sem cópia de texto ou código.

## Lote 6.0 · 10: Cloud e infraestrutura

Consultado em 2026-12-14. Documentação oficial de Docker, Kubernetes, HashiCorp, OpenTofu, AWS, Google Cloud, Microsoft Learn, Let's Encrypt, Argo CD, OpenGitOps, Ubuntu, GitHub e Twelve-Factor, localizada por busca e citada por título e endereço, sem cópia de texto. O conteúdo é neutro entre provedores, com exemplos de um provedor quando necessário. Gastos e contratos ficam com pessoas responsáveis. Problemas reais priorizados: imagens enormes e rodando como root, pods reiniciando, infraestrutura criada no console, permissões de administrador, bancos expostos, funções lentas ou duplicadas, falta de plano para desastre, certificados expirados, quedas em picos, staging diferente da produção, servidores sem atualização, versões desconhecidas no cluster, erros 502 no deploy e migrações sem corte ensaiado.

Consulted 2026-12-14. Official cloud documentation cited by title and URL; no text copied.

| Skill EloNext | Referência (data) | Técnica aproveitada | Diferença mantida |
|---|---|---|---|
| `docker-containers` | Docker Docs, *Building best practices*, *Multi-stage builds*, *Docker Hardened Images* (2026-12-14) | multi-stage, base mínima, usuário não root | base fixada por digest e varredura no CI |
| `kubernetes-workloads` | Kubernetes, *Probes* (conceito e tarefa), *Pod Lifecycle* (2026-12-14) | probes, rolling update, encerramento gracioso | liveness nunca depende do banco; requests pelo uso medido |
| `infrastructure-as-code` | HashiCorp, *State remote storage*, *terraform plan*, *Backend s3*; OpenTofu, *Documentation* (2026-12-14) | estado remoto com bloqueio, plan revisado | proteção contra destruição e drift verificado |
| `cloud-iam-least-privilege` | AWS IAM, *Prepare for least-privilege permissions*, *Policies and permissions*; Google Cloud, *Use IAM securely* (2026-12-14) | menor privilégio, credenciais temporárias | revisão de acesso com dados de uso |
| `cloud-networking` | Google Cloud, *Best practices for VPC design*, *VPC firewall rules*, *Use VPC firewall rules* (2026-12-14) | sub-redes privadas, regras por origem | testes de conexão permitida e negada |
| `serverless-functions` | AWS Lambda, *Best practices*, *Idempotency*; Google Cloud Run, *Security design overview* (2026-12-14) | inicialização fora do handler, idempotência | concorrência limitada para proteger o banco |
| `disaster-recovery-planning` | AWS Well-Architected, *REL13-BP01*, *REL13-BP02*, *REL09-BP04* (2026-12-14) | RTO, RPO, estratégias de recuperação, testes | cópias em outra conta e exercício com tempo medido |
| `dns-tls-certificates` | Let's Encrypt, *Integration Guide*, *CAA*, *Decreasing Certificate Lifetimes* (2026-12-14) | ACME com renovação automática, CAA | TTL planejado e remoção de registros órfãos |
| `autoscaling-capacity` | Kubernetes, *Horizontal Pod Autoscaling*, *Autoscaling Workloads*; AWS Well-Architected, *Failure management* (2026-12-14) | escalonamento horizontal por métrica | capacidade por réplica medida e dependências que não escalam |
| `environment-management` | Azure Well-Architected, *Operational Excellence checklist*; Twelve-Factor, *Dev/prod parity*; GitHub Docs, *Deployment environments* (2026-12-14) | paridade, ambientes separados | previews efêmeros e nada de dados reais fora da produção |
| `linux-server-operations` | Ubuntu Server, *Security suggestions*, *Security updates*, *Server documentation* (2026-12-14) | SSH por chave, atualizações automáticas | serviços systemd sem root e monitoramento de disco |
| `gitops-deployments` | Argo CD, *Documentation*, *Declarative Setup*; OpenGitOps, *Principles* (2026-12-14) | estado declarativo, sincronização, drift | promoção por commit e reversão por revert |
| `load-balancing` | AWS ELB, *Health checks*, *Target group attributes*, *Register targets* (2026-12-14) | health check, drenagem, timeouts | timeouts coerentes entre balanceador e aplicação |
| `cloud-migration-planning` | AWS Prescriptive Guidance, *Migration strategies*, *Portfolio discovery*, *Migration pattern validation* (2026-12-14) | estratégias por aplicação, ondas | corte ensaiado com critério de volta e desligamento com prazo |

Licenças: documentação consultada como referência, sem reprodução de texto ou código.

## Lote 6.0 · 11: Comunicação e transmissão digital

Consultado em 2026-12-14. Especificações e documentação oficiais do IETF, W3C, MDN, Apple, FFmpeg, LiveKit, mediasoup, coturn, XMPP Standards Foundation e ITU-T, localizadas por busca e citadas por título e endereço, sem cópia de texto. As 4 skills existentes (`webrtc-engineer`, `performance-engineer`, `multi-stream-rendering`, `competitive-benchmarking`) foram mantidas e as novas ficam fora do escopo delas. Problemas reais priorizados: chamadas em grupo travando, custo de relay, lives atrasadas ou caindo, filas de vídeo lentas, players que não começam, eco e ruído, quem tem internet ruim derrubando todos, qualidade sem medição, texto borrado na tela compartilhada, gravação sem aviso, chat duplicado, legendas, telefonia e fraude, criptografia de ponta a ponta e troca de microfone. Gravação, transcrição e telefonia exigem revisão humana de consentimento e regras locais.

Consulted 2026-12-14. Official specifications and documentation cited by title and URL; no text copied.

| Skill EloNext | Referência (data) | Técnica aproveitada | Diferença mantida |
|---|---|---|---|
| `sfu-media-servers` | LiveKit, *LiveKit SFU*; mediasoup, *Scalability*; IETF RFC 7667 (2026-12-14) | mesh contra SFU, cascata | capacidade medida em teste de carga, não números de marketing |
| `turn-server-operations` | IETF draft-uberti-behave-turn-rest; coturn Wiki, *turnserver*; IETF RFC 8656 (2026-12-14) | credenciais temporárias, TLS na 443 | relay bloqueado para redes internas e custo de banda medido |
| `adaptive-bitrate-streaming` | Apple, *HLS authoring specification*, *CMAF with HLS*; IETF RFC 8216 (2026-12-14) | renditions, segmentos, CMAF | cache diferente para segmento e playlist ao vivo |
| `video-transcoding` | FFmpeg Wiki, *Encode/H.264*, *Encode/AV1*; FFmpeg, *Codecs Documentation* (2026-12-14) | escada de bitrate, GOP alinhado | ffmpeg isolado porque o arquivo enviado é entrada não confiável |
| `live-ingest-protocols` | IETF RFC 9725 (WHIP); IETF draft-sharabayko-srt; LiveKit, *Ingress overview* (2026-12-14) | RTMP, SRT e WHIP | chave de transmissão tratada como segredo revogável |
| `video-player-engineering` | MDN, *Media Source API*, *WebVTT*; Apple, *HTTP Live Streaming* (2026-12-14) | HLS nativo e MSE, tratamento de erro | métricas de início e travamento sem dados pessoais |
| `voice-audio-processing` | MDN, *MediaTrackConstraints*; IETF RFC 7874, RFC 7587 (2026-12-14) | eco, ruído, ganho, FEC e DTX | processamento duplicado testado e modo música |
| `simulcast-bandwidth` | W3C, *SVC Extension for WebRTC*; IETF RFC 8853, RFC 8836 (2026-12-14) | simulcast, SVC, controle de congestionamento | preferência de degradação por conteúdo |
| `call-quality-telemetry` | MDN, *getStats()*; W3C, *webrtc-stats*; ITU-T, *E-model G.107.1* (2026-12-14) | deltas, percentis, MOS estimado | MOS estimado não substitui avaliação com pessoas |
| `screen-sharing` | MDN, *Using the Screen Capture API*, *contentHint*, *Screen Capture API* (2026-12-14) | getDisplayMedia por gesto, contentHint | orientação sobre dados sensíveis na tela |
| `call-recording` | LiveKit, *Egress overview*, *Record audio and video*; MDN, *MediaStream Recording API* (2026-12-14) | gravação no servidor, composição ou faixas | aviso, consentimento e retenção com revisão jurídica |
| `chat-messaging-systems` | XMPP Standards Foundation, *XEP-0184*, *Specifications*; IETF RFC 9420 (MLS) (2026-12-14) | recibos, presença, histórico | id do cliente e sequência por conversa |
| `live-captions-transcription` | MDN, *Web Speech API*, *SpeechRecognition*, *WebVTT* (2026-12-14) | legenda ao vivo, WebVTT | revisão humana para atas e uso oficial |
| `sip-telephony` | IETF RFC 3261 (SIP), RFC 4733 (DTMF), RFC 8825 (2026-12-14) | tronco SIP, E.164, DTMF | proteção contra fraude de tarifa e regras locais com revisão humana |
| `media-encryption-e2ee` | IETF RFC 9605 (SFrame), RFC 5764 (DTLS-SRTP); MDN, *Using WebRTC Encoded Transforms* (2026-12-14) | SFrame e encoded transform | chaves fora do servidor e limites declarados |
| `media-device-management` | MDN, *getUserMedia()*, *devicechange event*, *Permissions-Policy camera* (2026-12-14) | enumerateDevices, devicechange, replaceTrack | pedido com contexto e permissão negada tratada |

Licenças: documentação consultada como referência, sem reprodução de texto ou código.

## Lote 6.0 · 12: Jogos e experiências interativas

Consultado em 2026-12-14. Documentação oficial de Unity, Godot, Unreal Engine, Phaser, PixiJS, Bevy, MDN, Valve Developer Community, Steamworks, IARC, Ministério da Justiça (classificação indicativa), Microsoft (Xbox Accessibility Guidelines) e Game Accessibility Guidelines, localizada por busca e citada por título e endereço, sem cópia de texto. A skill existente `game-loop` foi mantida. Classificação etária, preços, compras e caixas de recompensa exigem revisão humana e das regras locais; as skills não definem regras legais. Problemas reais priorizados: jogos sem graça ou sem escopo, projetos de motor desorganizados, jogos web travando, herança impossível, personagem atravessando paredes, lag e trapaça online, controles ruins, inimigos burros, fases impossíveis, economia inflacionada, saves perdidos, som estourando, HUD ilegível, quedas de FPS, jogos inacessíveis, desistência sem dados e lançamento sem classificação.

Consulted 2026-12-14. Official engine, platform and rating documentation cited by title and URL; no text copied.

| Skill EloNext | Referência (data) | Técnica aproveitada | Diferença mantida |
|---|---|---|---|
| `game-design-fundamentals` | Unity Learn, *Fill out a game design document*, *Planning a game*; MDN, *Anatomy of a video game* (2026-12-14) | pilares, loop principal, protótipo | escopo cortado ao que a equipe entrega e validação por playtest |
| `unity-engineering` | Unity Manual, *ScriptableObject*, *Assembly definitions*, *Garbage collector overview* (2026-12-14) | dados em ScriptableObject, assemblies | Profiler no aparelho-alvo antes de otimizar |
| `godot-engineering` | Godot Docs, *Scene organization*, *Autoloads versus regular nodes*, *Physics introduction* (2026-12-14) | cenas independentes, sinais | autoload só para estado global |
| `unreal-engineering` | Unreal Engine, *Balancing Blueprint and C++*, *Blueprint Best Practices*, *Packaging Your Project* (2026-12-14) | gameplay framework, divisão C++ e Blueprint | empacotamento no CI e Tick sob controle |
| `web-game-engines` | Phaser, *Textures*, *Loader*; PixiJS, *Performance Tips* (2026-12-14) | atlas, carregamento com progresso | escolha entre Phaser, PixiJS e canvas pelo tipo de jogo |
| `ecs-architecture` | Bevy, *bevy_ecs*, *Query*, *ecs::system* (2026-12-14) | componentes só com dados, consultas | confirmar a necessidade antes de adotar ECS |
| `game-physics-collision` | Godot Docs, *Physics introduction*, *Troubleshooting physics issues*; Unity Manual, *Continuous collision detection* (2026-12-14) | passo fixo, colisão contínua, camadas | formas simples e escala realista |
| `multiplayer-netcode` | Valve Developer Community, *Lag Compensation*, *Latency Compensating Methods*, *Prediction* (2026-12-14) | servidor autoritativo, predição, reconciliação | validação de todo comando no servidor |
| `game-input-controls` | MDN, *Using the Gamepad API*, *Implementing controls using the Gamepad API*; Godot Docs, *Using InputEvent* (2026-12-14) | ações, zona morta, remapeamento | buffer de entrada e coyote time |
| `game-ai-behavior` | Unreal Engine, *Behavior Tree Overview*, *Navigation System*; Godot Docs, *Using NavigationAgents* (2026-12-14) | máquina de estados, árvore de comportamento, navmesh | percepção limitada e custo por quadro |
| `procedural-content-generation` | Godot Docs, *Random number generation*, *RandomNumberGenerator*; MDN, *Anatomy of a video game* (2026-12-14) | semente, determinismo | validação de jogabilidade com limite de tentativas |
| `game-balancing-economy` | Unity Gaming Services, *Economy resources*, *Add a currency*; Unity Analytics, *Funnels* (2026-12-14) | fontes e drenos, configuração remota | simulação antes de lançar e revisão humana de compras |
| `game-save-systems` | Godot Docs, *Saving games*, *FileAccess*; Steamworks, *Steam Cloud* (2026-12-14) | versão, migração, nuvem | escrita atômica, checksum e backup |
| `game-audio-design` | MDN, *Web audio spatialization basics*, *Basic concepts behind Web Audio API*; Unity Manual, *Audio* (2026-12-14) | barramentos, espacialização | limite de vozes e compressor no barramento principal |
| `game-ui-hud` | Godot Docs, *Keyboard/Controller Navigation and Focus*; Xbox Accessibility Guidelines; Game Accessibility Guidelines (2026-12-14) | foco por gamepad, área segura | HUD mínimo e escala ajustável |
| `game-performance-profiling` | Unity Manual, *Garbage collector overview*, *Garbage collection best practices*; PixiJS, *Performance Tips* (2026-12-14) | orçamento de quadro, pool | medição no aparelho mínimo e CPU contra GPU |
| `game-accessibility` | Game Accessibility Guidelines, *Full list*; Xbox Accessibility Guidelines (2026-12-14) | legendas, daltonismo, remapeamento | teste com pessoas com deficiência |
| `playtesting-analytics` | Unity Analytics, *Funnels*, *Create a custom event*, *Events* (2026-12-14) | funil, eventos, retenção | hipótese por sessão e anonimização |
| `game-release-ratings` | IARC, *How IARC Works*; Steamworks, *Release Process*; Ministério da Justiça, *Classificação Indicativa: Guia Prático* (2026-12-14) | classificação etária, revisão da loja | revisão humana para classificação, preços e regras locais |

Licenças: documentação consultada como referência, sem reprodução de texto ou código.

## Lote 6.0 · 13: Automação e produtividade

Consultado em 2026-12-14. Documentação oficial de n8n, Apache Airflow, Temporal, GitHub, Model Context Protocol, Kubernetes, Celery, Amazon (SQS e Builders Library), Playwright, IETF (RFC 9309 e RFC 6749), Python, MDN, Stripe, W3C, GNU (Bash e make), ShellCheck, OMG (BPMN), Microsoft Learn, NIST, Google Apps Script, Slack, just, npm, OpenTelemetry e Google SRE, localizada por busca e citada por título e endereço, sem cópia de texto. A skill existente `pdf-ocr` foi mantida. Pagamentos, envios em massa, exclusões, dados pessoais e coleta de sites exigem revisão humana e respeito aos termos de uso; as skills não definem regras legais. Problemas reais priorizados: fluxos que param sem ninguém saber, pipelines que duplicam dados, processos longos que perdem estado, workflows com permissão demais, servidores MCP inseguros, rotinas cron que rodam em dobro, filas travadas, robôs que quebram a cada mudança, coleta bloqueada ou abusiva, integrações que duplicam registros, documentos com campos vazios, scripts que apagam a pasta errada, automações pela metade, automação do processo errado, aprovações que travam, scripts de planilha lentos, bots forjáveis, comandos esquecidos e automações abandonadas.

Consulted 2026-12-14. Official workflow, scheduler, protocol and platform documentation cited by title and URL; no text copied.

| Skill EloNext | Referência (data) | Técnica aproveitada | Diferença mantida |
|---|---|---|---|
| `n8n-workflows` | n8n Docs, *Error handling*, *Error Trigger*, *Key concept glossary* (2026-12-14) | workflow de erro, credenciais no cofre | retenção curta de execuções e fluxos exportados no Git |
| `airflow-pipelines` | Apache Airflow, *Best Practices*, *Dag Runs*, *Dags* (2026-12-14) | tarefas idempotentes, catchup e backfill | partição substituída por intervalo de dados |
| `temporal-durable-workflows` | Temporal Docs, *Workflow Definition*, *Activities*, *Durable Execution* (2026-12-14) | determinismo, activities, retry policy | compensação em ordem inversa e teste de replay no CI |
| `github-actions-workflows` | GitHub Docs, *Secure use reference*, *GITHUB_TOKEN*, *Securely using pull_request_target* (2026-12-14) | permissões mínimas, pin por SHA | foco em automação do repositório, não em deploy |
| `mcp-servers` | MCP, *Authorization*, *Transports*, *Security Best Practices* (2026-12-14) | stdio e Streamable HTTP, token com audience | confirmação humana em ações de escrita e registro de chamadas |
| `scheduled-jobs` | Kubernetes, *CronJob*, *CronJob v1 API*; Apache Airflow, *Dag Runs* (2026-12-14) | fuso, concurrencyPolicy, execução perdida | heartbeat monitorado e horário de verão tratado |
| `background-job-queues` | Celery, *Tasks*; Amazon SQS, *Visibility timeout*; AWS Builders Library, *Timeouts, retries and backoff with jitter* (2026-12-14) | ack tardio, backoff com jitter, dead letter | payload só com ids e alerta de atraso |
| `browser-automation` | Playwright, *Authentication*, *Test generator*, *API testing* (2026-12-14) | sessão salva, seletores por papel | API oficial primeiro e respeito aos termos de uso |
| `web-scraping` | RFC 9309, *Robots Exclusion Protocol*; Python, *urllib.robotparser*; MDN, *429 Too Many Requests* (2026-12-14) | robots.txt, limite de taxa | sem dados pessoais sem base legal e origem por registro |
| `saas-api-integrations` | RFC 6749, *OAuth 2.0*; Stripe API, *Idempotent requests*; MDN, *Retry-After* (2026-12-14) | refresh token, idempotência, Retry-After | fonte da verdade por campo e reconciliação periódica |
| `document-generation` | W3C, *PDF Techniques for WCAG* (PDF1, PDF3); MDN, *@page* (2026-12-14) | PDF com tags, ordem de leitura | versão do modelo registrada e revisão humana em documentos legais |
| `shell-scripting` | GNU Bash Manual, *The Set Builtin*, *Bash Reference Manual*; ShellCheck, *SC2086* (2026-12-14) | pipefail, aspas, ShellCheck | validação de caminho antes de apagar e dry-run |
| `automation-error-recovery` | AWS Builders Library, *Timeouts, retries and backoff with jitter*; Stripe API, *Idempotent requests*; n8n Docs, *Error handling* (2026-12-14) | erro transitório e permanente, idempotência | ponto de retomada por item e quarentena com replay seletivo |
| `process-discovery` | OMG, *BPMN 2.0.2*; Microsoft Learn, *Process mining and task mining*, *Identify automation opportunities* (2026-12-14) | mapeamento de processo, oportunidades | dono obrigatório, linha de base e custo de manutenção no retorno |
| `human-in-the-loop-approvals` | Temporal Docs, *Workflow message passing*; n8n Docs, *Human-in-the-loop for tools*; NIST SP 800-53 Rev. 5 (AC-5) (2026-12-14) | espera durável por sinal, segregação de funções | prazo com escalonamento e expiração sem executar |
| `google-apps-script` | Apps Script, *Quotas*, *Installable Triggers*, *Best Practices* (2026-12-14) | gatilhos, cotas, operações em lote | coluna de status e LockService contra reenvio |
| `chatops-bots` | Slack, *Verifying requests from Slack*, *Implementing slash commands*, *Using Socket Mode* (2026-12-14) | assinatura com timestamp, resposta em 3 segundos | restrição por canal e pessoa e confirmação em ações de risco |
| `task-runners` | GNU make, *Special Targets*; Just Programmer's Manual; npm Docs, *scripts* (2026-12-14) | alvos .PHONY, receitas, scripts | alvo help documentado e mesmos alvos no CI |
| `workflow-monitoring` | Apache Airflow, *Logging and Monitoring*; OpenTelemetry, *Observability primer*; Google SRE Book, *Monitoring Distributed Systems* (2026-12-14) | métricas, logs, alertas | inventário com dono e revisão trimestral para desligar automações |

Licenças: documentação consultada como referência, sem reprodução de texto ou código.

## Lote 6.0 · 14: Testes, qualidade e desempenho

Consultado em 2026-12-14. Documentação oficial de Grafana k6, Pact, Hypothesis, fast-check, Stryker, factory_boy, ANPD, Testcontainers, Schemathesis, OpenAPI, Martin Fowler, ISTQB, Coverage.py, Vitest, Istanbul, Mozilla, MDN, Chrome DevTools, Node.js, Principles of Chaos Engineering, AWS FIS, WireMock, Mock Service Worker e DORA, localizada por busca e citada por título e endereço, sem cópia de texto. As skills existentes `automated-testing`, `performance-engineering`, `regression-tester`, `regression-testing`, `self-verification` e `visual-regression` foram mantidas. Carga e caos em produção exigem aprovação humana; dados pessoais reais não entram em testes. Problemas reais priorizados: sites que caem com muitos acessos, mudanças de API que quebram clientes, casos de borda esquecidos, cobertura alta com testes fracos, dados de teste instáveis ou reais, APIs que aceitam dados inválidos, falta de prioridade nos testes, código sem teste, bugs que só pessoas acham, relatos irreproduzíveis, vazamentos de memória, falhas de dependências não testadas, parceiros fora do ar e métricas de qualidade que viram meta.

Consulted 2026-12-14. Official testing, performance and reliability documentation cited by title and URL; no text copied.

| Skill EloNext | Referência (data) | Técnica aproveitada | Diferença mantida |
|---|---|---|---|
| `load-testing` | Grafana k6, *Scenarios*, *Options reference*, *Test for performance* (2026-12-14) | rampa, limiares de p95 e erro | jornadas a partir do tráfego real e gargalo correlacionado com métricas do servidor |
| `contract-testing` | Pact Docs, *Can I Deploy*, *Pact Broker*, *CI/CD Setup Guide* (2026-12-14) | contrato pelo consumidor, can-i-deploy | contrato só com o que o consumidor usa |
| `property-based-testing` | Hypothesis, *API Reference*, *Strategies Reference*; fast-check, *What is Property-Based Testing* (2026-12-14) | propriedades, geradores, redução | casos reduzidos viram exemplos fixos de regressão |
| `mutation-testing` | Stryker Mutator, *What is mutation testing*, *Mutant states and metrics*, *Configuration* (2026-12-14) | pontuação de mutação, sobreviventes | começar por módulo crítico e modo incremental no CI |
| `test-data-management` | factory_boy, *Examples*; ANPD, *Estudo técnico sobre anonimização*; Testcontainers (2026-12-14) | fábricas, banco descartável | nenhum dado pessoal real e anonimização irreversível com aprovação |
| `api-testing` | Schemathesis, *Introduction*, *CI/CD Integration Guide*; OpenAPI Specification (2026-12-14) | fuzz guiado pelo esquema | casos negativos e de autorização por endpoint |
| `risk-based-test-planning` | Martin Fowler, *The Practical Test Pyramid*, *Testing guide*; ISTQB Glossary (2026-12-14) | pirâmide de testes, sessão | matriz de risco com critério de saída combinado antes |
| `code-coverage-analysis` | Coverage.py, *Branch coverage measurement*; Vitest, *Coverage*; Istanbul (2026-12-14) | cobertura de ramo, relatórios | meta por módulo crítico e cobertura do diff |
| `exploratory-testing` | ISTQB Glossary, *exploratory testing*, *session-based testing*; Martin Fowler, *The Practical Test Pyramid* (2026-12-14) | missão e sessão com tempo limitado | heurísticas e personas, achados graves viram testes |
| `bug-reporting-triage` | Mozilla, *Bug Writing Guidelines*; Firefox Source Docs, *Filing good bugs*; MDN, *When and how to file bugs with browsers* (2026-12-14) | passos, esperado e obtido | severidade separada de prioridade e fechamento com teste |
| `memory-leak-profiling` | Chrome DevTools, *Fix memory problems*, *Memory terminology*; Node.js, *Using Heap Snapshot* (2026-12-14) | heap snapshot, retentores | cenário repetível e teste de memória após a correção |
| `chaos-engineering` | Principles of Chaos Engineering; AWS FIS, *What is AWS FIS*, *Experiment template components* (2026-12-14) | estado estável, hipótese, condição de parada | começo em ambiente de teste e achados com dono |
| `service-virtualization-mocking` | WireMock, *Simulating Faults*, *Service Virtualization*; Mock Service Worker, *Philosophy* (2026-12-14) | mock na fronteira de rede, falhas simuladas | chamada inesperada falha e alinhamento com o contrato |
| `quality-metrics` | DORA, *DORA metrics: the four keys*, *History of DORA metrics*; Martin Fowler, *Testing guide* (2026-12-14) | taxa de falha de mudança, tempo de recuperação | métricas ligadas a decisões e nenhuma meta individual |

Licenças: documentação consultada como referência, sem reprodução de texto ou código.

## Lote 6.0 · 15: Gestão de projetos e publicação

Consultado em 2026-12-14. Scrum Guide, Kanban Guide, ProKanban, PMI, GOV.UK Service Manual, OpenFeature, Martin Fowler, Atlassian Team Playbook, Prosci e Google re:Work, localizados por busca e citados por título e endereço, sem cópia de texto. As skills existentes `release-check`, `github-maintainer`, `release-engineering` e `release-manager` foram mantidas. Datas, preços e contratos com clientes exigem aprovação humana. Problemas reais priorizados: sprints sem resultado, trabalho começado sem fim, escopo que cresce, prazos furados, roadmaps de promessas, backlogs infinitos, riscos conhecidos ignorados, diretoria sem informação, retrospectivas sem ação, bloqueio entre equipes, metas vagas, lançamentos sem volta, reuniões sem decisão, equipes sobrecarregadas, sistemas não adotados e decisões sem dono.

Consulted 2026-12-14. Official project management and delivery guides cited by title and URL; no text copied.

| Skill EloNext | Referência (data) | Técnica aproveitada | Diferença mantida |
|---|---|---|---|
| `scrum-practices` | Scrum Guide 2020 (inglês e português); GOV.UK Service Manual, *Agile tools and techniques* (2026-12-14) | objetivo da sprint, definição de pronto | daily focada no objetivo e incremento demonstrado |
| `kanban-flow` | The Kanban Guide; ProKanban, *The Basic Metrics of Flow*, *The Kanban Guide* (2026-12-14) | limite de WIP, métricas de fluxo | idade dos itens visível e classe expressa limitada |
| `project-charter-scoping` | PMI, *Project Charter*, *Lexicon of Project Management Terms*; GOV.UK, *Governance principles for agile service delivery* (2026-12-14) | termo de abertura, partes interessadas | fora do escopo explícito e processo de mudança |
| `estimation-forecasting` | ProKanban, *Flow Forecasting Pocket Guide*, *What is Throughput*, *Monte Carlo Simulations and Unplanned Work* (2026-12-14) | Monte Carlo sobre a vazão | faixa com probabilidade e crescimento de escopo |
| `roadmap-planning` | GOV.UK Service Manual, *Developing a roadmap*, *Planning in agile*; ProKanban, *Forecasting a Roadmap* (2026-12-14) | agora, próximo e depois | versões por público e revisão trimestral com dados |
| `backlog-management` | Scrum Guide 2020; GOV.UK Service Manual, *Agile tools and techniques*, *Planning in agile* (2026-12-14) | refinamento contínuo, ordem pelo dono | custo do atraso e regra de descarte |
| `project-risk-management` | PMI, *Lexicon*, *Managing and Leading Small Projects*; GOV.UK, *Governance principles* (2026-12-14) | registro com dono e resposta | gatilho e contingência por risco |
| `stakeholder-communication` | GOV.UK Service Manual, *Measuring and reporting progress*; PMI, *Managing and Leading Small Projects*; Atlassian, *Clean escalations* (2026-12-14) | relatório de progresso, escalonamento | decisão pedida com prazo e más notícias com opções |
| `retrospectives` | Atlassian Team Playbook, *Plays*, *Working agreements*; Scrum Guide 2020 (2026-12-14) | formatos de retrospectiva | no máximo duas ações com acompanhamento |
| `cross-team-dependencies` | Atlassian, *Clean escalations*; GOV.UK, *Planning in agile*; Martin Fowler, *Contract Test* (2026-12-14) | escalonamento, contrato de interface | data de necessidade e redução de dependências |
| `okr-goal-setting` | Google re:Work, *Set goals with OKRs*; GOV.UK, *Measuring and reporting progress*; Atlassian, *Plays* (2026-12-14) | objetivos e resultados-chave | linha de base e separação da avaliação individual |
| `feature-flags` | OpenFeature, *Flag Evaluation API*, *Evaluation Context*; Martin Fowler, *Feature Toggles* (2026-12-14) | tipos de flag, avaliação por contexto | padrão seguro, dono e data de remoção |
| `meeting-facilitation` | Atlassian Team Playbook, *DACI*, *Plays*; GOV.UK, *Agile tools and techniques* (2026-12-14) | decisão explícita | ata em 24 horas e alternativa assíncrona |
| `capacity-planning-teams` | GOV.UK, *Planning in agile*; ProKanban, *Monte Carlo and Unplanned Work*; PMI, *Managing and Leading Small Projects* (2026-12-14) | reserva para não planejado | limite de projetos por pessoa e cortes comunicados |
| `change-management-adoption` | Prosci, *The ADKAR Model*, *Change Management Process*; GOV.UK, *How the live phase works* (2026-12-14) | ADKAR, patrocinador, reforço | resistência tratada como informação e desligamento do processo antigo |
| `raci-decision-rights` | Atlassian Team Playbook, *DACI*, *Clean escalations*; PMI, *Lexicon* (2026-12-14) | DACI, papéis de decisão | um aprovador por linha e registro de decisões |

Licenças: documentação consultada como referência, sem reprodução de texto ou código.

## Lote 6.0 · 16: Educação

Consultado em 2026-12-14. Departamento regulado: as skills não inventam normas, citam só a fonte vigente consultada e exigem revisão humana para notas finais, sanções, laudos, contratos de dados e decisões sobre crianças. Fontes: MEC (BNCC), Planalto (LGPD), SERPRO, Student Privacy Policy Office (EUA), IES/WWC, EEF, CAST, AAC&U, NBME, Vanderbilt, MoodleDocs, ADL, AICC, 1EdTech, W3C, SoLAR, PBLWorks, ICAI, UNESCO, OPM e Kirkpatrick Partners, localizadas por busca e citadas por título e endereço, sem cópia de texto. A skill existente `lesson-design` foi mantida. Problemas reais priorizados: grades com buracos, provas com pistas, notas inconsistentes, comentários ignorados, turmas diversas, cursos mal configurados, pacotes que não registram conclusão, notas que não voltam de ferramentas, evasão, dados de crianças, esquecimento, videoaulas longas, alunos com dificuldade, trabalho em grupo desigual, cópia e IA, treinamentos sem necessidade e sem resultado e certificados falsos.

Consulted 2026-12-14. Regulated department: no invented rules; human review for sensitive decisions.

| Skill EloNext | Referência (data) | Técnica aproveitada | Diferença mantida |
|---|---|---|---|
| `curriculum-mapping` | BNCC, *A Base* e documento completo (MEC); AAC&U, *VALUE FAQs* (2026-12-14) | matriz de competências e habilidades com códigos oficiais | I/D/C por módulo, lacunas e revisão pela coordenação |
| `assessment-item-writing` | NBME, *Item-Writing Guide*; Vanderbilt, *Constructing Effective Multiple Choice Questions* (2026-12-14) | enunciado autossuficiente, distratores de erros reais | análise de dificuldade e discriminação após a aplicação |
| `rubric-grading` | AAC&U, *VALUE FAQs* e rubricas *Written Communication* e *Inquiry and Analysis* (2026-12-14) | critérios e níveis com descritores | calibração com amostra comum e concordância medida |
| `formative-feedback` | EEF Toolkit, *Feedback*; IES, *Using Student Achievement Data* (2026-12-14) | devolutiva com próximo passo | tempo em aula para o aluno agir e ajuste do ensino |
| `universal-design-learning` | CAST, *UDL Guidelines* e *About the Guidelines 3.0*; W3C WAI, *Making Audio and Video Media Accessible* (2026-12-14) | engajamento, representação, ação e expressão | objetivo mantido e barreiras listadas antes |
| `lms-course-setup` | MoodleDocs, *Activity completion*, *Course completion settings*, *Using Activity completion* (2026-12-14) | conclusão por atividade e curso | backup antes, menor privilégio e teste com conta de aluno |
| `elearning-packaging` | ADL, *xAPI Specification* e *cmi5 xAPI Profile*; AICC, *cmi5 Specification* (2026-12-14) | statements xAPI, lançamento cmi5, pacote SCORM | credenciais do LRS fora do pacote e identificador estável |
| `lti-tool-integration` | 1EdTech, *Learning Tools Interoperability*, *LTI Core*, *LTI Advantage Conformance Certification Guide* (2026-12-14) | launch OIDC, deep linking, serviço de notas | validação completa do JWT e escopos mínimos |
| `learning-analytics` | SoLAR, *What is Learning Analytics*; IES, *Using Student Achievement Data*; Protecting Student Privacy, *Guidance* (2026-12-14) | indicadores e alertas de risco | intervenção humana, viés verificado e nenhuma decisão automática |
| `student-data-privacy` | Lei 13.709/2018 (Planalto); Protecting Student Privacy, *Online Educational Services*; SERPRO, *crianças e adolescentes na LGPD* (2026-12-14) | inventário, minimização, consentimento do responsável | lei confirmada por especialista, sem prazos inventados |
| `spaced-retrieval-practice` | IES, *Organizing Instruction and Study to Improve Student Learning*; WWC, *Practice Guide 1*; EEF, *Feedback* (2026-12-14) | prática espaçada e de recuperação, intercalação | quiz cumulativo para medir a retenção |
| `educational-video` | W3C WAI, *Making Audio and Video Media Accessible*, *Captions/Subtitles*, *Planning Audio and Video Media* (2026-12-14) | legenda, transcrição, audiodescrição | um objetivo por vídeo e pergunta de checagem |
| `tutoring-mentoring` | EEF Toolkit, *One to one tuition*, *Peer tutoring*, *Small group tuition* (2026-12-14) | sessões individuais e em pequeno grupo, tutoria entre pares | seleção por diagnóstico e revisão a cada 4 semanas |
| `project-based-learning` | PBLWorks, *Essential Project Design Elements*, *What is PBL*; AAC&U, *Teamwork* (2026-12-14) | pergunta norteadora, crítica e revisão, produto público | entregas individuais no grupo |
| `academic-integrity` | ICAI, *Fundamental Values* e *Aligning AI*; UNESCO, *Guidance for generative AI* (2026-12-14) | política com exemplos, avaliação autêntica | detector só como indício e direito de defesa |
| `ai-in-education` | UNESCO, *Guidance for generative AI in education and research* (artigo e UNESDOC); Protecting Student Privacy, *Guidance* (2026-12-14) | idade mínima, supervisão humana, letramento | tabela de usos por público e nenhum dado de aluno sem contrato |
| `training-needs-analysis` | OPM, *Training Needs Assessment* e FAQ; Kirkpatrick Partners, *The Kirkpatrick Model* (2026-12-14) | níveis organização, tarefa e indivíduo | causa de processo encaminhada ao dono, não a curso |
| `training-evaluation` | Kirkpatrick Partners, *The Kirkpatrick Model*; OPM, *Training Evaluation Field Guide* (2026-12-14) | quatro níveis planejados de trás para frente | linha de base e outros fatores registrados |
| `digital-credentials` | 1EdTech, *Open Badges* e *Open Badges 3.0*; W3C, *Verifiable Credentials Data Model v2.0* (2026-12-14) | credencial assinada, revogação, verificação pública | dados mínimos do titular e chave em cofre |

Licenças: documentação consultada como referência, sem reprodução de texto ou código.

## Lote 6.0 · 17: Marketing e produção de conteúdo

Consultado em 2026-12-14. Fontes: Google Search Central, Google Analytics Help, Google Ads Help, Google Business Profile Help, Gmail Help, Schema.org, Meta Business Help, Mailchimp Content Style Guide, GOV.UK, ANPD, Planalto, CONAR e FTC, localizadas por busca e citadas por título e endereço, sem cópia de texto. A skill existente `blog-editor` foi mantida; `landing-page-builder` (frontend) e `competitive-research` (dados) ficam nos seus departamentos. As skills não prometem posição no Google nem resultado garantido; consentimento, publicidade identificada e avaliações exigem revisão jurídica quando há dúvida. Problemas reais priorizados: páginas fora do índice, textos sem busca, resultados sem destaque, loja fora do mapa, vendas duplicadas no analytics, campanhas como tráfego direto, e-mail no spam, cliente que não volta, redes sem constância, cliques que não vendem, anúncios reprovados, visitas sem compra, banner de cookies irregular, marca com várias vozes, blog abandonado, publicidade escondida, imprensa, custo por cliente e avaliações.

Consulted 2026-12-14. Official platform and regulator documentation cited by title and URL; no text copied.

| Skill EloNext | Referência (data) | Técnica aproveitada | Diferença mantida |
|---|---|---|---|
| `technical-seo` | Google Search Central, *SEO Starter Guide*, *Crawling and Indexing*, *Consolidate duplicate URLs* (2026-12-14) | robots.txt, canonical, sitemap, status HTTP | inspeção de URL e mapa de redirecionamentos versionado |
| `keyword-search-intent` | Google Ads Help, *Use Keyword Planner*; Google Search Central, *SEO Starter Guide*, *How Search Works* (2026-12-14) | intenção de busca e agrupamento | termos tirados de clientes e conferência do resultado real |
| `structured-data-markup` | Google Search Central, *Intro to structured data*, *Search Essentials*; Schema.org, *Product* (2026-12-14) | JSON-LD com propriedades obrigatórias | dados iguais aos visíveis e sem autoavaliação |
| `local-seo` | Google Business Profile Help, *Guidelines for representing your business*, *Tips to improve your local ranking*, *Manage your business category* (2026-12-14) | nome real, categoria, horário | dados iguais no site e nos diretórios |
| `ga4-analytics` | Google Analytics Help, *Recommended events*, *Conversions vs. key events*; Google for Developers, *Recommended events reference* (2026-12-14) | eventos recomendados e eventos principais | plano de medição antes, transaction_id e consentimento |
| `utm-campaign-tracking` | Google Analytics Help, *URL builders*, *Traffic-source dimensions*, *About traffic-source dimensions* (2026-12-14) | parâmetros UTM | lista fechada de valores e nada de UTM interno |
| `email-deliverability` | Gmail Help, *Email sender guidelines*, *Sender guidelines FAQ*, *Postmaster Tools dashboards* (2026-12-14) | SPF, DKIM, DMARC, descadastro de um clique | DMARC em etapas e separação transacional e marketing |
| `lifecycle-email` | Mailchimp Content Style Guide, *Writing Email Newsletters*, *Voice and Tone*; Gmail Help, *Email sender guidelines* (2026-12-14) | fluxos por gatilho | regra de saída, frequência máxima e grupo de controle |
| `social-media-calendar` | Mailchimp Content Style Guide, *Writing for Social Media*; GOV.UK, *Plan and manage content*; Meta Business Help, *Choose the right ad objective* (2026-12-14) | pilares e calendário | frequência sustentável e aprovação antes de publicar |
| `search-ads` | Google Ads Help, *About keyword matching options*, *About Quality Score*, *Optimize your keyword list* (2026-12-14) | correspondência, negativas, anúncio responsivo | meta de custo antes e teto de orçamento aprovado |
| `social-ads` | Meta Business Help, *Choose the right ad objective*, *Advantage+ creative*; Meta for Business, *Advantage+ audience* (2026-12-14) | objetivo, público, criativo | política lida antes e listas só com consentimento |
| `conversion-rate-optimization` | Google Search Central, *A/B Testing Best Practices for Search*; Google Ads Help, *Optimize your ads and landing pages*; GOV.UK, *Measuring completion rate* (2026-12-14) | funil e teste A/B | amostra calculada antes e aprendizado registrado |
| `marketing-consent` | ANPD, *Guia orientativo Cookies e proteção de dados pessoais*; Lei 13.709/2018 (Planalto); Google Analytics Help, *Recommended events* (2026-12-14) | categorias por finalidade, opt-in | escolha equilibrada, registro e base legal confirmada por jurídico |
| `brand-voice` | Mailchimp Content Style Guide, *Voice and Tone*, *Writing Goals and Principles*; GOV.UK, *Writing guidelines* (2026-12-14) | princípios de voz com exemplos | tom por situação e glossário |
| `content-strategy` | GOV.UK, *Plan and manage content*, *Understand content design*; Google Search Central, *Search Essentials* (2026-12-14) | auditoria e pilares | dono e métrica por peça |
| `influencer-marketing` | CONAR, *Guia de Publicidade por Influenciadores Digitais*; FTC, *Endorsements, Influencers, and Reviews*, *Endorsement Guides* (2026-12-14) | identificação de publicidade | contrato com regras e cupom próprio por criador |
| `press-relations` | GOV.UK, *Content types: press release*, *News articles*, *Writing guidelines* (2026-12-14) | lide e citação | fato verificável e porta-voz preparado |
| `marketing-attribution` | Google Analytics Help, *Select attribution settings*, *How to attribute credit for key events*, *Key event attribution models report* (2026-12-14) | modelos de atribuição | CAC com todos os custos, LTV com margem e teste incremental |
| `online-reviews` | FTC, *Consumer Reviews and Testimonials Rule Q&A*; Google Business Profile Help, *Prohibited and restricted content*, *Tips to get more reviews* (2026-12-14) | resposta a avaliações e denúncia | pedido sem filtro e sem incentivo condicionado |

## Lote 6.0 · 18: Administração empresarial

Consultado em 2026-12-14. Fontes: Planalto (leis e decretos compilados), ANPD, CGU, eSocial, Sebrae, ISO, ASQ, Strategyzer, Balanced Scorecard Institute, Harvard Business Review, Bain e OPM, localizadas por busca e citadas por título e endereço, sem cópia de texto. Departamento regulado: nenhuma skill inventa norma, toda regra legal aponta o texto oficial vigente e decisões jurídicas, trabalhistas, tributárias e societárias exigem revisão humana. O Decreto 13.135/2026 sobre SAC foi citado junto ao Decreto 11.034/2022 porque a vigência deve ser conferida pelo jurídico.

Consulted 2026-12-14. Official law texts, regulators and standard bodies cited by title and URL; no text copied. Regulated department: legal rules point to the official text in force and sensitive decisions require human review.

| Skill EloNext | Referência (data) | Técnica aproveitada | Diferença mantida |
|---|---|---|---|
| `business-model-canvas` | Strategyzer, *The Business Model Canvas*, *Instruction Manual*; Sebrae, *Plano de Negócio* (2026-12-14) | nove blocos do canvas | hipóteses marcadas e ordenadas por risco, com teste datado |
| `business-plan` | Sebrae, *Plano de Negócio*, *Como elaborar um plano de negócios*, *passo a passo* (2026-12-14) | roteiro do plano, investimento e capital de giro | três cenários e revisão do contador |
| `strategic-planning-swot` | Sebrae, *Ferramentas para o plano de negócio*; Balanced Scorecard Institute, *Themes, Perspectives and Maps* (2026-12-14) | matriz SWOT e cruzamento | evidência em cada item e poucas prioridades com dono |
| `balanced-scorecard` | Balanced Scorecard Institute, *The Four Perspectives*, *Strategy in Action*; HBR, *Measures That Drive Performance* (2026-12-14) | quatro perspectivas e mapa estratégico | reunião mensal só com os vermelhos |
| `standard-operating-procedures` | Sebraetec, *Procedimento Operacional Padrão*; ISO, *ISO 9001 explained*; ASQ, *Continuous Improvement* (2026-12-14) | estrutura do POP | teste com novato e limites técnicos confirmados |
| `continuous-improvement-pdca` | ASQ, *PDCA Cycle*, *Continuous Improvement*; ISO/TC 176, *How to use it* (2026-12-14) | ciclo PDCA | mesma régua antes e depois e padronização |
| `iso9001-quality-system` | ISO, *ISO 9001:2015*, *ISO 9001 explained*; ISO/TC 176, *How to use it* (2026-12-14) | estrutura do sistema da qualidade | texto da norma não copiado; auditor independente |
| `supplier-management` | Sebrae, *Como comprar bem e de bons fornecedores*, *A importância da função compras*; ISO, *ISO 9001 in the supply chain* (2026-12-14) | seleção e avaliação de fornecedores | segundo fornecedor para itens críticos |
| `purchasing-procurement` | Sebrae, *Como comprar bem*, *A importância da função compras*; Planalto, *Lei 14.133/2021* (2026-12-14) | cotação e pedido | alçadas e separação de funções |
| `inventory-control` | Sebrae, *Como dimensionar o seu estoque*, *Organização e controle de estoque*, *Gestão de estoque* (2026-12-14) | curva ABC e ponto de pedido | ajuste de inventário com motivo e aprovação |
| `sales-pipeline-crm` | Sebrae, *CRM*, *Como usar um CRM*; Planalto, *LGPD* (2026-12-14) | funil e CRM | previsão ponderada por taxa histórica |
| `customer-service-sac` | Planalto, *Decreto 13.135/2026*, *Decreto 11.034/2022*, *CDC* (2026-12-14) | protocolo, prazos e atendente humano | decreto vigente conferido pelo jurídico |
| `consumer-rights-cdc` | Planalto, *Lei 8.078/1990*, *Decreto 2.181/1997*, *Lei 14.181/2021* (2026-12-14) | arrependimento, garantia e oferta | decisão com artigo citado; casos duvidosos ao advogado |
| `customer-satisfaction-nps` | Bain, *Measuring Your Net Promoter Score*, *Net Promoter Score and System*, *Introducing the Net Promoter System* (2026-12-14) | cálculo do NPS e ciclo fechado | amostra e margem de erro informadas |
| `recruitment-selection` | Planalto, *Lei 9.029/1995*, *LGPD*; OPM, *Handbook for Measuring Employee Performance* (2026-12-14) | entrevista estruturada | critérios antes da triagem e prazo para dados de candidatos |
| `employee-onboarding` | eSocial, *Manual de Orientação S-1.3*; Planalto, *CLT*; OPM, *Performance Management Cycle* (2026-12-14) | admissão e plano de 90 dias | acessos mínimos e prazos confirmados com o contador |
| `performance-review` | OPM, *Performance Management Cycle*, *Handbook*, *Performance Appraisal Systems* (2026-12-14) | ciclo de desempenho | calibração e decisões com RH e direção |
| `contract-management` | Planalto, *Código Civil*, *Lei 14.133/2021*; ISO, *ISO 9001 explained* (2026-12-14) | ficha-resumo e alertas | alerta pelo prazo de aviso, não pelo fim |
| `lgpd-governance` | Planalto, *LGPD*; ANPD, *Guia de agentes de tratamento*, *Guia do encarregado* (2026-12-14) | inventário, base legal e encarregado | decisões com jurídico e encarregado |
| `compliance-program` | Planalto, *Lei 12.846/2013*, *Decreto 11.129/2022*; CGU, *Programa de Integridade Privada* (2026-12-14) | pilares do programa de integridade | canal independente e investigação por não envolvidos |

## Lote 6.0 · 19: Análise de dados e pesquisa de mercado

Consultado em 2026-12-14. Fontes: documentação oficial de pandas, SciPy, statsmodels, scikit-learn, Python, PostgreSQL e Project Jupyter; NIST/SEMATECH e-Handbook; IBGE; AAPOR; Sebrae; W3C; Google Analytics Help, localizadas por busca e citadas por título e endereço, sem cópia de texto. As skills existentes `competitive-research` e `spreadsheet-report` foram mantidas; `udp_research` foi reescrito no contrato 6.0 como planejador sem perder a pesquisa de tecnologias.

Consulted 2026-12-14. Official library documentation, statistical agencies and survey research standards cited by title and URL; no text copied.

| Skill EloNext | Referência (data) | Técnica aproveitada | Diferença mantida |
|---|---|---|---|
| `data-cleaning-pandas` | pandas, *Working with missing data*, *DataFrame.drop_duplicates*, *IO tools* (2026-12-14) | tipos na leitura, ausentes e duplicatas | log de cada passo e original preservado |
| `exploratory-data-analysis` | NIST/SEMATECH e-Handbook, *Exploratory Data Analysis*; pandas, *Group by* (2026-12-14) | distribuições e extremos | achados registrados como hipóteses |
| `descriptive-statistics` | NIST/SEMATECH e-Handbook, *Quantitative Techniques*; Python, *statistics*; pandas, *describe* (2026-12-14) | medidas centrais e de dispersão | média ponderada e pontos percentuais |
| `hypothesis-testing` | SciPy, *ttest_ind*; NIST/SEMATECH e-Handbook, *Two-Sample t-Test*, *Chi-Square* (2026-12-14) | escolha do teste e premissas | efeito com intervalo e múltiplas comparações |
| `regression-analysis` | statsmodels, *Regression and Linear Models*; NIST, *Process Modeling*; scikit-learn, *Linear Models* (2026-12-14) | ajuste e diagnóstico de resíduos | associação não é causa |
| `survey-questionnaire-design` | AAPOR, *Best Practices for Survey Research*, *Standards and Ethics*; Sebrae, *Guia prático de pesquisa de mercado* (2026-12-14) | perguntas neutras e escalas balanceadas | piloto e consentimento LGPD |
| `sampling-design` | AAPOR, *Best Practices*, *Evaluating Survey Quality*; NIST, *Confidence Limits for the Mean* (2026-12-14) | tamanho de amostra e margem de erro | taxa de resposta e limitações de amostra não probabilística |
| `market-sizing` | IBGE, *API de dados agregados*; Sebrae, *Guia prático de pesquisa de mercado*, *Segmentação de mercado* (2026-12-14) | TAM, SAM e SOM | dois métodos e premissas com fonte |
| `ibge-public-data` | IBGE, *API de dados agregados v3*, *SIDRA ajuda*, *Programa de APIs* (2026-12-14) | consulta por tabela e variável | citação com data de acesso e arquivo bruto guardado |
| `data-quality-checks` | pandas, *Indexing and selecting data*; NIST, *EDA*; PostgreSQL, *Constraints* (2026-12-14) | regras por coluna | bloqueio antes de publicar e dono por regra |
| `time-series-forecasting` | statsmodels, *tsa*, *ExponentialSmoothing*; scikit-learn, *TimeSeriesSplit* (2026-12-14) | suavização exponencial e validação temporal | comparação com referência ingênua sazonal |
| `customer-segmentation` | scikit-learn, *Clustering*, *Preprocessing data*; Sebrae, *Segmentação de mercado* (2026-12-14) | RFM e k-means | ação e estabilidade por segmento |
| `cohort-retention-analysis` | Google Analytics Help, *Cohort exploration*, *Cohort*; pandas, *Group by* (2026-12-14) | tabela de coortes | coortes incompletas marcadas |
| `sql-analytics-queries` | PostgreSQL, *Window Functions* (tutorial e referência), *WITH Queries* (2026-12-14) | funções de janela e CTEs | grão e contagem após joins |
| `reproducible-notebooks` | Project Jupyter Documentation; JupyterLab Documentation; Python, *venv* (2026-12-14) | ambiente e execução do zero | checksum dos dados e saídas limpas |
| `predictive-model-evaluation` | scikit-learn, *Metrics and scoring*, *Cross-validation*, *Common pitfalls* (2026-12-14) | validação cruzada e métricas | limiar pelo custo e revisão humana em decisões sobre pessoas |
| `data-dictionary` | W3C, *DCAT 3*, *Data on the Web Best Practices*; PostgreSQL, *COMMENT* (2026-12-14) | metadados de colunas | métricas oficiais e sensibilidade |
| `qualitative-market-research` | AAPOR, *Standards and Ethics*; Sebrae, *Guia prático*, *Pesquisa de mercado* (2026-12-14) | grupo focal e codificação por temas | citações anonimizadas e conclusões como hipóteses |

Licenças: documentação consultada como referência, sem reprodução de texto ou código.

## Lote 6.0 · 20: Gestão financeira

Consultado em 2026-12-14. Fontes: Banco Central, CVM, Receita Federal, Portal da NF-e e da NFS-e, CFC, CPC, IFRS Foundation, FGC, Febraban, CGU, Sebrae e Planalto, localizadas por busca e citadas por título e endereço, sem cópia de texto. Departamento regulado: as skills não inventam normas, alíquotas ou taxas; regime tributário, demonstrações oficiais, crédito, aplicações e suspeitas de fraude exigem revisão humana do contador, dos sócios ou do jurídico.

Consulted 2026-12-14. Brazilian regulators, accounting standard setters and banking sources cited by title and URL; no text copied. Regulated department: human review required for sensitive decisions.

| Skill EloNext | Referência (data) | Técnica aproveitada | Diferença mantida |
|---|---|---|---|
| `cash-flow-management` | Sebrae, *Planilha de fluxo de caixa*, *E-book Fluxo de Caixa*; CPC 03; IFRS, *IAS 7* (2026-12-14) | projeção de 13 semanas e saldo mínimo | caixa da empresa separado dos sócios |
| `accounts-receivable` | Sebrae, *E-book Fluxo de Caixa*; Planalto, *CDC*, *Código Civil* (2026-12-14) | aging e régua de cobrança | cobrança sem constrangimento e encargos só os contratados |
| `accounts-payable` | Sebrae, *E-book Fluxo de Caixa*; Febraban, *Golpe do falso boleto* (2026-12-14) | agenda por vencimento e alçada | quem lança não aprova |
| `bank-reconciliation` | Sebrae, *Planilha de fluxo de caixa*; CFC, *Contabilidade para PMEs* (2026-12-14) | conciliação linha a linha | pendências com responsável |
| `business-budgeting` | Sebrae, *E-book Fluxo de Caixa*, *Plano de Negócio* (2026-12-14) | orçado e realizado mensal | previsão revisada sem apagar o original |
| `income-statement-dre` | CFC, *Normas para PMEs*, *Contabilidade para PMEs*; CPC (2026-12-14) | DRE por competência | DRE gerencial conciliada com a contábil |
| `balance-sheet-analysis` | CFC, *Normas para PMEs*, *NBC TG completas* (2026-12-14) | leitura de ativo, passivo e PL | balanço oficial é do contador |
| `financial-ratios` | CFC, *Contabilidade para PMEs*; Sebrae (2026-12-14) | índices com fórmula escrita | mesma base entre períodos |
| `working-capital-cycle` | Sebrae, *E-book Fluxo de Caixa*; CFC (2026-12-14) | ciclo financeiro em dias | alavancas de prazo e estoque |
| `product-pricing-markup` | Sebrae, *Política de preços*; Receita Federal, *Reforma Tributária do Consumo* (2026-12-14) | markup divisor | impostos informados pelo contador |
| `cost-accounting` | CFC, *Contabilidade para PMEs*, *Normas para PMEs*; Sebrae (2026-12-14) | margem de contribuição e ponto de equilíbrio | rateio com critério declarado |
| `investment-appraisal` | Sebrae, *Plano de Negócio*; IFRS, *IAS 7* (2026-12-14) | VPL, TIR e payback descontado | só fluxos incrementais e sensibilidade |
| `tax-regime-planning` | Receita Federal, *Simples Nacional*, *Perguntas e Respostas*, *LC 123/2006*, *Reforma Tributária do Consumo* (2026-12-14) | comparação de regimes com premissas | decisão e parecer do contador |
| `electronic-invoicing` | Portal da NF-e; Portal da NFS-e, *Documentação técnica*; gov.br, *Emitir NFS-e* (2026-12-14) | homologação antes de produção e guarda do XML | códigos fiscais do contador |
| `business-credit-financing` | Banco Central, *Guia de excelência*, *Resolução 3.517 (CET)* (2026-12-14) | comparação pelo CET | parcela no cenário pessimista |
| `internal-financial-controls` | CGU, *Programa de Integridade Privada*; ISO 9001; Febraban (2026-12-14) | segregação de funções e alçadas | controles proporcionais ao porte |
| `monthly-financial-close` | CFC, *Contabilidade para PMEs*; CPC 03; Sebrae (2026-12-14) | calendário e checklist de fechamento | mês travado com registro de ajustes |
| `financial-statements-sme` | CFC, *Normas para PMEs*, *NBC TG 26 (R5)*; CPC 03 (2026-12-14) | conferências cruzadas entre demonstrações | assinatura do contador e aprovação dos sócios |
| `treasury-cash-investments` | FGC, *Sobre a garantia*; CVM, *Caderno Fundos de Investimento*; Sebrae (2026-12-14) | camadas de caixa e reserva | política aprovada pelos sócios, sem recomendação individual |
| `payment-fraud-prevention` | Banco Central, *Guia do MED*, *FAQ Pix*; Febraban, *Golpe do falso boleto*, *Dicas para pagar boletos* (2026-12-14) | confirmação por canal conhecido | MED acionado rápido e registro de ocorrência |

Licenças: documentação consultada como referência, sem reprodução de texto ou código.

## Fase 7.0 · IA: skills anteriores ao 6.0

Consultado em 2026-12-14 na auditoria 7.0. Skills criadas antes da expansão 6.0 que ainda não tinham linha de comparação. Fontes citadas por título e endereço, sem cópia de texto.

| Skill EloNext | Referência (data) | Técnica aproveitada | Diferença mantida |
|---|---|---|---|
| `agent-handoff` | AGENTS.md; Claude Code, *Memória*; Git, *git status* (2026-12-14) | registro curto com revisão e próximo passo | revisão conferida no Git, nunca de memória |
| `checkpoint-recovery` | Git, *git stash*, *git worktree*, *git status*; Stripe, *Idempotent requests* (2026-12-14) | preservar antes de mexer e repetir só o idempotente | efeito externo consultado no destino |
| `context-engineering` | OWASP, *LLM01 Prompt Injection*; Anthropic, *Effective context engineering*; Agent Skills (2026-12-14) | dados externos delimitados e hierarquia de instruções | teste de injeção obrigatório |
| `cross-agent-review` | Google, *Engineering practices: code review*; GitHub, *About pull request reviews*; OWASP, *Code Review Guide* (2026-12-14) | objeções com severidade e reprodução | conteúdo do diff tratado como dado |
| `multi-ai-orchestration` | Git, *git worktree*; Anthropic, *Multi-agent research system*; OpenAI, *Codex* (2026-12-14) | um dono por arquivo e worktree por agente | integração em ordem topológica e limpeza de worktrees |
| `token-optimization` | Agent Skills, divulgação progressiva; Anthropic, *Prompt caching*; Robertson e Zaragoza, *BM25 and Beyond* (2026-12-14) | carregar só o necessário e medir antes e depois | tokens só quando medidos pelo provedor |
| `udp-learn` | Agent Skills; SPDX; REUSE (FSFE), *Specifications* (2026-12-14) | exemplo mínimo genérico com licença por arquivo | técnica externa é hipótese até a fonte oficial |
| `udp-universal-v6` | AGENTS.md; Agent Skills; Agile Alliance, *Given-When-Then* (2026-12-14) | critérios observáveis antes de escolher skills | menor conjunto de skills por critério |

## Fase 7.0 · Software: skills anteriores ao 6.0

Consultado em 2026-12-14 na auditoria 7.0. Skills de engenharia criadas antes da expansão 6.0 que ainda não tinham linha de comparação.

| Skill EloNext | Referência (data) | Técnica aproveitada | Diferença mantida |
|---|---|---|---|
| `code-preservation` | Git, *git status*, *git diff*, *git add --patch* (2026-12-14) | estado inicial registrado e commit só do próprio trecho | proibição de comandos destrutivos sobre trabalho alheio |
| `project-preservation` | PostgreSQL, *Backup and Restore*; Firebase, *Export and import*; Android, *uses-sdk* (2026-12-14) | backup restaurado numa cópia e invariantes antes e depois | compatibilidade com clientes instalados |
| `root-cause-analysis` | Git, *git bisect*; Google SRE Book, *Effective Troubleshooting* (2026-12-14) | hipóteses refutáveis e bisect automático | bisect em worktree descartável |
| `technology-update-audit` | Node.js, *Previous releases*; Android, *Target API level requirements*; GitHub Advisory Database (2026-12-14) | calendário de suporte e prazos de plataforma com data | cada afirmação com fonte oficial e data de consulta |

## Fase 7.0 · Frontend: skills anteriores ao 6.0

Consultado em 2026-12-14 na auditoria 7.0. Skills de frontend criadas antes da expansão 6.0 que ainda não tinham linha de comparação.

| Skill EloNext | Referência (data) | Técnica aproveitada | Diferença mantida |
|---|---|---|---|
| `fullstack-development` | OpenAPI Specification; Playwright, *API testing*; OWASP, *Authorization Cheat Sheet* (2026-12-14) | fatia vertical com contrato e migração compatível | autorização sobre o recurso no servidor e cliente antigo testado |
| `interactive-portfolio` | W3C WAI, *Page structure*; MDN, *History API*; Three.js, *Picking* (2026-12-14) | índice HTML navegável e cena como melhoria progressiva | resultados nunca inventados e direito de uso das imagens |
| `professional-web-builder` | Google Search Central, *SEO starter guide* e *LocalBusiness*; MDN, *Structuring documents* (2026-12-14) | mapa do site raso e SEO técnico por página | pilha pelo menor custo de manutenção |
| `responsive-design` | MDN, *Container queries*; W3C, *WCAG 2.2 Reflow* e *Target Size (Minimum)*; web.dev, *Responsive images* (2026-12-14) | consultas ao contêiner e refluxo a 400% | verificação automática de rolagem lateral por largura |

## Fase 7.0 · Backend: skills anteriores ao 6.0

Consultado em 2026-12-14 na auditoria 7.0. Skills de backend criadas antes da expansão 6.0 que ainda não tinham linha de comparação.

| Skill EloNext | Referência (data) | Técnica aproveitada | Diferença mantida |
|---|---|---|---|
| `api-engineering` | OpenAPI 3.1; RFC 9457; RFC 9110; OWASP API Security Top 10 (2026-12-14) | contrato primeiro e erro problem+json | testes de contrato com consumidores |
| `backend-engineering` | microservices.io, *Transactional outbox*; AWS Builders' Library, *Timeouts, retries and backoff with jitter*; CloudEvents (2026-12-14) | outbox e retries com jitter | idempotência gravada na mesma transação |
| `saas-development` | PostgreSQL, *Row Security Policies*; OWASP, *Authorization Cheat Sheet*; Stripe, *Webhooks* (2026-12-14) | isolamento por tenant e cobrança por webhook | tenant só da sessão verificada no servidor |

## Fase 7.0 · Banco de dados: skill anterior ao 6.0

Consultado em 2026-12-14 na auditoria 7.0.

| Skill EloNext | Referência (data) | Técnica aproveitada | Diferença mantida |
|---|---|---|---|
| `database-architecture` | PostgreSQL, *Using EXPLAIN*, *CREATE INDEX*, *Explicit Locking* (2026-12-14) | restrições no banco e migração expand/contract | nunca apagar registros para a migração passar |

## Fase 7.0 · Design: skills anteriores ao 6.0

Consultado em 2026-12-14 na auditoria 7.0. Skills de design criadas antes da expansão 6.0 que ainda não tinham linha de comparação.

| Skill EloNext | Referência (data) | Técnica aproveitada | Diferença mantida |
|---|---|---|---|
| `advanced-ui-ux` | W3C WAI, *Form notifications*; NN/g, *Error-Message Guidelines* (2026-12-14) | estados por tela e envio único | duplicidade barrada também no servidor |
| `chat-design` | Google, *What is conversation design?* (guia legado); NN/g, *Chatbots* (2026-12-14) | intenções com exemplos e passagem para humano | o bot se apresenta como assistente e não confirma o que não aconteceu |
| `design-system` | Design Tokens Format Module 2025.10; MDN, *Using CSS custom properties* (2026-12-14) | três camadas de tokens e tema que troca só os semânticos | token global só com dois usos de mesma intenção |
| `image-brief` | web.dev, *Responsive images*; W3C WAI, *Alt decision tree* (2026-12-14) | composição que recorta bem em várias proporções | licença e autorização de imagem antes de publicar |
| `liquid-glass-design` | MDN, *backdrop-filter* e *prefers-reduced-transparency* (2026-12-14) | vidro como melhoria progressiva sobre fundo opaco | contraste medido no pior fundo |
| `typography-engineering` | web.dev, *Font best practices*; MDN, *size-adjust*; W3C, *Text Spacing* (2026-12-14) | reserva ajustada para evitar CLS | subset com latim estendido para português |
| `ui-ux-designer` | Android, *Make apps more accessible* (48dp); Apple HIG, *Layout*; W3C APG, *Toolbar* (2026-12-14) | controles primários sempre visíveis e encerrar separado | estados de mudo e câmera em texto, não só ícone |
| `visual-benchmarking` | Apple HIG; Material Design 3; NN/g, *Competitive Usability Evaluations* (2026-12-14) | matriz de critérios com evidência em captura | traduzir princípios, não copiar aparência |

## Fase 7.0 · Gráficos 3D e animação: skills anteriores ao 6.0

Consultado em 2026-12-14 na auditoria 7.0. Skills de gráficos criadas antes da expansão 6.0 que ainda não tinham linha de comparação.

| Skill EloNext | Referência (data) | Técnica aproveitada | Diferença mantida |
|---|---|---|---|
| `cinematic-scroll` | W3C, *Scroll-driven Animations*; GSAP, *ScrollTrigger*; WCAG 2.2, *Animation from Interactions* (2026-12-14) | conteúdo legível sem animação e efeitos locais em CSS | nunca interceptar roda, toque ou teclas |
| `gsap-motion` | GSAP, *gsap.matchMedia*, *useGSAP*, *Flip*, *Standard License* (2026-12-14) | escopo com limpeza automática e timeline com rótulos | estado final funcional sem JavaScript |
| `motion-performance` | Chrome DevTools, *Performance panel*; web.dev, *Animations guide*; Chrome, *Long Animation Frames* (2026-12-14) | classificar o custo dominante antes de mudar | uma mudança por vez com a mesma gravação |
| `parallax-engineering` | MDN, *Pointer events* e *prefers-reduced-motion*; web.dev, *Avoid layout thrashing* (2026-12-14) | um único quadro de escrita com valores armazenados | camadas decorativas separadas do conteúdo |
| `shader-development` | W3C, *WGSL*; Khronos, *GLSL ES 3.00*; MDN, *WebGL best practices* (2026-12-14) | provar o pipeline com cor constante e visualizar dados como cor | guardas numéricas contra NaN |
| `threejs-engineering` | Three.js, *Cleanup*, *GLTFLoader*, *Color management*; Khronos, *glTF Validator* (2026-12-14) | enquadramento por Box3 e descarte de recursos | pôster estático sem WebGL |
| `webgl-webgpu` | W3C, *WebGPU*; MDN, *webglcontextlost*; Khronos, *WebGL 2* (2026-12-14) | detecção real por adaptador e recuperação de contexto perdido | limite de tentativas na recuperação |

## Fase 7.0 · Mobile: skills anteriores ao 6.0

Consultado em 2026-12-14 na auditoria 7.0. Skills de mobile criadas antes da expansão 6.0 que ainda não tinham linha de comparação.

| Skill EloNext | Referência (data) | Técnica aproveitada | Diferença mantida |
|---|---|---|---|
| `android-engineer` | Android, *Save UI states*, *Foreground service types*, *Target API level requirements* (2026-12-14) | estado mínimo em SavedStateHandle e teste de morte do processo | targetSdk conferido na data (API 36 desde 31/08/2026) |
| `android-signing` | Android, *apksigner*, *zipalign*, *Sign your app*; Play, *Play App Signing* (2026-12-14) | verificar o certificado do APK instalado | keystore e senhas fora do Git e com backup |
| `android-updater` | Android, *In-app updates*, *PackageInstaller*; Play, *Device and Network Abuse* (2026-12-14) | In-App Updates na Play e certificado conferido fora dela | nunca baixar APK por conta própria em app da Play |
| `mobile-app-engineering` | Android, *Request runtime permissions*; Apple, *Managing your app’s life cycle*; Play, *Data safety* (2026-12-14) | ciclo de vida, permissões e requisitos de loja numa só revisão | sem aparelho, pendências declaradas |
| `udp-android-oauth-check` | Android, *Credential Manager*; Google, *Client authentication*, *Verify the ID token* (2026-12-14) | cliente OAuth por par pacote e SHA-1 | ID token validado no servidor |

## Fase 7.0 · Segurança: skills anteriores ao 6.0

Consultado em 2026-12-14 na auditoria 7.0. Skills de segurança criadas antes da expansão 6.0 que ainda não tinham linha de comparação.

| Skill EloNext | Referência (data) | Técnica aproveitada | Diferença mantida |
|---|---|---|---|
| `authentication-security` | RFC 9700 (OAuth 2.0 Security BCP); OWASP, *Authentication Cheat Sheet*; NIST SP 800-63B-4 (2026-12-14) | PKCE, state e nonce e sessão invalidada no servidor | comprimento de senha conforme MFA |
| `dependency-intelligence` | npm, *audit* e *explain*; OSV-Scanner v2; GitHub Advisory Database; SPDX (2026-12-14) | instalação isolada pelo lockfile e decisão com rollback | nunca forçar hash divergente nem peer dependencies |
| `security-audit` | OWASP ASVS, Top 10 e API Security Top 10 (2026-12-14) | casos positivos e negativos por fronteira | achado crítico em produção não é reproduzido além do necessário |
| `security-auditor` | GitHub Docs, *Secure use reference* e *GITHUB_TOKEN permissions*; OpenSSF Scorecard (2026-12-14) | diff classificado por risco, workflows primeiro | não aprovar partes não lidas |

## Fase 7.0 · Cloud: skills anteriores ao 6.0

Consultado em 2026-12-14 na auditoria 7.0. Skills de cloud criadas antes da expansão 6.0 que ainda não tinham linha de comparação.

| Skill EloNext | Referência (data) | Técnica aproveitada | Diferença mantida |
|---|---|---|---|
| `cloudflare-engineer` | MDN, *CORS*; Cloudflare, *CORS header proxy*; RFC 9457 (2026-12-14) | tabela de contrato executada contra o Worker local | consumidor sem código marcado como não verificado |
| `cost-optimization` | Firebase, *Pricing*; Cloudflare, *Workers pricing*; GitHub, *Actions billing*; Google Cloud, *Budgets* (2026-12-14) | modelo por unidade com cenários de pico e falha | nunca declarar custo zero sem preço atual |
| `deployment-engineering` | GitHub, *Deployment environments* e *OpenID Connect*; Firebase, *Hosting versions* (2026-12-14) | um build para vários ambientes e smoke tests | rollback conhecido antes do deploy |
| `firebase-engineering` | Firebase, *Test rules with the emulator*, *Rules are not filters*, *App Check* (2026-12-14) | tabela de acesso testada no emulador | regras e índices publicados só com autorização |
| `firebase-zero-cost` | Firebase, *Pricing*, *Firestore billing*, *Aggregation queries* (2026-12-14) | modelo de leituras por sessão com reconexões | alertas de orçamento alertam, não bloqueiam |
