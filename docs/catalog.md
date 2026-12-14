# EloNext • Índice por área / Topic index

[Como usar / How to use](ai-guide.md) · [Instalação / Install](library.md) · [Créditos / Credits](../upstream/README.md)

Use a busca do navegador. Confira a licença e os requisitos antes de executar uma ferramenta.
Search with your browser. Review license and requirements before running a tool.

## Análise de dados de produto

Recurso / Resource | Tipo / Type | Uso / Purpose
---|---|---
[pm-data-analytics](../upstream/pm-skills/pm-data-analytics/README.md) | plugins | Análise de dados de produto
[analyze-cohorts](../upstream/pm-skills/pm-data-analytics/commands/analyze-cohorts.md) | commands | Analisar coortes
[analyze-test](../upstream/pm-skills/pm-data-analytics/commands/analyze-test.md) | commands | Avaliar teste A/B
[write-query](../upstream/pm-skills/pm-data-analytics/commands/write-query.md) | commands | Escrever consulta SQL
[ab-test-analysis](../upstream/pm-skills/pm-data-analytics/skills/ab-test-analysis/SKILL.md) | skills | Experimentos A/B
[cohort-analysis](../upstream/pm-skills/pm-data-analytics/skills/cohort-analysis/SKILL.md) | skills | Retenção por coortes
[sql-queries](../upstream/pm-skills/pm-data-analytics/skills/sql-queries/SKILL.md) | skills | Consultas SQL

## Análise de dados e pesquisa de mercado

Recurso / Resource | Tipo / Type | Uso / Purpose
---|---|---
[Pesquisa competitiva](../skills/competitive-research/SKILL.md) | skills | Use para pesquisa de mercado e funcionalidades: comparar produtos concorrentes por tarefa do usuário, fontes datadas (URL, plano, região, versão), observação direta separada de alegação do fornecedor e inferência, mesma jornada com dados fictícios, matriz de recursos e preços, lacunas e prioridades com evidência, sem copiar interface ou código. Não use para medir desempenho técnico de apps de comunicação (competitive-benchmarking).
[Relatórios em planilhas](../skills/spreadsheet-report/SKILL.md) | skills | Use para montar relatórios em planilhas e CSV a partir de dados brutos: unidade, período e fuso, chave exclusiva e duplicados, política de nulos, tipos e formato brasileiro, agregações conferidas por cálculo independente, fórmulas em vez de valores colados, trilha de transformação e gráficos legíveis. Não use para extrair dados de PDFs (pdf-ocr).
[Research](../agents/udp_research.toml) | agents | Pesquisador de tecnologias. Consulte fontes primárias, versões, datas, suporte, licença, compatibilidade e preço.

## Automação e produtividade

Recurso / Resource | Tipo / Type | Uso / Purpose
---|---|---
[Leitura de PDFs e OCR](../skills/pdf-ocr/SKILL.md) | skills | Use para extrair texto, tabelas e campos de PDFs e documentos digitalizados: camada de texto primeiro (pdftotext, pypdf, pdfplumber), OCR só em páginas sem texto (Tesseract com idioma por), ordem de leitura e colunas, tabelas, conferência de acentos, números e valores monetários, marcação de campos incertos e proteção de dados pessoais. Não use para montar o relatório final em planilha (spreadsheet-report).

## Backend e APIs

Recurso / Resource | Tipo / Type | Uso / Purpose
---|---|---
[Contratos de API](../skills/api-engineering/SKILL.md) | skills | Use para projetar, consumir ou evoluir contratos de API (REST/HTTP, eventos, RPC): OpenAPI, recursos e métodos, códigos de status, formato de erro problem+json, paginação por cursor, filtros, idempotência, limites de taxa (429), versionamento, mudanças incompatíveis (breaking changes), descontinuação e testes de contrato com consumidores. Não use só para o contrato de um Worker Cloudflare (cloudflare-engineer).
[Serviços, filas e consistência](../skills/backend-engineering/SKILL.md) | skills | Use para serviços de domínio, filas e jobs assíncronos: invariantes, transações curtas, idempotência por chave, outbox transacional, retries com backoff exponencial e jitter, timeouts, dead-letter queue, entrega pelo menos uma vez, concorrência e observabilidade por id de operação. Não use para desenhar o contrato público da API (api-engineering) nem para modelagem de banco (database-architecture).
[SaaS multi-inquilino](../skills/saas-development/SKILL.md) | skills | Use para sistemas SaaS multi-inquilino (B2B): organizações e isolamento por tenant (coluna tenant_id, row-level security ou esquema), papéis e permissões, convites com validade e uso único, troca de organização, limites de uso e cotas atômicas, cobrança e planos, auditoria e exportação. Não use para login e sessão em si (authentication-security).
[Backend](../agents/udp_backend.toml) | agents | Engenheiro back-end. Defina validação e autorização no servidor.

## Banco de dados

Recurso / Resource | Tipo / Type | Uso / Purpose
---|---|---
[Modelagem e migrações de banco](../skills/database-architecture/SKILL.md) | skills | Use para modelar dados e mudar esquemas com segurança em bancos relacionais (PostgreSQL, MySQL, SQLite) e documentais: entidades, chaves, restrições, índices compostos e EXPLAIN, transações e isolamento, migrações expand/contract sem bloquear tabelas (CREATE INDEX CONCURRENTLY), backfill em lotes, backup e restauração testados. Não use para regras e índices do Firestore (firebase-engineering).
[Database](../agents/udp_database.toml) | agents | Especialista em banco de dados. Revise invariantes, índices e concorrência.

## Cibersegurança defensiva

Recurso / Resource | Tipo / Type | Uso / Purpose
---|---|---
[Autenticação e sessão](../skills/authentication-security/SKILL.md) | skills | Use para implementar ou revisar login, cadastro, OAuth/OIDC (authorization code com PKCE, state, nonce), login social, sessões em cookie (HttpOnly, Secure, SameSite), tokens e renovação, hash de senha (Argon2id, scrypt, bcrypt), MFA e passkeys, recuperação de conta, limite de tentativas e mensagens que não revelam contas. Não use para a revisão de segurança geral (security-audit).
[Avaliação de dependências](../skills/dependency-intelligence/SKILL.md) | skills | Use para decidir adicionar, atualizar ou remover uma dependência: necessidade real, origem e nome exato (typosquatting), licença da versão, manutenção e changelog, avisos de segurança (CVE, GHSA, OSV, npm audit, pip-audit), dependências transitivas, scripts de instalação, lockfile, SBOM e teste isolado. Não use para auditar versões e fim de suporte do stack inteiro (technology-update-audit).
[Revisão defensiva de segurança](../skills/security-audit/SKILL.md) | skills | Use para revisar a segurança de uma aplicação ou funcionalidade durante o desenvolvimento: modelagem de ameaças, autorização, autenticação, validação, XSS, CSRF, SSRF, injeção, upload, segredos, dados pessoais, cabeçalhos e dependências, com casos positivos e negativos. Não use para revisar só o diff de uma entrega e seus workflows (security-auditor).
[Auditoria de segurança de uma entrega](../skills/security-auditor/SKILL.md) | skills | Use para auditar a segurança de uma entrega específica (PR ou diff autorizado): código alterado, permissões de GitHub Actions, pull_request_target, ações sem SHA fixo, segredos em logs, origem de instaladores e dependências novas. Não use para revisar o sistema inteiro (security-audit) nem para varrer o índice ou o histórico Git (release-check).
[Security](../agents/udp_security.toml) | agents | Especialista em segurança. Revise o diff defensivamente, autorização, sessões, validação e proteção de segredos.

## Cloud

Recurso / Resource | Tipo / Type | Uso / Purpose
---|---|---
[check](../.github/workflows/check.yml) | workflows | Fluxo de trabalho no GitHub Actions.
[codeql](../.github/workflows/codeql.yml) | workflows | Fluxo de trabalho no GitHub Actions.
[discovery](../.github/workflows/discovery.yml) | workflows | Fluxo de trabalho no GitHub Actions.

## Cloud e infraestrutura

Recurso / Resource | Tipo / Type | Uso / Purpose
---|---|---
[Contrato entre Worker e clientes](../skills/cloudflare-engineer/SKILL.md) | skills | Use para validar o contrato HTTP entre um Worker Cloudflare e seus clientes (web, app, painel): métodos, rotas, autenticação, códigos de erro, CORS e preflight, timeouts e compatibilidade entre versões. Não use para configuração, bindings, cache, custo ou deploy (cloudflare-engineering).
[Cloudflare Workers e Pages](../skills/cloudflare-engineering/SKILL.md) | skills | Use para criar, configurar ou revisar Cloudflare Workers e Pages: wrangler.jsonc/toml, compatibility_date, bindings (KV, D1, R2, Durable Objects, Queues), segredos, cache de borda, ambientes, observabilidade, limites e custo. Não use para comparar só o contrato HTTP entre o Worker e seus clientes (cloudflare-engineer).
[Otimização de custos](../skills/cost-optimization/SKILL.md) | skills | Use para estimar e reduzir custos de nuvem e serviços (Firebase, Cloudflare, AWS, GCP, GitHub Actions, APIs pagas): unidade cobrada, custo por usuário ou requisição, cenários normal, pico e falha, cotas, egress, armazenamento e retenção, cache, lotes, alertas de orçamento e comparação antes de adotar um serviço. Não use só para leituras do Firestore (firebase-zero-cost).
[Implantação e rollback](../skills/deployment-engineering/SKILL.md) | skills | Use para publicar sites, apps e serviços com segurança: pipeline de CI/CD, ambientes de staging e produção com aprovação, variáveis e segredos por ambiente, build único promovido, migrações compatíveis, smoke tests após o deploy, cache e invalidação, monitoramento e rollback para a versão anterior (GitHub Pages, Firebase Hosting, Cloudflare, servidores). Não use para gerar o pacote (release-engineering).
[Firebase em ambiente isolado](../skills/firebase-engineering/SKILL.md) | skills | Use para criar ou alterar Firebase com segurança: Firestore (modelo, consultas, índices), Security Rules com request.auth e validação de campos, testes de regras no Emulator Suite com @firebase/rules-unit-testing, Firebase Auth e custom claims, App Check, Cloud Functions com autorização no handler e Admin SDK, sem tocar em dados reais. Não use para reduzir leituras e custo no plano gratuito (firebase-zero-cost).
[Firebase dentro da cota](../skills/firebase-zero-cost/SKILL.md) | skills | Use para manter apps Firebase dentro da cota gratuita (plano Spark) ou baixar a conta no Blaze: contar leituras por sessão, listeners onSnapshot e reconexões, paginação com limit(), cache offline, agregações count() e sum(), documentos de resumo, Hosting e Storage, alertas de orçamento e uso no console. Não use para regras de segurança e funções (firebase-engineering).
[Infrastructure](../agents/udp_infrastructure.toml) | agents | Engenheiro de infraestrutura. Revise CI, permissões mínimas, variáveis por nome, custos e rollback.

