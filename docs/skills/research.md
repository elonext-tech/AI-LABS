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