## Comunicação e transmissão digital

Recurso / Resource | Tipo / Type | Uso / Purpose
---|---|---
[Benchmark de apps de comunicação](../skills/competitive-benchmarking/SKILL.md) | skills | Use para comparar o desempenho do seu app de comunicação (chamada, vídeo, mensagens) com concorrentes em condições iguais: mesmos aparelhos, rede controlada, mídia e duração, várias repetições, métricas observáveis (tempo para conectar, latência boca-a-ouvido, recuperação de perda, CPU e bateria), mediana e percentis, respeitando termos de uso. Não use para pesquisa de mercado e funcionalidades (competitive-research).
[Grade de transmissões](../skills/multi-stream-rendering/SKILL.md) | skills | Use para renderizar grades com muitos vídeos (reuniões, câmeras, transmissões): chave estável por fonte, um elemento por track com srcObject, sem recriar ao reordenar, pausar ou reduzir o que não está visível com IntersectionObserver, simulcast e camadas por tamanho do tile, limites de decodificação e memória, e liberação de tracks encerradas. Não use para conexão (webrtc-engineer).
[Desempenho de mídia em tempo real](../skills/performance-engineer/SKILL.md) | skills | Use para diagnosticar desempenho de mídia em chamadas WebRTC: quadros perdidos, congelamentos, FPS, jitter, perda de pacotes, limitação por CPU ou banda, medidos com getStats em deltas por intervalo. Não use para páginas lentas ou Core Web Vitals (performance-engineering) nem para falha de conexão ICE (webrtc-engineer).
[WebRTC: sinalização e conectividade](../skills/webrtc-engineer/SKILL.md) | skills | Use para diagnosticar e construir chamadas de vídeo e voz WebRTC que não conectam, caem ou não reconectam: sinalização e oferta/resposta, ICE, STUN e TURN (UDP, TCP e TLS 443), candidatos e pares, NAT e firewall corporativo, restartIce, codecs, getStats e chrome://webrtc-internals. Não use para qualidade de vídeo numa chamada já conectada (performance-engineer) nem para a interface (ui-ux-designer).

## Descoberta de produto

Recurso / Resource | Tipo / Type | Uso / Purpose
---|---|---
[pm-product-discovery](../upstream/pm-skills/pm-product-discovery/README.md) | plugins | Descoberta de produto
[brainstorm](../upstream/pm-skills/pm-product-discovery/commands/brainstorm.md) | commands | Gerar ideias
[discover](../upstream/pm-skills/pm-product-discovery/commands/discover.md) | commands | Descobrir oportunidades
[interview](../upstream/pm-skills/pm-product-discovery/commands/interview.md) | commands | Preparar entrevista
[setup-metrics](../upstream/pm-skills/pm-product-discovery/commands/setup-metrics.md) | commands | Definir métricas
[triage-requests](../upstream/pm-skills/pm-product-discovery/commands/triage-requests.md) | commands | Classificar pedidos
[analyze-feature-requests](../upstream/pm-skills/pm-product-discovery/skills/analyze-feature-requests/SKILL.md) | skills | Solicitações de recursos
[brainstorm-experiments-existing](../upstream/pm-skills/pm-product-discovery/skills/brainstorm-experiments-existing/SKILL.md) | skills | Experimentos com produtos existentes
[brainstorm-experiments-new](../upstream/pm-skills/pm-product-discovery/skills/brainstorm-experiments-new/SKILL.md) | skills | Experimentos com novos produtos
[brainstorm-ideas-existing](../upstream/pm-skills/pm-product-discovery/skills/brainstorm-ideas-existing/SKILL.md) | skills | Ideias para produtos existentes
[brainstorm-ideas-new](../upstream/pm-skills/pm-product-discovery/skills/brainstorm-ideas-new/SKILL.md) | skills | Ideias para novos produtos
[identify-assumptions-existing](../upstream/pm-skills/pm-product-discovery/skills/identify-assumptions-existing/SKILL.md) | skills | Hipóteses sobre produtos existentes
[identify-assumptions-new](../upstream/pm-skills/pm-product-discovery/skills/identify-assumptions-new/SKILL.md) | skills | Hipóteses sobre novos produtos
[interview-script](../upstream/pm-skills/pm-product-discovery/skills/interview-script/SKILL.md) | skills | Roteiro de entrevista
[metrics-dashboard](../upstream/pm-skills/pm-product-discovery/skills/metrics-dashboard/SKILL.md) | skills | Painel de métricas
[opportunity-solution-tree](../upstream/pm-skills/pm-product-discovery/skills/opportunity-solution-tree/SKILL.md) | skills | Árvore de oportunidades e soluções
[prioritize-assumptions](../upstream/pm-skills/pm-product-discovery/skills/prioritize-assumptions/SKILL.md) | skills | Priorização de hipóteses
[prioritize-features](../upstream/pm-skills/pm-product-discovery/skills/prioritize-features/SKILL.md) | skills | Priorização de funcionalidades
[summarize-interview](../upstream/pm-skills/pm-product-discovery/skills/summarize-interview/SKILL.md) | skills | Síntese de entrevistas

## Desenvolvimento mobile

Recurso / Resource | Tipo / Type | Uso / Purpose
---|---|---
[Ciclo de vida Android](../skills/android-engineer/SKILL.md) | skills | Use para problemas de ciclo de vida e estado em apps Android nativos (Kotlin/Java): Activity e Fragment em rotação, morte do processo, ViewModel e SavedStateHandle, serviços em primeiro plano com foregroundServiceType, permissões por nível de API, WorkManager, targetSdk exigido pela Play e testes com adb. Não use para app multiplataforma em geral (mobile-app-engineering) nem para assinatura (android-signing).
[Assinatura Android](../skills/android-signing/SKILL.md) | skills | Use para assinar e verificar APK e AAB: keystore e chave de upload, Play App Signing, esquemas de assinatura v1 a v4, zipalign antes de apksigner, apksigner verify --print-certs, impressões SHA-256 e SHA-1, rotação de chave, backup seguro e diagnóstico de 'upload key does not match' ou falha de atualização por certificado diferente. Não use para login Google (udp-android-oauth-check).
[Atualizações de apps Android](../skills/android-updater/SKILL.md) | skills | Use para atualizações de apps Android: In-App Updates da Play para apps distribuídos pela loja, ou atualização de APK fora da loja com versionCode crescente, minSdk, download HTTPS, SHA-256, certificado igual, PackageInstaller, REQUEST_INSTALL_PACKAGES e confirmação do usuário. Não use para assinatura (android-signing) nem para publicar na loja (release-manager).
[Aplicativos móveis](../skills/mobile-app-engineering/SKILL.md) | skills | Use para desenvolver, testar e publicar apps móveis nativos ou multiplataforma (Android, iOS, Flutter, React Native, Capacitor): versões de SDK, ciclo de vida, permissões, armazenamento seguro, offline, deep links, notificações, acessibilidade, testes em aparelho real e requisitos de loja (targetSdk, privacidade, Data safety, App Privacy). Não use para detalhes nativos do Android (android-engineer).
[Login com Google no Android](../skills/udp-android-oauth-check/SKILL.md) | skills | Use quando o login com Google no Android falha (DEVELOPER_ERROR, código 10, NoCredentialException ou só no build da loja): extrair pacote e SHA-1/SHA-256 do APK instalado, comparar com os clientes OAuth Android no Google Cloud ou Firebase, considerar Play App Signing e debug, conferir o ID do cliente web usado como serverClientId e migrar para Credential Manager. Não use para assinar o app (android-signing).

## Design e experiência do usuário

Recurso / Resource | Tipo / Type | Uso / Purpose
---|---|---
[Acessibilidade aplicada](../skills/accessibility-engineering/SKILL.md) | skills | Use para auditar e corrigir barreiras de acessibilidade em interfaces web segundo a WCAG 2.2 AA: semântica, nome acessível, teclado e foco, diálogos e menus (ARIA APG), contraste, alvos de toque, refluxo, mensagens de erro, movimento reduzido e leitores de tela. Não use para layout responsivo em geral (responsive-design) nem para redesenho visual (premium-web-design).
[Fluxos e interação](../skills/advanced-ui-ux/SKILL.md) | skills | Use para melhorar fluxos e interações em que usuários desistem, erram ou repetem ações: mapa de tarefa e funil, estados (vazio, carregando, erro, sucesso), mensagens de erro úteis, prevenção de envio duplicado, desfazer, confirmação de ações destrutivas, foco, textos de interface e teste de usabilidade. Não use para identidade visual (premium-web-design) nem para controles de chamada (ui-ux-designer).
[Design de conversas](../skills/chat-design/SKILL.md) | skills | Use para desenhar a conversa de um chatbot ou assistente: intenções e exemplos, contexto mínimo, perguntas de esclarecimento, confirmação antes de ações, cancelamento e correção, falhas e fallback, passagem para atendimento humano, tom, privacidade e conversas de teste. Não use para a engenharia de prompts e contexto do modelo (context-engineering).
[Sistema de design](../skills/design-system/SKILL.md) | skills | Use para criar ou consolidar um sistema de design: inventário de valores, tokens primitivos e semânticos (cor, tipo, espaço, raio, sombra, movimento) em CSS custom properties ou formato DTCG, temas claro e escuro, componentes com variantes e estados, documentação e migração gradual dos consumidores. Não use para criar a direção visual do zero (premium-web-design).
[Briefing de imagem](../skills/image-brief/SKILL.md) | skills | Use para preparar o briefing de uma imagem (foto, ilustração ou geração por IA): objetivo, onde aparece, proporções e recortes, assunto, luz, composição, espaço para texto, estilo de marca, referências, direitos e licença, texto alternativo, formatos e tamanhos de exportação. Não use para editar ou otimizar arquivos já prontos (performance-engineering).
[Vidro e superfícies translúcidas](../skills/liquid-glass-design/SKILL.md) | skills | Use para criar superfícies translúcidas, vidro fosco ou material refrativo legíveis: backdrop-filter com @supports e fallback opaco, contraste sobre fundos extremos, prefers-reduced-transparency e forced-colors, custo de composição na GPU e, para refração real em 3D, MeshPhysicalMaterial com transmission. Não use para o visual completo do site (premium-web-design).
[Direção visual para web](../skills/premium-web-design/SKILL.md) | skills | Use para definir ou refazer a direção visual de um site ou app com identidade própria e acabamento profissional: briefing, plano de tokens (cor, tipo, grade, espaço), hierarquia, composição, imagens, movimento contido e crítica por capturas, evitando a aparência genérica de página gerada. Não use para implementar componentes (frontend-engineering) nem para consolidar tokens existentes (design-system).
[Tipografia e leitura](../skills/typography-engineering/SKILL.md) | skills | Use para escolher, carregar e ajustar fontes web e a leitura: escala tipográfica fluida com clamp(), medida e entrelinha, WOFF2, subset com acentos, preload, font-display, fonte de reserva com size-adjust para evitar CLS, fontes variáveis, licença e espaçamento WCAG. Não use para a direção visual completa (premium-web-design).
[Interface de chamadas](../skills/ui-ux-designer/SKILL.md) | skills | Use para desenhar a tela e os controles de chamadas de vídeo e áudio: microfone, câmera, alto-falante, compartilhar tela, encerrar, estados (conectando, sem rede, mudo, reconectando), alvos de toque, layout em retrato e paisagem, picture-in-picture, teclado e leitor de tela. Não use para fluxos gerais de formulário (advanced-ui-ux) nem para a parte técnica da mídia (webrtc-engineer).
[Comparação visual de referências](../skills/visual-benchmarking/SKILL.md) | skills | Use para estudar referências visuais e de interface antes de decidir uma direção: escolha de referências pertinentes, capturas no mesmo estado e viewport, matriz de critérios (hierarquia, tipografia, navegação, feedback, acessibilidade, movimento), padrões observados e tradução em decisões autorais, respeitando direitos. Não use para pesquisa de mercado ou preços (competitive-research).
[Accessibility](../agents/udp_accessibility.toml) | agents | Especialista em acessibilidade. Percorra o fluxo por teclado, verifique foco, nomes, contraste, zoom e redução de movimento.
[Ux](../agents/udp_ux.toml) | agents | Designer UI/UX. Mapeie a tarefa principal, hierarquia, estados e fricção.

## Documentos e carreira

Recurso / Resource | Tipo / Type | Uso / Purpose
---|---|---
[pm-toolkit](../upstream/pm-skills/pm-toolkit/README.md) | plugins | Documentos e carreira
[draft-nda](../upstream/pm-skills/pm-toolkit/commands/draft-nda.md) | commands | Preparar minuta de confidencialidade
[privacy-policy](../upstream/pm-skills/pm-toolkit/commands/privacy-policy.md) | commands | Preparar minuta de privacidade
[proofread](../upstream/pm-skills/pm-toolkit/commands/proofread.md) | commands | Revisar texto
[review-resume](../upstream/pm-skills/pm-toolkit/commands/review-resume.md) | commands | Revisar currículo
[tailor-resume](../upstream/pm-skills/pm-toolkit/commands/tailor-resume.md) | commands | Adaptar currículo
[draft-nda](../upstream/pm-skills/pm-toolkit/skills/draft-nda/SKILL.md) | skills | Minuta de confidencialidade
[grammar-check](../upstream/pm-skills/pm-toolkit/skills/grammar-check/SKILL.md) | skills | Revisão gramatical
[privacy-policy](../upstream/pm-skills/pm-toolkit/skills/privacy-policy/SKILL.md) | skills | Minuta de política de privacidade
[review-resume](../upstream/pm-skills/pm-toolkit/skills/review-resume/SKILL.md) | skills | Revisão de currículo

## Educação

Recurso / Resource | Tipo / Type | Uso / Purpose
---|---|---
[Plano de aula](../skills/lesson-design/SKILL.md) | skills | Use para montar aulas, cursos e tutoriais: objetivo observável (o aluno será capaz de...), pré-requisitos, exemplo resolvido, prática guiada e independente, tempo por etapa, erros comuns esperados, avaliação alinhada ao objetivo com rubrica e acessibilidade do material. Não use para artigos de blog (blog-editor).

## Engenharia

Recurso / Resource | Tipo / Type | Uso / Purpose
---|---|---
[codebase-design](../upstream/engineering/skills/engineering/codebase-design/SKILL.md) | skills | Comparar interfaces de módulos
[domain-modeling](../upstream/engineering/skills/engineering/domain-modeling/SKILL.md) | skills | Definir vocabulário e decisões de domínio
[tdd](../upstream/engineering/skills/engineering/tdd/SKILL.md) | skills | Criar testes antes da implementação

## Engenharia de software

Recurso / Resource | Tipo / Type | Uso / Purpose
---|---|---
[Preservação de código](../skills/code-preservation/SKILL.md) | skills | Use ao editar código existente sem perder trabalho: registrar git status, diff e revisão antes, preservar mudanças do usuário e de outros agentes, testes de caracterização, edição mínima no escopo, contratos públicos mantidos, git diff --check e diff final explicável linha a linha com rollback só da sua mudança. Não use para dados, migrações e versões do app em produção (project-preservation).
[Preservação de aplicativos](../skills/project-preservation/SKILL.md) | skills | Use ao mudar um app que já tem usuários e dados: inventário do que precisa sobreviver (dados, contas, login, URLs, formatos, versões antigas do app), invariantes, backup e restauração testados, migrações reversíveis, compatibilidade com clientes instalados e plano de rollback sem perda de dados. Não use para a edição de código em si (code-preservation).
[Análise de causa raiz](../skills/root-cause-analysis/SKILL.md) | skills | Use quando algo falha e a causa não é óbvia: reproduzir com entrada mínima, linha do tempo, separar sintoma de causa, primeira divergência entre fronteiras, hipóteses refutáveis testadas uma variável por vez, logs correlacionados, git bisect, causa raiz demonstrada e teste de regressão que falha pelo motivo original. Não use para escrever a suíte de testes (automated-testing).
[Auditoria de atualização tecnológica](../skills/technology-update-audit/SKILL.md) | skills | Use para auditar se o stack está atual e suportado: inventário de versões (runtime, frameworks, SDKs, APIs de plataforma), fim de vida (EOL) e LTS, notas de versão e breaking changes, exigências de lojas e plataformas, fontes oficiais com data de consulta, plano de migração priorizado com teste e rollback. Não use para decidir um pacote específico (dependency-intelligence).
[Architecture](../agents/udp_architecture.toml) | agents | Arquiteto e planejador de engenharia de software. Transforma requisitos em plano verificável: fronteiras, contratos, decisões registradas, migração incremental, confiabilidade e dívida técnica, sem editar código.
[Review](../agents/udp_review.toml) | agents | Auditor independente de engenharia de software. Lê a especificação, o plano e o diff sem alterá-los e decide com evidências: regressões, contratos quebrados, riscos de concorrência, erros e dívida nova.
[Software Engineer](../agents/software_engineer.toml) | agents | Executor de engenharia de software. Implementa o plano aprovado em passos pequenos: refatoração segura, migração incremental, tipos, análise estática, erros, concorrência, CLI e API de biblioteca, com testes e evidências.
[Refatoração segura](../skills/safe-refactoring/SKILL.md) | skills | Use para melhorar a estrutura de código existente sem mudar o comportamento: identificar o cheiro de código (code smell), escolher refatorações nomeadas do catálogo (extrair função, mover, renomear, substituir condicional), rede de testes de caracterização antes, passos pequenos com teste e commit a cada passo, ferramentas de refatoração da IDE, mudança paralela (expand/contract) para interfaces usadas por muitos e separação entre refatorar e mudar funcionalidade. Não use para preservar edições de outras pessoas durante uma alteração (code-preservation).
[Migração de legado](../skills/legacy-migration/SKILL.md) | skills | Use para substituir um sistema ou módulo legado aos poucos, sem reescrita total (big bang): mapa de capacidades e costuras, fachada ou proxy na frente do legado, padrão strangler fig, branch by abstraction, execução paralela com comparação de resultados (paridade), migração de dados por fatias, critério de corte por capacidade, desativação do legado e rollback por roteamento. Não use para atualizar versões de frameworks (technology-update-audit) nem para mudanças de esquema e dados de um app em uso (project-preservation).
[Engenharia de requisitos](../skills/requirements-engineering/SKILL.md) | skills | Use para transformar pedidos vagos em requisitos verificáveis de software: partes interessadas (stakeholders) e problema, requisitos funcionais e não funcionais mensuráveis, critérios de aceite em cenários Dado/Quando/Então, remoção de termos ambíguos, priorização (MoSCoW), fora do escopo explícito, rastreabilidade até testes e controle de mudanças nos requisitos. Não use para transformar um pedido em plano de execução com as skills da biblioteca (udp-universal-v6).
[Registros de decisão de arquitetura](../skills/architecture-decision-records/SKILL.md) | skills | Use para registrar decisões de arquitetura com registros curtos e versionados (ADR): quando uma decisão merece registro, contexto e forças, alternativas consideradas, decisão, consequências positivas e negativas, status (proposta, aceita, substituída), numeração e imutabilidade, ligação com código e revisão periódica. Não use para escolher o estilo de arquitetura em si (software-architecture) nem para registrar o progresso de tarefas entre agentes (agent-handoff).
[Arquitetura de software](../skills/software-architecture/SKILL.md) | skills | Use para escolher ou avaliar a arquitetura de um sistema: atributos de qualidade priorizados (desempenho, disponibilidade, modificabilidade, custo), estilos e seus trade-offs (monólito modular, camadas, hexagonal/ports and adapters, microsserviços, orientado a eventos, web-fila-worker), tamanho da equipe e operação, diagramas C4, riscos e fitness functions que verificam a arquitetura no CI. Não use para fronteiras internas entre módulos (modular-design) nem para falhas entre serviços distribuídos (distributed-systems-design).
[Projeto modular](../skills/modular-design/SKILL.md) | skills | Use para organizar o código em módulos com fronteiras claras: alta coesão e baixo acoplamento, interface pública pequena por módulo, encapsulamento do interno, regra de dependência (domínio não depende de infraestrutura), eliminação de dependência circular, verificação automática com import-linter, dependency-cruiser ou ArchUnit e métricas de acoplamento. Não use para escolher o estilo de arquitetura do sistema (software-architecture) nem para modelar o domínio do negócio (domain-driven-design).
[Projeto de sistemas distribuídos](../skills/distributed-systems-design/SKILL.md) | skills | Use para projetar a interação entre serviços que falham de forma independente: modelo de consistência (forte ou eventual), partição de rede e o que o sistema faz nela, sagas com transações compensatórias (orquestração ou coreografia), timeout em toda chamada remota, retries limitados em uma só camada com backoff e jitter, circuit breaker, idempotência e entrega pelo menos uma vez, relógios não confiáveis e testes de falha. Não use para implementar uma fila ou job específico (backend-engineering) nem para escolher o estilo de arquitetura (software-architecture).
[Engenharia de confiabilidade](../skills/reliability-engineering/SKILL.md) | skills | Use para tornar a confiabilidade de um serviço mensurável e gerenciável (SRE): jornadas críticas, SLI e SLO com janela, orçamento de erro e política quando ele acaba, alertas por taxa de consumo do orçamento em vez de sintomas internos, plantão (on-call) sustentável com runbook, postmortem sem culpa com ações rastreadas e redução de trabalho repetitivo (toil). Não use para publicar versões (deployment-engineering) nem para investigar uma falha específica (root-cause-analysis).
[Gestão de dívida técnica](../skills/technical-debt-management/SKILL.md) | skills | Use para tornar a dívida técnica visível e decidir o que pagar: inventário com local, sintoma e custo, juros medidos (tempo extra, defeitos, incidentes), pontos quentes por frequência de mudança (churn) cruzada com complexidade, classificação deliberada ou inadvertida, priorização por custo de atraso, orçamento fixo de capacidade e acompanhamento antes e depois. Não use para executar a refatoração (safe-refactoring) nem para atualizar versões do stack (technology-update-audit).
[Projeto orientado a domínio](../skills/domain-driven-design/SKILL.md) | skills | Use para modelar um domínio de negócio complexo no código: linguagem ubíqua com especialistas, contextos delimitados (bounded contexts) e mapa de contextos, agregados que protegem invariantes, entidades e objetos de valor, eventos de domínio, event storming para descobrir o fluxo e tradução nas fronteiras (anticorrupção). Não use para regras técnicas de dependência entre pastas (modular-design) nem para CRUD simples sem regras de negócio.
[Análise estática](../skills/static-analysis/SKILL.md) | skills | Use para adotar linters e análise estática sem paralisar a equipe: escolher ferramentas pela linguagem (Ruff, ESLint, Semgrep, CodeQL), começar com regras de alto sinal, linha de base (baseline) para problemas existentes e bloqueio só do código novo, supressões justificadas no próprio código, tratamento de falsos positivos, execução local e no CI com SARIF e revisão periódica das regras. Não use para auditar a segurança de uma entrega (security-auditor) nem para verificação de tipos (type-system-adoption).
[Adoção de sistema de tipos](../skills/type-system-adoption/SKILL.md) | skills | Use para adotar verificação de tipos de forma gradual em código existente: TypeScript a partir de JavaScript (allowJs, checkJs, noImplicitAny, strict por etapas), mypy ou Pyright em Python, começar pelos módulos mais importados, any e ignore registrados e decrescentes, declarações e stubs para bibliotecas, validação em tempo de execução nas fronteiras e cobertura de tipos no CI. Não use para linters e regras de padrão (static-analysis).
[Projeto de tratamento de erros](../skills/error-handling-design/SKILL.md) | skills | Use para projetar como um sistema trata erros: taxonomia (erro de entrada, regra de negócio, dependência, defeito), recuperável ou não, exceção versus tipo Result ou código de erro conforme a linguagem, contexto e causa encadeados, tratamento só na fronteira que pode decidir, nunca engolir erro, mensagem ao usuário separada do detalhe técnico, mapeamento para HTTP e logs e testes dos caminhos de erro. Não use para o formato público de erro de uma API (api-engineering) nem para investigar uma falha (root-cause-analysis).
[Engenharia de concorrência](../skills/concurrency-engineering/SKILL.md) | skills | Use para código concorrente correto em threads, processos ou async/await: identificar estado compartilhado, condição de corrida (race condition) e verificação-depois-ação, preferir imutabilidade e passagem de mensagens, locks com ordem fixa contra deadlock, operações atômicas, limite de concorrência (semáforo), cancelamento e timeout, tarefas estruturadas e detectores (ThreadSanitizer, race detector) em testes de estresse. Não use para isolamento de transações no banco (database-architecture) nem para consistência entre serviços (distributed-systems-design).
[Projeto de ferramentas de linha de comando](../skills/cli-tool-design/SKILL.md) | skills | Use para criar ou revisar ferramentas de linha de comando para pessoas e para automação: subcomandos e flags consistentes, --help com exemplos, código de saída zero só em sucesso, dados em stdout e mensagens em stderr, --json para saída legível por máquina, detecção de TTY, modo não interativo (--no-input) para CI, --dry-run e confirmação para ações destrutivas, configuração por flag, variável de ambiente e arquivo com precedência clara. Não use para ferramentas que agentes de IA chamam (agent-tool-design).
[Projeto de API de biblioteca](../skills/library-api-design/SKILL.md) | skills | Use para projetar e evoluir a API pública de uma biblioteca, SDK ou pacote: superfície pública mínima e explícita, nomes e padrões consistentes, versionamento semântico (semver), detecção automática de mudanças incompatíveis (breaking changes) com relatório de API, descontinuação com aviso e prazo, compatibilidade de versões da linguagem, changelog e guia de migração. Não use para APIs HTTP de serviços (api-engineering) nem para empacotar e publicar o artefato (release-engineering).

## Entrada no mercado

Recurso / Resource | Tipo / Type | Uso / Purpose
---|---|---
[pm-go-to-market](../upstream/pm-skills/pm-go-to-market/README.md) | plugins | Entrada no mercado
[battlecard](../upstream/pm-skills/pm-go-to-market/commands/battlecard.md) | commands | Comparar alternativas
[growth-strategy](../upstream/pm-skills/pm-go-to-market/commands/growth-strategy.md) | commands | Planejar crescimento
[plan-launch](../upstream/pm-skills/pm-go-to-market/commands/plan-launch.md) | commands | Organizar lançamento
[beachhead-segment](../upstream/pm-skills/pm-go-to-market/skills/beachhead-segment/SKILL.md) | skills | Segmento inicial
[competitive-battlecard](../upstream/pm-skills/pm-go-to-market/skills/competitive-battlecard/SKILL.md) | skills | Ficha competitiva
[growth-loops](../upstream/pm-skills/pm-go-to-market/skills/growth-loops/SKILL.md) | skills | Ciclos de crescimento
[gtm-motions](../upstream/pm-skills/pm-go-to-market/skills/gtm-motions/SKILL.md) | skills | Modelos de entrada no mercado
[gtm-strategy](../upstream/pm-skills/pm-go-to-market/skills/gtm-strategy/SKILL.md) | skills | Plano de lançamento
[ideal-customer-profile](../upstream/pm-skills/pm-go-to-market/skills/ideal-customer-profile/SKILL.md) | skills | Perfil de cliente ideal

## Estratégia de produto

Recurso / Resource | Tipo / Type | Uso / Purpose
---|---|---
[pm-product-strategy](../upstream/pm-skills/pm-product-strategy/README.md) | plugins | Estratégia de produto
[business-model](../upstream/pm-skills/pm-product-strategy/commands/business-model.md) | commands | Desenhar modelo de negócio
[market-scan](../upstream/pm-skills/pm-product-strategy/commands/market-scan.md) | commands | Pesquisar mercado
[pricing](../upstream/pm-skills/pm-product-strategy/commands/pricing.md) | commands | Avaliar preços
[strategy](../upstream/pm-skills/pm-product-strategy/commands/strategy.md) | commands | Planejar estratégia
[value-proposition](../upstream/pm-skills/pm-product-strategy/commands/value-proposition.md) | commands | Definir proposta de valor
[ansoff-matrix](../upstream/pm-skills/pm-product-strategy/skills/ansoff-matrix/SKILL.md) | skills | Matriz Ansoff
[business-model](../upstream/pm-skills/pm-product-strategy/skills/business-model/SKILL.md) | skills | Modelo de negócio
[lean-canvas](../upstream/pm-skills/pm-product-strategy/skills/lean-canvas/SKILL.md) | skills | Lean Canvas
[monetization-strategy](../upstream/pm-skills/pm-product-strategy/skills/monetization-strategy/SKILL.md) | skills | Monetização
[pestle-analysis](../upstream/pm-skills/pm-product-strategy/skills/pestle-analysis/SKILL.md) | skills | Análise PESTLE
[porters-five-forces](../upstream/pm-skills/pm-product-strategy/skills/porters-five-forces/SKILL.md) | skills | Cinco forças de Porter
[pricing-strategy](../upstream/pm-skills/pm-product-strategy/skills/pricing-strategy/SKILL.md) | skills | Preço
[product-strategy](../upstream/pm-skills/pm-product-strategy/skills/product-strategy/SKILL.md) | skills | Estratégia de produto
[product-vision](../upstream/pm-skills/pm-product-strategy/skills/product-vision/SKILL.md) | skills | Visão de produto
[startup-canvas](../upstream/pm-skills/pm-product-strategy/skills/startup-canvas/SKILL.md) | skills | Canvas de startup
[swot-analysis](../upstream/pm-skills/pm-product-strategy/skills/swot-analysis/SKILL.md) | skills | Análise SWOT
[value-proposition](../upstream/pm-skills/pm-product-strategy/skills/value-proposition/SKILL.md) | skills | Proposta de valor

## Frontend e desenvolvimento web

Recurso / Resource | Tipo / Type | Uso / Purpose
---|---|---
[Engenharia de interfaces](../skills/frontend-engineering/SKILL.md) | skills | Use para implementar ou corrigir componentes interativos e estado no cliente (React, Vue, Svelte ou HTML/JS): fonte de verdade, estado na URL, carregamento, erro e vazio, corrida entre respostas, cancelamento, hidratação, foco e tamanho do bundle. Não use para visual e identidade (premium-web-design) nem para uma funcionalidade inteira com API e banco (fullstack-development).
[Desenvolvimento ponta a ponta](../skills/fullstack-development/SKILL.md) | skills | Use para entregar uma funcionalidade de ponta a ponta (tela, API, regra de negócio e banco) em fatias verticais: contrato, migração compatível, validação e autorização no servidor, testes por camada e por fluxo, feature flag e implantação em etapas. Não use quando a mudança fica só no cliente (frontend-engineering) ou só no serviço (backend-engineering).
[Portfólio interativo](../skills/interactive-portfolio/SKILL.md) | skills | Use para criar um portfólio com projetos interativos ou cena 3D: estudos de caso (papel, problema, processo, resultado), índice HTML navegável sem canvas, links profundos e histórico, carregamento progressivo da cena, alternativa estática, movimento reduzido, SEO e direitos de uso das imagens. Não use para sites institucionais (professional-web-builder).
[Páginas de conversão](../skills/landing-page-builder/SKILL.md) | skills | Use para criar ou melhorar uma landing page de campanha, produto ou serviço com uma conversão principal: proposta clara, CTA único, prova autorizada, objeções, formulário curto com estados, LCP rápido, metadados de busca e compartilhamento, consentimento e medição sem dados pessoais. Não use para sites com várias seções institucionais (professional-web-builder).
[Construção de sites profissionais](../skills/professional-web-builder/SKILL.md) | skills | Use para criar ou ampliar um site institucional ou profissional com várias páginas: objetivos, arquitetura de informação e mapa do site, escolha de pilha (HTML estático, gerador ou framework), conteúdo, SEO técnico, formulários, desempenho, acessibilidade, analytics com consentimento e publicação. Não use para uma única página de conversão (landing-page-builder) nem só para a direção visual (premium-web-design).
[Design responsivo](../skills/responsive-design/SKILL.md) | skills | Use para implementar ou corrigir layout responsivo de 320 a 1920 px: rolagem horizontal, Grid e Flexbox, consultas ao contêiner, clamp(), imagens com srcset e sizes, navegação móvel, áreas seguras, teclado virtual, orientação, zoom e refluxo. Não use para acessibilidade completa (accessibility-engineering) nem para direção visual (premium-web-design).
[Frontend](../agents/udp_frontend.toml) | agents | Executor de frontend. Implementa componentes, estados, rotas, estilos, PWA, armazenamento, envio de arquivos, listas grandes e tempo real conforme o plano aprovado e o contrato visual, com testes em navegadores reais e evidências.
[Frontend Architect](../agents/frontend_architect.toml) | agents | Planejador de frontend e desenvolvimento web. Define estratégia de renderização, rotas, build, compatibilidade, armazenamento, tempo real e orçamento de terceiros com critérios de aceite medíveis, sem editar código.
[Frontend Auditor](../agents/frontend_auditor.toml) | agents | Auditor independente de frontend. Revisa plano e diff sem alterá-los: compatibilidade entre navegadores, regressões visuais e de navegação, desempenho, terceiros e consentimento, armazenamento local, segurança no cliente e acessibilidade básica.
[Roteamento no cliente](../skills/client-routing/SKILL.md) | skills | Use para criar ou corrigir a navegação de aplicações de página única (SPA) e sites com roteamento no cliente: URL como fonte de verdade, history.pushState e popstate, botão voltar e avançar, links profundos que funcionam ao recarregar (fallback do servidor), parâmetros e query string, restauração de rolagem, foco e anúncio da nova página, título por rota, rotas protegidas, carregamento por rota e View Transitions com movimento reduzido. Não use para a estrutura de páginas e menus do site (professional-web-builder) nem para deep links de apps nativos (mobile-app-engineering).
[Estratégias de renderização](../skills/rendering-strategies/SKILL.md) | skills | Use para escolher ou corrigir onde e quando o HTML é gerado: renderização no cliente (CSR), no servidor (SSR) com streaming, estática no build (SSG) ou pré-renderização, revalidação incremental, hidratação parcial ou progressiva, ilhas, cache por rota e efeito em TTFB, LCP, INP, SEO e custo de servidor. Inclui erros de hidratação (diferença entre servidor e cliente). Não use para medir e otimizar Core Web Vitals em geral (performance-engineering) nem para o estado dos componentes (frontend-engineering).
[Arquitetura de CSS](../skills/css-architecture/SKILL.md) | skills | Use para organizar ou recuperar o CSS de um projeto: ordem da cascata com @layer (reset, base, componentes, utilitários, sobrescritas), especificidade baixa com :where(), escopo por componente (CSS Modules, @scope ou convenção de nomes), custom properties para temas, remoção de !important e de CSS não usado, regras do Stylelint e migração gradual sem quebrar o visual. Não use para definir tokens, cores e componentes do sistema visual (design-system) nem para layout responsivo (responsive-design).
[Aplicativo web progressivo](../skills/progressive-web-app/SKILL.md) | skills | Use para transformar um site em aplicativo web instalável (PWA) ou corrigir um existente: manifest (name, id, start_url, scope, display, ícones maskable), service worker com estratégia de cache por tipo de recurso, página offline, fluxo de atualização sem prender usuários em versão antiga (waiting, skipWaiting com cuidado, aviso para recarregar), HTTPS, instalação e teste no Lighthouse e em aparelho real. Não use para apps nativos ou Capacitor (mobile-app-engineering) nem para o armazenamento de dados do usuário em si (client-side-storage).
[Build do frontend](../skills/frontend-build-tooling/SKILL.md) | skills | Use para configurar ou corrigir o build do frontend: bundler (Vite, esbuild, webpack ou o do framework), alvo de navegadores, divisão de código por rota, tree shaking, nomes com hash para cache longo, source maps privados, variáveis de ambiente públicas e segredos fora do bundle, base path, lockfile e build reproduzível no CI, análise do tamanho do bundle e tempo de build. Não use para medir a velocidade da página no navegador (performance-engineering) nem para assinar e versionar releases (release-engineering).
[Internacionalização web](../skills/web-internationalization/SKILL.md) | skills | Use para preparar e traduzir sites e apps web para vários idiomas e regiões: textos fora do código em catálogos com chaves, mensagens com plural e gênero (ICU), formatação de números, moedas, datas, fusos e listas com Intl, atributo lang, direção da escrita (RTL) com dir e propriedades lógicas de CSS, URLs por idioma com hreflang, escolha e troca de idioma, textos que crescem na tradução e revisão por falantes nativos. Não use para escrever o conteúdo de marketing em si (blog-editor) nem para fontes e tipografia (typography-engineering).
[Web Components](../skills/web-components/SKILL.md) | skills | Use para criar ou corrigir componentes nativos do navegador (Web Components) reutilizáveis entre frameworks: custom elements com ciclo de vida (connectedCallback, disconnectedCallback, attributeChangedCallback), atributos e propriedades sincronizados, eventos CustomEvent com composed, Shadow DOM com slots, ::part e custom properties para tema, controles de formulário com ElementInternals (formAssociated, setFormValue, setValidity), acessibilidade dentro da sombra e renderização no servidor com Shadow DOM declarativo. Não use para componentes de um framework específico (frontend-engineering) nem para o catálogo visual do sistema de design (design-system).
[Compatibilidade entre navegadores](../skills/browser-compatibility/SKILL.md) | skills | Use para decidir e garantir em quais navegadores o site funciona: matriz de suporte baseada em dados de uso e no Baseline (newly e widely available), Browserslist compartilhado entre ferramentas, detecção de recurso com @supports e checagem em JavaScript, melhoria progressiva, polyfills só onde faltam, diferenças do Safari e WebKit no iOS, testes em navegadores e aparelhos reais e registro de exceções. Não use para layout em telas de tamanhos diferentes (responsive-design) nem para atualizar versões de frameworks (technology-update-audit).
[Armazenamento no navegador](../skills/client-side-storage/SKILL.md) | skills | Use para guardar dados no navegador com segurança e sem perda: escolha entre IndexedDB, Cache Storage, OPFS, localStorage e cookies, cota e QuotaExceededError, navigator.storage.estimate e persist, despejo automático (Safari apaga após 7 dias sem interação), versão do esquema e migração no upgrade, fila de alterações offline com sincronização e conflitos, sessão e tokens fora do localStorage e limpeza ao sair da conta. Não use para o service worker e a instalação do app (progressive-web-app) nem para o banco do servidor (database-architecture).
[Observabilidade do frontend](../skills/frontend-observability/SKILL.md) | skills | Use para saber o que acontece no navegador dos usuários em produção: captura de erros (window error, unhandledrejection, erros de recursos), source maps privados para ler a pilha, versão do release em cada evento, métricas reais de experiência (RUM) com a biblioteca web-vitals (LCP, INP, CLS), envio com sendBeacon no visibilitychange, amostragem, agrupamento, alertas por versão e remoção de dados pessoais antes do envio. Não use para otimizar as métricas depois de medidas (performance-engineering) nem para telemetria de LLM (llm-observability).
[Envio de arquivos na interface](../skills/file-upload-ui/SKILL.md) | skills | Use para criar ou corrigir o envio de arquivos pelo navegador: input type=file com accept e multiple, arrastar e soltar acessível, prévia com URL de objeto revogada, checagem de tamanho e tipo no cliente como ajuda (a validação real é no servidor), compressão de imagens antes do envio, progresso e cancelamento, envio em partes retomável (protocolo tus ou URL pré-assinada multipart), novas tentativas e estados de erro. Não use para extrair texto de PDFs e imagens (pdf-ocr) nem para regras de armazenamento no Firebase (firebase-engineering).
[Listas e tabelas grandes](../skills/large-list-rendering/SKILL.md) | skills | Use para listas, feeds e tabelas com milhares de itens que travam a página: escolha entre paginação, carregar mais, rolagem infinita e virtualização (windowing com overscan), content-visibility com contain-intrinsic-size para listas médias, alturas variáveis medidas, chaves estáveis, ordenação e filtro no servidor ou em worker, preservação da posição ao voltar e acessibilidade (aria-rowcount, aria-rowindex, aria-setsize, busca do navegador). Não use para regras de cálculo e ranking dos dados (spreadsheet-report) nem para desempenho geral da página (performance-engineering).
[Scripts de terceiros](../skills/third-party-scripts/SKILL.md) | skills | Use para controlar scripts e embeds de terceiros (analytics, pixels de anúncio, chat, vídeos, mapas, testes A/B, gerenciador de tags): inventário com dono, finalidade e custo, remoção do que não traz valor, carregamento com async ou defer, depois da interação ou do consentimento, fachadas para embeds pesados, preconnect, hospedagem própria quando a licença permite, Content Security Policy com lista de origens, Subresource Integrity para arquivos fixos, regras de quem publica no gerenciador de tags e medição do impacto. Não use para a otimização geral da página (performance-engineering) nem para auditoria completa de segurança do site (security-audit).
[Interfaces web em tempo real](../skills/realtime-web-ui/SKILL.md) | skills | Use para mostrar dados em tempo real na interface web: escolha entre Server-Sent Events, WebSocket, WebTransport e polling, reconexão com espera exponencial e jitter, retomada pelo último id recebido, ordem e duplicatas (número de sequência e idempotência), atualização otimista com reversão, pausa com a aba oculta (visibilitychange), indicador de conexão, limite de conexões por domínio e backpressure. Não use para áudio e vídeo em tempo real (webrtc-engineer) nem para a infraestrutura de mensagens no servidor (backend-engineering).

## Gestão de projetos e publicação

Recurso / Resource | Tipo / Type | Uso / Purpose
---|---|---
[Release Check · Revisão do índice Git](../skills/release-check/SKILL.md) | skills | Use antes de um commit, push ou publicação para varrer com o EloNext Guard os arquivos preparados no índice Git (e, antes de tornar um repositório público, todo o histórico) em busca de credenciais e arquivos privados, relatando apenas contagens. Não use para compilar a entrega (release-engineering) nem para promovê-la (release-manager).
[Manutenção de repositórios GitHub](../skills/github-maintainer/SKILL.md) | skills | Use para manter um repositório GitHub saudável e seguro: arquivos versionados (git ls-files), README, LICENSE, SECURITY.md e CODEOWNERS, proteção de branch e rulesets, permissões de workflows, Dependabot e secret scanning, revisão antes de tornar público, issues, PRs e releases. Não use para auditar um PR específico (security-auditor).
[Build, versão e empacotamento](../skills/release-engineering/SKILL.md) | skills | Use para compilar, versionar, empacotar e verificar uma entrega (ZIP, site estático, pacote de biblioteca, APK/AAB) a partir de um commit exato: SemVer, changelog, tag, build reproduzível, checksums SHA-256, assinatura e proveniência. Não use para promover o artefato aprovado (release-manager) nem para varrer o índice Git (release-check).
[Promoção de artefatos e rollout](../skills/release-manager/SKILL.md) | skills | Use para promover a produção exatamente o artefato aprovado: vincular commit, execução de CI, hash e assinatura, conferir aprovações, publicar de forma gradual (canal de teste, porcentagem), monitorar, escrever notas de versão e executar rollback. Não use para compilar o pacote (release-engineering) nem para checar o índice Git (release-check).
[Release](../agents/udp_release.toml) | agents | Responsável pela entrega final. Confira origem da revisão, integridade, instruções e resultados dos critérios aplicáveis.

## Gráficos 3D e animações

Recurso / Resource | Tipo / Type | Uso / Purpose
---|---|---
[Narrativa guiada pela rolagem](../skills/cinematic-scroll/SKILL.md) | skills | Use para narrativas guiadas pela rolagem: capítulos, cenas fixadas (pin), movimentos de câmera 3D ou revelações sincronizadas ao scroll com CSS scroll-driven animations (animation-timeline) ou GSAP ScrollTrigger, sem sequestrar a rolagem, com âncoras, teclado, CLS controlado e movimento reduzido. Não use para paralaxe decorativa simples (parallax-engineering).
[Sequências com GSAP](../skills/gsap-motion/SKILL.md) | skills | Use para animações com GSAP: timelines com rótulos e sobreposição, reversão e interrupção, Flip para mudanças de layout, ScrollTrigger, gsap.matchMedia para movimento reduzido e breakpoints, gsap.context ou useGSAP para limpeza em React, transform e opacity, e licença Standard No Charge. Não use para efeitos simples que CSS resolve (motion-performance avalia o custo) nem para narrativa de rolagem completa (cinematic-scroll).
[Desempenho de animações](../skills/motion-performance/SKILL.md) | skills | Use para investigar e corrigir animações que engasgam: gravação no painel Performance, quadros perdidos, tarefas longas e Long Animation Frames, custo de estilo, layout, paint e composição, propriedades seguras (transform, opacity), will-change com moderação, camadas, partículas e cenas invisíveis, memória que cresce. Não use para Core Web Vitals de carregamento (performance-engineering).
[Paralaxe com movimento limitado](../skills/parallax-engineering/SKILL.md) | skills | Use para paralaxe decorativa por ponteiro ou rolagem sem prejudicar leitura e acessibilidade: camadas decorativas separadas do conteúdo, amplitude limitada, transform com no máximo uma escrita por quadro em requestAnimationFrame, ouvintes passive, dispositivos sem hover, movimento reduzido e alternativa CSS. Não use para narrativas por rolagem com capítulos (cinematic-scroll).
[Shaders em GLSL ES e WGSL](../skills/shader-development/SKILL.md) | skills | Use para escrever, revisar ou depurar shaders GLSL ES (WebGL) e WGSL (WebGPU), incluindo ShaderMaterial e TSL no Three.js: estágios, uniforms e bindings, alinhamento de buffers, precisão, espaço de cor linear e sRGB, NaN e divisões por zero, ramificações, ray marching com limites, diagnóstico de compilação e alternativa sem suporte. Não use para montar a cena (threejs-engineering).
[Cenas e ativos Three.js](../skills/threejs-engineering/SKILL.md) | skills | Use para criar, otimizar ou depurar cenas 3D com Three.js e React Three Fiber: versão e imports, glTF/GLB com Draco, KTX2 ou Meshopt, câmera e enquadramento, iluminação e espaço de cor, pixel ratio, draw calls e instancing, memória GPU com dispose e renderer.info, WebGPURenderer e alternativa estática. Não use para shaders escritos à mão (shader-development) nem para escolher entre WebGL e WebGPU de baixo nível (webgl-webgpu).
[Seleção e robustez do caminho de renderização](../skills/webgl-webgpu/SKILL.md) | skills | Use para escolher e inicializar o caminho de renderização na GPU (WebGPU ou WebGL 2) com alternativa: navigator.gpu, requestAdapter e requestDevice com limites e recursos, device.lost, webglcontextlost e webglcontextrestored, tamanho do canvas com devicePixelRatio, limites de textura e recuperação sem loops duplicados. Não use para montar cenas Three.js (threejs-engineering) nem para escrever shaders (shader-development).
[Graphics](../agents/udp_graphics.toml) | agents | Especialista WebGL, WebGPU e 3D. Compare custo de GPU, memória e desenho por frame.
[Motion](../agents/udp_motion.toml) | agents | Especialista em animações. Defina gatilhos, tempo, cancelamento, redução de movimento e custo de atualização.

## IA

Recurso / Resource | Tipo / Type | Uso / Purpose
---|---|---
[EloNext Labs](../plugins/elonext/plugin.json) | plugins | Instala as skills públicas no Codex CLI.
[Labs CLI](../scripts/labs.py) | tools | Busca, composição e instalação local.
[Orquestrador](../orchestration/__init__.py) | tools | Coordenar tarefas e checkpoints locais.
[Avaliação e criação de skills](../scripts/review.py) | tools | Avalia evidências e prepara rascunhos privados.

## Inteligência artificial e orquestração

Recurso / Resource | Tipo / Type | Uso / Purpose
---|---|---
[Transferência de tarefa](../skills/agent-handoff/SKILL.md) | skills | Use para passar uma tarefa para outra IA, sessão ou pessoa sem perder o rumo: objetivo e critérios, revisão e branch, decisões aprovadas e por quê, testes rodados com resultado, pendências, riscos e o próximo passo exato, num registro curto sem segredos nem histórico privado. Não use para retomar depois de uma interrupção (checkpoint-recovery).
[Recuperação de checkpoint](../skills/checkpoint-recovery/SKILL.md) | skills | Use para retomar com segurança uma tarefa interrompida (limite de uso, queda, troca de máquina): conferir missão, branch, revisão HEAD e alterações locais não commitadas, preservar o que existe, repetir só a etapa interrompida se for idempotente e evitar efeitos externos duplicados. Não use para escrever a passagem de tarefa (agent-handoff).
[Engenharia de contexto](../skills/context-engineering/SKILL.md) | skills | Use para decidir o que entra no contexto de um agente: instruções autorizadas separadas de dados externos não confiáveis (páginas, arquivos, issues), defesa contra prompt injection, trechos delimitados com fonte e versão, resumos fiéis, ordem e limite do contexto e verificação de que o contrato da tarefa prevalece. Não use só para medir e reduzir tokens (token-optimization).
[Revisão cruzada](../skills/cross-agent-review/SKILL.md) | skills | Use para pedir ou fazer a revisão independente do trabalho de outra IA ou pessoa: revisor recebe só contrato e diff autorizados, critérios definidos antes, cada objeção com evidência, reprodução e severidade, falsos positivos descartados e decisão final com o responsável. Não use como verificação final do próprio trabalho (self-verification).
[Orquestração de várias IAs](../skills/multi-ai-orchestration/SKILL.md) | skills | Use para dividir uma missão entre várias IAs ou agentes (Codex, Claude Code, Gemini CLI, Copilot, Cursor): entregas independentes com dependências explícitas, um único dono por arquivo, branch ou worktree por agente, contrato e critérios fixos, orçamento e limites, revisão isolada e integração controlada. Não use para a passagem de uma tarefa a um sucessor (agent-handoff).
[Economia de tokens](../skills/token-optimization/SKILL.md) | skills | Use para gastar menos contexto e tokens em tarefas de agentes: medir antes e depois, carregamento progressivo de skills (descrição primeiro, procedimento sob demanda), busca BM25 no catálogo, trechos em vez de arquivos inteiros, resumos por revisão com invalidação, cache de prompt e saídas curtas. Não use para separar instruções de dados não confiáveis (context-engineering).
[Registrar uma técnica reutilizável](../skills/udp-learn/SKILL.md) | skills | Use para transformar uma técnica descoberta numa contribuição reutilizável da biblioteca: buscar no catálogo para evitar duplicata, confirmar a lacuna, reproduzir num projeto fictício, isolar um exemplo mínimo genérico, registrar licença, autoria, limites e testes, e propor um PR revisado sem material privado. Não use para avaliar uma dependência externa (dependency-intelligence).
[Planejamento por especialidade](../skills/udp-universal-v6/SKILL.md) | skills | Use no início de uma tarefa para planejar e escolher especialistas: transformar o pedido em critérios observáveis, definir escopo e arquivos permitidos, selecionar o menor conjunto de skills pelo catálogo, resolver conflitos entre skills, atribuir um dono por arquivo, orçamento e evidências exigidas na entrega. Não use para dividir entre várias IAs (multi-ai-orchestration).
[AI Solution Architect](../agents/ai_solution_architect.toml) | agents | Planejador de IA e orquestração. Diagnostica o problema, escolhe entre chamada única, fluxo fixo, RAG ou agente, define modelos, orçamento e critérios de sucesso mensuráveis antes de qualquer implementação.
[AI Systems Engineer](../agents/ai_systems_engineer.toml) | agents | Executor de IA e orquestração. Implementa RAG, prompts, saídas estruturadas, ferramentas MCP, memória, ajuste fino, pipelines de modelos e instrumentação conforme o plano aprovado, com testes e evidências.
[AI Evaluation Auditor](../agents/ai_evaluation_auditor.toml) | agents | Auditor independente de IA e orquestração. Revisa planos e entregas com LLM: avaliação estatística, juiz calibrado, segurança contra injeção, privacidade, custo e regressões, sem editar o trabalho revisado.
[Engenharia de RAG](../skills/rag-engineering/SKILL.md) | skills | Use para construir ou corrigir geração aumentada por recuperação (RAG): ingestão com metadados e permissões, divisão em trechos (chunks) pela estrutura do documento, busca híbrida (BM25 + embeddings), reranking, citação obrigatória da fonte, reindexação quando a fonte muda e medição separada da recuperação (recall@k) e da resposta (fidelidade). Não use para medir respostas de LLM em geral (llm-evaluation) nem para modelar o banco vetorial em si.
[Avaliação de LLM](../skills/llm-evaluation/SKILL.md) | skills | Use para medir a qualidade de respostas de LLM antes de trocar prompt, modelo ou recuperação: critérios de sucesso mensuráveis, conjunto de avaliação com casos reais e difíceis, verificação por código quando possível, LLM como juiz calibrado com rótulos humanos (concordância), repetições para variância, intervalo de confiança e porta de regressão no CI. Não use para escrever o prompt em si (prompt-engineering) nem para monitorar produção (llm-observability).
[Engenharia de prompts](../skills/prompt-engineering/SKILL.md) | skills | Use para escrever, revisar e versionar prompts de sistema e de tarefa: objetivo e público explícitos, papel, regras com o motivo, exemplos few-shot variados, dados delimitados por tags, formato de saída descrito, espaço para raciocínio quando a tarefa exige, tratamento de pedidos ambíguos e comparação de variantes com casos de teste. Não use para decidir o que entra no contexto e defender contra injeção (context-engineering) nem para montar a avaliação estatística (llm-evaluation).
[Roteamento de modelos](../skills/model-routing/SKILL.md) | skills | Use para escolher qual modelo atende cada pedido: matriz de capacidade, custo e latência por tarefa, roteador por regras ou classificador, cascata (modelo barato primeiro, verificação e escalonamento), fallback entre provedores com timeout e limite de tentativas, limiar calibrado em conjunto rotulado e registro da decisão. Não use para orquestrar vários agentes numa tarefa (multi-ai-orchestration) nem para controlar a fatura (llm-cost-control).
[Memória de agentes](../skills/agent-memory/SKILL.md) | skills | Use para projetar a memória persistente de um agente ou assistente entre sessões: o que lembrar e o que não guardar, escopo (usuário, projeto, organização), memória de curto e de longo prazo, proveniência de cada fato, expiração e retenção, consentimento e direito de apagar, correção de fatos errados ou em conflito e recuperação só do que a tarefa precisa. Não use para retomar uma tarefa interrompida (checkpoint-recovery) nem para passar trabalho a outro agente (agent-handoff).
[Ferramentas para agentes](../skills/agent-tool-design/SKILL.md) | skills | Use para projetar ferramentas que agentes de IA chamam (funções, APIs ou servidor MCP): poucas ferramentas com propósito claro, nome e descrição escritos para o modelo, inputSchema estrito, respostas curtas com paginação e truncamento, erros que dizem como corrigir, idempotência, separação entre leitura e escrita, confirmação humana para ações com efeito e avaliação com tarefas reais. Não use para desenhar uma API REST para clientes humanos (api-engineering).
[Controle de custo de LLM](../skills/llm-cost-control/SKILL.md) | skills | Use para entender e controlar a fatura de APIs de modelos de linguagem: medição por funcionalidade, cliente e modelo (tokens de entrada, de saída e em cache), preço vigente por modelo, orçamento mensal com alertas e corte, cache de prompt para prefixos estáveis, processamento em lote para trabalho assíncrono, limites de taxa e de saída, e verificação de que a qualidade se manteve. Não use para encolher o contexto de um agente (token-optimization) nem para custos de nuvem em geral (cost-optimization).
[MLOps e ciclo de vida de modelos](../skills/mlops-lifecycle/SKILL.md) | skills | Use para levar modelos de machine learning do notebook à produção com controle: treino reproduzível (código, versão dos dados, ambiente e semente), pipeline automatizado, registro de modelos com métricas e linhagem, porta de promoção contra a linha de base, implantação em sombra ou canário, monitoramento de drift de dados e de desempenho, retreino com gatilho e rollback para a versão anterior. Não use para ajustar um LLM com dados próprios (model-fine-tuning) nem para avaliar respostas de LLM (llm-evaluation).
[Saída estruturada de LLM](../skills/structured-output/SKILL.md) | skills | Use quando a saída de um LLM alimenta código: JSON Schema com campos obrigatórios, enum e nulos explícitos, modo estrito ou decodificação restrita do provedor quando existir, validação no servidor antes de usar, tratamento de recusa e de resposta truncada, uma nova tentativa com o erro de validação e fila de revisão humana em vez de gravar dado inválido. Não use para escrever o prompt de tarefa (prompt-engineering) nem para projetar ferramentas de agente (agent-tool-design).
[Ajuste fino de modelos](../skills/model-fine-tuning/SKILL.md) | skills | Use para decidir e executar o ajuste fino (fine-tuning) de um modelo de linguagem: comparação com prompt e RAG antes de treinar, licença do modelo base e direitos dos dados, preparação e limpeza do dataset sem dados pessoais, divisão de treino, validação e teste, LoRA/PEFT ou serviço do provedor, hiperparâmetros com linha de base, detecção de overfitting e de esquecimento e avaliação contra o modelo original. Não use para o ciclo de modelos clássicos de ML em produção (mlops-lifecycle).
[Observabilidade de LLM](../skills/llm-observability/SKILL.md) | skills | Use para enxergar o que aplicações e agentes com LLM fazem em produção: rastreamento com OpenTelemetry (spans de chamadas ao modelo, ferramentas e etapas do agente, convenções gen_ai), latência até o primeiro token e total, tokens e custo por span, taxonomia de falhas, conteúdo de prompts desligado por padrão ou com redação de dados pessoais, amostragem, painéis e alertas. Não use para montar conjuntos de avaliação offline (llm-evaluation).
[Desenho de fluxos e agentes](../skills/agent-workflow-design/SKILL.md) | skills | Use para desenhar como um sistema com LLM executa uma tarefa: escolher entre chamada única, fluxo fixo (workflow) e agente autônomo, padrões de encadeamento, roteamento, paralelização, orquestrador com executores e avaliador com otimizador, condição de parada e limite de passos, pontos de aprovação humana, recuperação de erro e medição do fluxo inteiro. Não use para coordenar vários provedores de IA num projeto (multi-ai-orchestration) nem para planejar um pedido do usuário com as skills da biblioteca (udp-universal-v6).

## Jogos e experiências interativas

Recurso / Resource | Tipo / Type | Uso / Purpose
---|---|---
[Loop de jogo e simulação](../skills/game-loop/SKILL.md) | skills | Use para estruturar o loop de jogos e simulações no navegador: requestAnimationFrame, atualização em passo fixo com acumulador, interpolação na renderização, limite contra a espiral da morte, pausa em aba oculta, entrada desacoplada, física determinística com semente e testes que repetem entradas em taxas de quadro diferentes. Não use para animação de interface (gsap-motion).

## Marketing e crescimento

Recurso / Resource | Tipo / Type | Uso / Purpose
---|---|---
[pm-marketing-growth](../upstream/pm-skills/pm-marketing-growth/README.md) | plugins | Marketing e crescimento
[market-product](../upstream/pm-skills/pm-marketing-growth/commands/market-product.md) | commands | Divulgar produto
[north-star](../upstream/pm-skills/pm-marketing-growth/commands/north-star.md) | commands | Escolher métrica principal
[marketing-ideas](../upstream/pm-skills/pm-marketing-growth/skills/marketing-ideas/SKILL.md) | skills | Ideias de marketing
[north-star-metric](../upstream/pm-skills/pm-marketing-growth/skills/north-star-metric/SKILL.md) | skills | Métrica principal
[positioning-ideas](../upstream/pm-skills/pm-marketing-growth/skills/positioning-ideas/SKILL.md) | skills | Posicionamento
[product-name](../upstream/pm-skills/pm-marketing-growth/skills/product-name/SKILL.md) | skills | Nome do produto
[value-prop-statements](../upstream/pm-skills/pm-marketing-growth/skills/value-prop-statements/SKILL.md) | skills | Enunciados de valor

## Marketing e produção de conteúdo

Recurso / Resource | Tipo / Type | Uso / Purpose
---|---|---
[Edição de blog com fontes](../skills/blog-editor/SKILL.md) | skills | Use para escrever ou editar artigos e posts técnicos: leitor e pergunta definidos, fontes primárias citadas com data, título e resumo claros, estrutura com subtítulos, exemplos verificados, opinião separada de evidência, direitos de imagens e trechos, metadados para SEO e revisão de leitura no celular antes de publicar. Não use para planos de aula (lesson-design).
[Seo](../agents/udp_seo.toml) | agents | Especialista em SEO. Confira título, descrição, indexação, canonical, status HTTP, conteúdo sem scripts e dados estruturados.

## Pesquisa

Recurso / Resource | Tipo / Type | Uso / Purpose
---|---|---
[GitHub Discovery](../discovery/discover.py) | tools | Pesquisar e classificar repositórios públicos.

## Pesquisa de mercado

Recurso / Resource | Tipo / Type | Uso / Purpose
---|---|---
[pm-market-research](../upstream/pm-skills/pm-market-research/README.md) | plugins | Pesquisa de mercado
[analyze-feedback](../upstream/pm-skills/pm-market-research/commands/analyze-feedback.md) | commands | Analisar opiniões
[competitive-analysis](../upstream/pm-skills/pm-market-research/commands/competitive-analysis.md) | commands | Estudar concorrência
[research-users](../upstream/pm-skills/pm-market-research/commands/research-users.md) | commands | Pesquisar usuários
[competitor-analysis](../upstream/pm-skills/pm-market-research/skills/competitor-analysis/SKILL.md) | skills | Concorrência
[customer-journey-map](../upstream/pm-skills/pm-market-research/skills/customer-journey-map/SKILL.md) | skills | Jornada do cliente
[market-segments](../upstream/pm-skills/pm-market-research/skills/market-segments/SKILL.md) | skills | Segmentos de mercado
[market-sizing](../upstream/pm-skills/pm-market-research/skills/market-sizing/SKILL.md) | skills | Tamanho do mercado
[sentiment-analysis](../upstream/pm-skills/pm-market-research/skills/sentiment-analysis/SKILL.md) | skills | Análise de sentimento
[survey-design](../upstream/pm-skills/pm-market-research/skills/survey-design/SKILL.md) | skills | Questionários
[user-personas](../upstream/pm-skills/pm-market-research/skills/user-personas/SKILL.md) | skills | Personas de usuário
[user-segmentation](../upstream/pm-skills/pm-market-research/skills/user-segmentation/SKILL.md) | skills | Segmentação de usuários

## Planejamento e execução

Recurso / Resource | Tipo / Type | Uso / Purpose
---|---|---
[pm-execution](../upstream/pm-skills/pm-execution/README.md) | plugins | Planejamento e execução
[generate-data](../upstream/pm-skills/pm-execution/commands/generate-data.md) | commands | Gerar dados fictícios
[meeting-notes](../upstream/pm-skills/pm-execution/commands/meeting-notes.md) | commands | Organizar ata
[plan-okrs](../upstream/pm-skills/pm-execution/commands/plan-okrs.md) | commands | Planejar OKRs
[pre-mortem](../upstream/pm-skills/pm-execution/commands/pre-mortem.md) | commands | Antecipar falhas
[red-team-prd](../upstream/pm-skills/pm-execution/commands/red-team-prd.md) | commands | Questionar requisitos
[sprint](../upstream/pm-skills/pm-execution/commands/sprint.md) | commands | Planejar sprint
[stakeholder-map](../upstream/pm-skills/pm-execution/commands/stakeholder-map.md) | commands | Mapear interessados
[test-scenarios](../upstream/pm-skills/pm-execution/commands/test-scenarios.md) | commands | Definir testes
[transform-roadmap](../upstream/pm-skills/pm-execution/commands/transform-roadmap.md) | commands | Transformar roteiro
[write-prd](../upstream/pm-skills/pm-execution/commands/write-prd.md) | commands | Escrever especificação
[write-stories](../upstream/pm-skills/pm-execution/commands/write-stories.md) | commands | Escrever histórias
[brainstorm-okrs](../upstream/pm-skills/pm-execution/skills/brainstorm-okrs/SKILL.md) | skills | Criação de OKRs
[create-prd](../upstream/pm-skills/pm-execution/skills/create-prd/SKILL.md) | skills | Requisitos de produto
[dummy-dataset](../upstream/pm-skills/pm-execution/skills/dummy-dataset/SKILL.md) | skills | Dados sintéticos
[job-stories](../upstream/pm-skills/pm-execution/skills/job-stories/SKILL.md) | skills | Histórias de tarefas
[outcome-roadmap](../upstream/pm-skills/pm-execution/skills/outcome-roadmap/SKILL.md) | skills | Roteiro por resultados
[pre-mortem](../upstream/pm-skills/pm-execution/skills/pre-mortem/SKILL.md) | skills | Riscos antes do lançamento
[prioritization-frameworks](../upstream/pm-skills/pm-execution/skills/prioritization-frameworks/SKILL.md) | skills | Métodos de priorização
[release-notes](../upstream/pm-skills/pm-execution/skills/release-notes/SKILL.md) | skills | Notas da versão
[retro](../upstream/pm-skills/pm-execution/skills/retro/SKILL.md) | skills | Retrospectiva
[sprint-plan](../upstream/pm-skills/pm-execution/skills/sprint-plan/SKILL.md) | skills | Planejamento da sprint
[stakeholder-map](../upstream/pm-skills/pm-execution/skills/stakeholder-map/SKILL.md) | skills | Mapa das partes interessadas
[strategy-red-team](../upstream/pm-skills/pm-execution/skills/strategy-red-team/SKILL.md) | skills | Revisão crítica da estratégia
[summarize-meeting](../upstream/pm-skills/pm-execution/skills/summarize-meeting/SKILL.md) | skills | Síntese de reuniões
[test-scenarios](../upstream/pm-skills/pm-execution/skills/test-scenarios/SKILL.md) | skills | Cenários de teste
[user-stories](../upstream/pm-skills/pm-execution/skills/user-stories/SKILL.md) | skills | Histórias de usuário
[wwas](../upstream/pm-skills/pm-execution/skills/wwas/SKILL.md) | skills | Por quê, o quê e aceite

## Produtividade

Recurso / Resource | Tipo / Type | Uso / Purpose
---|---|---
[grilling](../upstream/engineering/skills/productivity/grilling/SKILL.md) | skills | Entrevistar por dependência de decisões
[to-questionnaire](../upstream/engineering/skills/productivity/to-questionnaire/SKILL.md) | skills | Preparar questionários de descoberta
[wait-what](../upstream/engineering/skills/productivity/wait-what/SKILL.md) | skills | Reformular uma explicação complexa

## Segurança

Recurso / Resource | Tipo / Type | Uso / Purpose
---|---|---
[Guard](../scripts/guard.py) | security | Analisa o índice Git e, com --history, todo o histórico, sem exibir os valores encontrados.

## Testes, qualidade e desempenho

Recurso / Resource | Tipo / Type | Uso / Purpose
---|---|---
[Testes automatizados](../skills/automated-testing/SKILL.md) | skills | Use para escrever testes automatizados (testes unitários ou unit tests, integração, end-to-end): cenários Dado/Quando/Então, camada mais barata que prova o contrato, teste que falha primeiro, dados, relógio e rede determinísticos, fixtures e mocks com parcimônia, localizadores por papel no Playwright e combate a testes instáveis (flaky). Não use para impacto e regressão de uma mudança (regression-testing).
[Medição e otimização de desempenho](../skills/performance-engineering/SKILL.md) | skills | Use para medir e otimizar a velocidade de páginas e apps web: Core Web Vitals (LCP, INP, CLS), carregamento, bundle, CPU, memória e regressões de desempenho entre versões, com linha de base e dados de campo. Não use para métricas de mídia em chamadas WebRTC (performance-engineer) nem para travamentos de animação (motion-performance).
[Regressão entre dispositivos e redes](../skills/regression-tester/SKILL.md) | skills | Use para testar regressão de fluxos com dois lados (chamada, chat, envio de arquivo, pareamento) numa matriz de aparelhos, sistemas, versões do app e redes (Wi-Fi, 4G, perda), com evidência por combinação. Não use para regressão de código após uma correção (regression-testing).
[Testes de regressão](../skills/regression-testing/SKILL.md) | skills | Use para garantir que uma correção, refatoração ou atualização de dependência não quebrou o que já funcionava: análise de impacto, teste que reproduz o defeito, consumidores afetados, linha de base, git bisect e testes instáveis. Não use para a matriz entre aparelhos e redes (regression-tester) nem para diferença de capturas de tela (visual-regression).
[Verificação final por evidência](../skills/self-verification/SKILL.md) | skills | Use antes de declarar uma tarefa concluída: matriz requisito → evidência, comandos reexecutados na revisão atual, saída real conferida (código de saída, contagem de testes), status APROVADO, REPROVADO, PENDENTE ou NÃO APLICÁVEL, nada não verificado apresentado como feito e relatório fiel com limites. Não use para escrever os testes (automated-testing).
[Regressão visual](../skills/visual-regression/SKILL.md) | skills | Use para detectar mudanças visuais não intencionais comparando capturas antes e depois (Playwright toHaveScreenshot ou equivalente): ambiente fixo, fontes e dados estáveis, animações desligadas, máscaras, limiares, larguras e estados (foco, erro, modal), revisão das diferenças e atualização justificada das referências. Não use para testes funcionais de regressão (regression-testing).
[Performance](../agents/udp_performance.toml) | agents | Especialista em desempenho. Defina cenário e medição repetível.
[Testing](../agents/udp_testing.toml) | agents | Engenheiro de testes. Reproduza o comportamento em ambiente isolado.
