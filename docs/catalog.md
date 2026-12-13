# EloNext • Índice por área / Topic index

[Como usar / How to use](ai-guide.md) · [Instalação / Install](library.md) · [Créditos / Credits](../upstream/README.md)

Use a busca do navegador. Confira a licença e os requisitos antes de executar uma ferramenta.
Search with your browser. Review license and requirements before running a tool.

## 3D

Recurso / Resource | Tipo / Type | Uso / Purpose
---|---|---
[Shaders em GLSL ES e WGSL](../skills/shader-development/SKILL.md) | skills | Use para escrever, revisar ou depurar shaders GLSL ES (WebGL) e WGSL (WebGPU), incluindo ShaderMaterial e TSL no Three.js: estágios, uniforms e bindings, alinhamento de buffers, precisão, espaço de cor linear e sRGB, NaN e divisões por zero, ramificações, ray marching com limites, diagnóstico de compilação e alternativa sem suporte. Não use para montar a cena (threejs-engineering).
[Cenas e ativos Three.js](../skills/threejs-engineering/SKILL.md) | skills | Use para criar, otimizar ou depurar cenas 3D com Three.js e React Three Fiber: versão e imports, glTF/GLB com Draco, KTX2 ou Meshopt, câmera e enquadramento, iluminação e espaço de cor, pixel ratio, draw calls e instancing, memória GPU com dispose e renderer.info, WebGPURenderer e alternativa estática. Não use para shaders escritos à mão (shader-development) nem para escolher entre WebGL e WebGPU de baixo nível (webgl-webgpu).
[Seleção e robustez do caminho de renderização](../skills/webgl-webgpu/SKILL.md) | skills | Use para escolher e inicializar o caminho de renderização na GPU (WebGPU ou WebGL 2) com alternativa: navigator.gpu, requestAdapter e requestDevice com limites e recursos, device.lost, webglcontextlost e webglcontextrestored, tamanho do canvas com devicePixelRatio, limites de textura e recuperação sem loops duplicados. Não use para montar cenas Three.js (threejs-engineering) nem para escrever shaders (shader-development).

## Agentes

Recurso / Resource | Tipo / Type | Uso / Purpose
---|---|---
[Accessibility](../agents/udp_accessibility.toml) | agents | Especialista em acessibilidade. Percorra o fluxo por teclado, verifique foco, nomes, contraste, zoom e redução de movimento.
[Architecture](../agents/udp_architecture.toml) | agents | Arquiteto de software. Compare uma opção mínima e uma alternativa com fronteiras, contratos, dependências e reversão.
[Backend](../agents/udp_backend.toml) | agents | Engenheiro back-end. Defina validação e autorização no servidor.
[Database](../agents/udp_database.toml) | agents | Especialista em banco de dados. Revise invariantes, índices e concorrência.
[Frontend](../agents/udp_frontend.toml) | agents | Engenheiro front-end. Implemente estados e componentes conforme o contrato visual.
[Graphics](../agents/udp_graphics.toml) | agents | Especialista WebGL, WebGPU e 3D. Compare custo de GPU, memória e desenho por frame.
[Infrastructure](../agents/udp_infrastructure.toml) | agents | Engenheiro de infraestrutura. Revise CI, permissões mínimas, variáveis por nome, custos e rollback.
[Motion](../agents/udp_motion.toml) | agents | Especialista em animações. Defina gatilhos, tempo, cancelamento, redução de movimento e custo de atualização.
[Performance](../agents/udp_performance.toml) | agents | Especialista em desempenho. Defina cenário e medição repetível.
[Release](../agents/udp_release.toml) | agents | Responsável pela entrega final. Confira origem da revisão, integridade, instruções e resultados dos critérios aplicáveis.
[Research](../agents/udp_research.toml) | agents | Pesquisador de tecnologias. Consulte fontes primárias, versões, datas, suporte, licença, compatibilidade e preço.
[Review](../agents/udp_review.toml) | agents | Revisor independente. Leia a especificação e o diff sem alterá-los.
[Security](../agents/udp_security.toml) | agents | Especialista em segurança. Revise o diff defensivamente, autorização, sessões, validação e proteção de segredos.
[Seo](../agents/udp_seo.toml) | agents | Especialista em SEO. Confira título, descrição, indexação, canonical, status HTTP, conteúdo sem scripts e dados estruturados.
[Testing](../agents/udp_testing.toml) | agents | Engenheiro de testes. Reproduza o comportamento em ambiente isolado.
[Ux](../agents/udp_ux.toml) | agents | Designer UI/UX. Mapeie a tarefa principal, hierarquia, estados e fricção.

## Animação

Recurso / Resource | Tipo / Type | Uso / Purpose
---|---|---
[Narrativa guiada pela rolagem](../skills/cinematic-scroll/SKILL.md) | skills | Use para narrativas guiadas pela rolagem: capítulos, cenas fixadas (pin), movimentos de câmera 3D ou revelações sincronizadas ao scroll com CSS scroll-driven animations (animation-timeline) ou GSAP ScrollTrigger, sem sequestrar a rolagem, com âncoras, teclado, CLS controlado e movimento reduzido. Não use para paralaxe decorativa simples (parallax-engineering).
[Sequências com GSAP](../skills/gsap-motion/SKILL.md) | skills | Use para animações com GSAP: timelines com rótulos e sobreposição, reversão e interrupção, Flip para mudanças de layout, ScrollTrigger, gsap.matchMedia para movimento reduzido e breakpoints, gsap.context ou useGSAP para limpeza em React, transform e opacity, e licença Standard No Charge. Não use para efeitos simples que CSS resolve (motion-performance avalia o custo) nem para narrativa de rolagem completa (cinematic-scroll).
[Desempenho de animações](../skills/motion-performance/SKILL.md) | skills | Use para investigar e corrigir animações que engasgam: gravação no painel Performance, quadros perdidos, tarefas longas e Long Animation Frames, custo de estilo, layout, paint e composição, propriedades seguras (transform, opacity), will-change com moderação, camadas, partículas e cenas invisíveis, memória que cresce. Não use para Core Web Vitals de carregamento (performance-engineering).
[Paralaxe com movimento limitado](../skills/parallax-engineering/SKILL.md) | skills | Use para paralaxe decorativa por ponteiro ou rolagem sem prejudicar leitura e acessibilidade: camadas decorativas separadas do conteúdo, amplitude limitada, transform com no máximo uma escrita por quadro em requestAnimationFrame, ouvintes passive, dispositivos sem hover, movimento reduzido e alternativa CSS. Não use para narrativas por rolagem com capítulos (cinematic-scroll).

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

## Backend

Recurso / Resource | Tipo / Type | Uso / Purpose
---|---|---
[Contratos de API](../skills/api-engineering/SKILL.md) | skills | Use para definir, consumir ou evoluir contratos de API, paginação, formatos de erro, compatibilidade e limites de requisição.
[Serviços e processamento assíncrono](../skills/backend-engineering/SKILL.md) | skills | Use para serviços de domínio, filas, tarefas assíncronas, consistência de escrita, idempotência e recuperação de falhas.
[SaaS e isolamento de organizações](../skills/saas-development/SKILL.md) | skills | Use ao desenvolver sistemas SaaS com organizações, papéis, convites, limites de uso e separação de dados por cliente.

## Cloud

Recurso / Resource | Tipo / Type | Uso / Purpose
---|---|---
[Contrato entre Worker e clientes](../skills/cloudflare-engineer/SKILL.md) | skills | Use para validar o contrato HTTP entre um Worker Cloudflare e seus clientes (web, app, painel): métodos, rotas, autenticação, códigos de erro, CORS e preflight, timeouts e compatibilidade entre versões. Não use para configuração, bindings, cache, custo ou deploy (cloudflare-engineering).
[Cloudflare Workers e Pages](../skills/cloudflare-engineering/SKILL.md) | skills | Use para criar, configurar ou revisar Cloudflare Workers e Pages: wrangler.jsonc/toml, compatibility_date, bindings (KV, D1, R2, Durable Objects, Queues), segredos, cache de borda, ambientes, observabilidade, limites e custo. Não use para comparar só o contrato HTTP entre o Worker e seus clientes (cloudflare-engineer).
[Custos e cotas](../skills/cost-optimization/SKILL.md) | skills | Use antes de adotar um serviço externo ou ao reduzir consumo de infraestrutura, armazenamento, rede, banco, CI e recursos compartilhados.
[Implantação verificável](../skills/deployment-engineering/SKILL.md) | skills | Use para preparar builds, ambientes de homologação, publicação autorizada e retorno à versão anterior em pipelines de entrega.
[Firebase em ambiente isolado](../skills/firebase-engineering/SKILL.md) | skills | Use para criar ou alterar fluxos de Firestore, Auth, regras de acesso, índices e funções Firebase sem tocar nos dados reais.
[Cotas do Firebase](../skills/firebase-zero-cost/SKILL.md) | skills | Cotas do Firebase. Conte leituras por sessão, reconexões e listeners.
[Organização do GitHub](../skills/github-maintainer/SKILL.md) | skills | Organização do GitHub. Examine git ls-files, referências, workflows e arquivos públicos.
[check](../.github/workflows/check.yml) | workflows | Fluxo de trabalho no GitHub Actions.
[codeql](../.github/workflows/codeql.yml) | workflows | Fluxo de trabalho no GitHub Actions.
[discovery](../.github/workflows/discovery.yml) | workflows | Fluxo de trabalho no GitHub Actions.

## Conteúdo

Recurso / Resource | Tipo / Type | Uso / Purpose
---|---|---
[Blog com fontes](../skills/blog-editor/SKILL.md) | skills | Blog com fontes. Defina leitor, problema, pergunta e fontes primárias.
[Design de conversas](../skills/chat-design/SKILL.md) | skills | Use para desenhar a conversa de um chatbot ou assistente: intenções e exemplos, contexto mínimo, perguntas de esclarecimento, confirmação antes de ações, cancelamento e correção, falhas e fallback, passagem para atendimento humano, tom, privacidade e conversas de teste. Não use para a engenharia de prompts e contexto do modelo (context-engineering).

## Dados

Recurso / Resource | Tipo / Type | Uso / Purpose
---|---|---
[Arquitetura e migrações de dados](../skills/database-architecture/SKILL.md) | skills | Use para modelar persistência, definir índices e restrições ou alterar esquemas de forma compatível com dados existentes.
[Leitura de PDFs](../skills/pdf-ocr/SKILL.md) | skills | Leitura de PDFs. Extraia primeiro a camada de texto.
[Relatórios em planilhas](../skills/spreadsheet-report/SKILL.md) | skills | Relatórios em planilhas. Defina unidade, período, chave exclusiva e política de nulos.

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

## Design

Recurso / Resource | Tipo / Type | Uso / Purpose
---|---|---
[Acessibilidade aplicada](../skills/accessibility-engineering/SKILL.md) | skills | Use para auditar e corrigir barreiras de acessibilidade em interfaces web segundo a WCAG 2.2 AA: semântica, nome acessível, teclado e foco, diálogos e menus (ARIA APG), contraste, alvos de toque, refluxo, mensagens de erro, movimento reduzido e leitores de tela. Não use para layout responsivo em geral (responsive-design) nem para redesenho visual (premium-web-design).
[Fluxos e interação](../skills/advanced-ui-ux/SKILL.md) | skills | Use para melhorar fluxos e interações em que usuários desistem, erram ou repetem ações: mapa de tarefa e funil, estados (vazio, carregando, erro, sucesso), mensagens de erro úteis, prevenção de envio duplicado, desfazer, confirmação de ações destrutivas, foco, textos de interface e teste de usabilidade. Não use para identidade visual (premium-web-design) nem para controles de chamada (ui-ux-designer).
[Sistema de design](../skills/design-system/SKILL.md) | skills | Use para criar ou consolidar um sistema de design: inventário de valores, tokens primitivos e semânticos (cor, tipo, espaço, raio, sombra, movimento) em CSS custom properties ou formato DTCG, temas claro e escuro, componentes com variantes e estados, documentação e migração gradual dos consumidores. Não use para criar a direção visual do zero (premium-web-design).
[Briefing de imagem](../skills/image-brief/SKILL.md) | skills | Use para preparar o briefing de uma imagem (foto, ilustração ou geração por IA): objetivo, onde aparece, proporções e recortes, assunto, luz, composição, espaço para texto, estilo de marca, referências, direitos e licença, texto alternativo, formatos e tamanhos de exportação. Não use para editar ou otimizar arquivos já prontos (performance-engineering).
[Vidro e superfícies translúcidas](../skills/liquid-glass-design/SKILL.md) | skills | Use para criar superfícies translúcidas, vidro fosco ou material refrativo legíveis: backdrop-filter com @supports e fallback opaco, contraste sobre fundos extremos, prefers-reduced-transparency e forced-colors, custo de composição na GPU e, para refração real em 3D, MeshPhysicalMaterial com transmission. Não use para o visual completo do site (premium-web-design).
[Direção visual para web](../skills/premium-web-design/SKILL.md) | skills | Use para definir ou refazer a direção visual de um site ou app com identidade própria e acabamento profissional: briefing, plano de tokens (cor, tipo, grade, espaço), hierarquia, composição, imagens, movimento contido e crítica por capturas, evitando a aparência genérica de página gerada. Não use para implementar componentes (frontend-engineering) nem para consolidar tokens existentes (design-system).
[Design responsivo](../skills/responsive-design/SKILL.md) | skills | Use para implementar ou corrigir layout responsivo de 320 a 1920 px: rolagem horizontal, Grid e Flexbox, consultas ao contêiner, clamp(), imagens com srcset e sizes, navegação móvel, áreas seguras, teclado virtual, orientação, zoom e refluxo. Não use para acessibilidade completa (accessibility-engineering) nem para direção visual (premium-web-design).
[Tipografia e leitura](../skills/typography-engineering/SKILL.md) | skills | Use para escolher, carregar e ajustar fontes web e a leitura: escala tipográfica fluida com clamp(), medida e entrelinha, WOFF2, subset com acentos, preload, font-display, fonte de reserva com size-adjust para evitar CLS, fontes variáveis, licença e espaçamento WCAG. Não use para a direção visual completa (premium-web-design).
[Interface de chamadas](../skills/ui-ux-designer/SKILL.md) | skills | Use para desenhar a tela e os controles de chamadas de vídeo e áudio: microfone, câmera, alto-falante, compartilhar tela, encerrar, estados (conectando, sem rede, mudo, reconectando), alvos de toque, layout em retrato e paisagem, picture-in-picture, teclado e leitor de tela. Não use para fluxos gerais de formulário (advanced-ui-ux) nem para a parte técnica da mídia (webrtc-engineer).
[Comparação visual de referências](../skills/visual-benchmarking/SKILL.md) | skills | Use para estudar referências visuais e de interface antes de decidir uma direção: escolha de referências pertinentes, capturas no mesmo estado e viewport, matriz de critérios (hierarquia, tipografia, navegação, feedback, acessibilidade, movimento), padrões observados e tradução em decisões autorais, respeitando direitos. Não use para pesquisa de mercado ou preços (competitive-research).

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
[Plano de aula](../skills/lesson-design/SKILL.md) | skills | Plano de aula. Defina uma habilidade observável.

## Engenharia

Recurso / Resource | Tipo / Type | Uso / Purpose
---|---|---
[Preservação de código e dados](../skills/code-preservation/SKILL.md) | skills | Use antes de modificar um projeto existente com mudanças locais, contratos de integração ou dados a preservar.
[Medição e otimização de desempenho](../skills/performance-engineering/SKILL.md) | skills | Use para medir e otimizar a velocidade de páginas e apps web: Core Web Vitals (LCP, INP, CLS), carregamento, bundle, CPU, memória e regressões de desempenho entre versões, com linha de base e dados de campo. Não use para métricas de mídia em chamadas WebRTC (performance-engineer) nem para travamentos de animação (motion-performance).
[Preservação de aplicativos](../skills/project-preservation/SKILL.md) | skills | Preservação de aplicativos. Registre a revisão, mudanças do usuário e invariantes de dados e autenticação.
[Diagnóstico da causa de uma falha](../skills/root-cause-analysis/SKILL.md) | skills | Use quando um defeito recorrente, intermitente ou distribuído exigir distinguir a causa do sintoma.
[codebase-design](../upstream/engineering/skills/engineering/codebase-design/SKILL.md) | skills | Comparar interfaces de módulos
[domain-modeling](../upstream/engineering/skills/engineering/domain-modeling/SKILL.md) | skills | Definir vocabulário e decisões de domínio
[tdd](../upstream/engineering/skills/engineering/tdd/SKILL.md) | skills | Criar testes antes da implementação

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

## Entrega

Recurso / Resource | Tipo / Type | Uso / Purpose
---|---|---
[Release Check · Revisão do índice Git](../skills/release-check/SKILL.md) | skills | Use antes de um commit, push ou publicação para varrer com o EloNext Guard os arquivos preparados no índice Git (e, antes de tornar um repositório público, todo o histórico) em busca de credenciais e arquivos privados, relatando apenas contagens. Não use para compilar a entrega (release-engineering) nem para promovê-la (release-manager).
[Build, versão e empacotamento](../skills/release-engineering/SKILL.md) | skills | Use para compilar, versionar, empacotar e verificar uma entrega (ZIP, site estático, pacote de biblioteca, APK/AAB) a partir de um commit exato: SemVer, changelog, tag, build reproduzível, checksums SHA-256, assinatura e proveniência. Não use para promover o artefato aprovado (release-manager) nem para varrer o índice Git (release-check).
[Promoção de artefatos e rollout](../skills/release-manager/SKILL.md) | skills | Use para promover a produção exatamente o artefato aprovado: vincular commit, execução de CI, hash e assinatura, conferir aprovações, publicar de forma gradual (canal de teste, porcentagem), monitorar, escrever notas de versão e executar rollback. Não use para compilar o pacote (release-engineering) nem para checar o índice Git (release-check).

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

## IA

Recurso / Resource | Tipo / Type | Uso / Purpose
---|---|---
[Transferência de tarefa](../skills/agent-handoff/SKILL.md) | skills | Transferência de tarefa. Registre a revisão base, decisão aprovada, teste mais recente e ação seguinte.
[Recuperação de checkpoint](../skills/checkpoint-recovery/SKILL.md) | skills | Recuperação de checkpoint. Valide missão, branch, revisão e mudanças locais antes de retomar.
[Contexto mínimo](../skills/context-engineering/SKILL.md) | skills | Contexto mínimo. Separe instruções autorizadas de dados externos.
[Revisão cruzada](../skills/cross-agent-review/SKILL.md) | skills | Revisão cruzada. Envie ao revisor somente contrato e diff autorizados.
[Orquestração de IAs](../skills/multi-ai-orchestration/SKILL.md) | skills | Orquestração de IAs. Divida a missão em entregas independentes.
[Economia de tokens](../skills/token-optimization/SKILL.md) | skills | Economia de tokens. Indexe descrições, selecione por área e carregue apenas os procedimentos relevantes.
[Registrar uma técnica reutilizável](../skills/udp-learn/SKILL.md) | skills | Registrar uma técnica reutilizável. Pesquise o catálogo por intenção, procure uma lacuna e reproduza o resultado em um projeto fictício.
[Planejamento por especialidade](../skills/udp-universal-v6/SKILL.md) | skills | Planejamento por especialidade. Transforme o pedido em critérios observáveis, selecione os menores conjuntos de skills e atribua um responsável a cada arquivo..
[EloNext Labs](../plugins/elonext/plugin.json) | plugins | Instala as skills públicas no Codex CLI.
[Labs CLI](../scripts/labs.py) | tools | Busca, composição e instalação local.
[Orquestrador](../orchestration/__init__.py) | tools | Coordenar tarefas e checkpoints locais.
[Avaliação e criação de skills](../scripts/review.py) | tools | Avalia evidências e prepara rascunhos privados.

## Jogos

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

## Mobile

Recurso / Resource | Tipo / Type | Uso / Purpose
---|---|---
[Ciclo de vida Android](../skills/android-engineer/SKILL.md) | skills | Use para problemas de ciclo de vida e estado em apps Android nativos (Kotlin/Java): Activity e Fragment em rotação, morte do processo, ViewModel e SavedStateHandle, serviços em primeiro plano com foregroundServiceType, permissões por nível de API, WorkManager, targetSdk exigido pela Play e testes com adb. Não use para app multiplataforma em geral (mobile-app-engineering) nem para assinatura (android-signing).
[Assinatura Android](../skills/android-signing/SKILL.md) | skills | Use para assinar e verificar APK e AAB: keystore e chave de upload, Play App Signing, esquemas de assinatura v1 a v4, zipalign antes de apksigner, apksigner verify --print-certs, impressões SHA-256 e SHA-1, rotação de chave, backup seguro e diagnóstico de 'upload key does not match' ou falha de atualização por certificado diferente. Não use para login Google (udp-android-oauth-check).
[Atualizações de apps Android](../skills/android-updater/SKILL.md) | skills | Use para atualizações de apps Android: In-App Updates da Play para apps distribuídos pela loja, ou atualização de APK fora da loja com versionCode crescente, minSdk, download HTTPS, SHA-256, certificado igual, PackageInstaller, REQUEST_INSTALL_PACKAGES e confirmação do usuário. Não use para assinatura (android-signing) nem para publicar na loja (release-manager).
[Aplicativos móveis](../skills/mobile-app-engineering/SKILL.md) | skills | Use para desenvolver, testar e publicar apps móveis nativos ou multiplataforma (Android, iOS, Flutter, React Native, Capacitor): versões de SDK, ciclo de vida, permissões, armazenamento seguro, offline, deep links, notificações, acessibilidade, testes em aparelho real e requisitos de loja (targetSdk, privacidade, Data safety, App Privacy). Não use para detalhes nativos do Android (android-engineer).
[Login com Google no Android](../skills/udp-android-oauth-check/SKILL.md) | skills | Use quando o login com Google no Android falha (DEVELOPER_ERROR, código 10, NoCredentialException ou só no build da loja): extrair pacote e SHA-1/SHA-256 do APK instalado, comparar com os clientes OAuth Android no Google Cloud ou Firebase, considerar Play App Signing e debug, conferir o ID do cliente web usado como serverClientId e migrar para Credential Manager. Não use para assinar o app (android-signing).

## Pesquisa

Recurso / Resource | Tipo / Type | Uso / Purpose
---|---|---
[Benchmark de apps de comunicação](../skills/competitive-benchmarking/SKILL.md) | skills | Use para comparar o desempenho do seu app de comunicação (chamada, vídeo, mensagens) com concorrentes em condições iguais: mesmos aparelhos, rede controlada, mídia e duração, várias repetições, métricas observáveis (tempo para conectar, latência boca-a-ouvido, recuperação de perda, CPU e bateria), mediana e percentis, respeitando termos de uso. Não use para pesquisa de mercado e funcionalidades (competitive-research).
[Pesquisa comparativa orientada à tarefa](../skills/competitive-research/SKILL.md) | skills | Use ao comparar produtos, estimar lacunas de uma funcionalidade ou priorizar melhorias antes de implementar.
[Avaliação de dependências](../skills/dependency-intelligence/SKILL.md) | skills | Use ao propor uma biblioteca, investigar alertas de dependências ou avaliar a troca de versão de um pacote específico.
[Atualização tecnológica sob demanda](../skills/technology-update-audit/SKILL.md) | skills | Use quando houver pedido de atualização tecnológica ou quando uma decisão depender de versões, suporte, vulnerabilidades, preços ou plugins atuais.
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
[Autenticação e autorização](../skills/authentication-security/SKILL.md) | skills | Use para implementar ou revisar login, OAuth, cookies, sessões, recuperação de conta e permissões por recurso em código próprio.
[Revisão defensiva de segurança](../skills/security-audit/SKILL.md) | skills | Use para revisar a segurança de uma aplicação ou funcionalidade durante o desenvolvimento: modelagem de ameaças, autorização, autenticação, validação, XSS, CSRF, SSRF, injeção, upload, segredos, dados pessoais, cabeçalhos e dependências, com casos positivos e negativos. Não use para revisar só o diff de uma entrega e seus workflows (security-auditor).
[Auditoria de segurança de uma entrega](../skills/security-auditor/SKILL.md) | skills | Use para auditar a segurança de uma entrega específica (PR ou diff autorizado): código alterado, permissões de GitHub Actions, pull_request_target, ações sem SHA fixo, segredos em logs, origem de instaladores e dependências novas. Não use para revisar o sistema inteiro (security-audit) nem para varrer o índice ou o histórico Git (release-check).

## Testes

Recurso / Resource | Tipo / Type | Uso / Purpose
---|---|---
[Construção de testes automatizados](../skills/automated-testing/SKILL.md) | skills | Use para criar ou ampliar testes unitários, de integração ou ponta a ponta a partir de um requisito observável.
[Regressão entre dispositivos e redes](../skills/regression-tester/SKILL.md) | skills | Use para testar regressão de fluxos com dois lados (chamada, chat, envio de arquivo, pareamento) numa matriz de aparelhos, sistemas, versões do app e redes (Wi-Fi, 4G, perda), com evidência por combinação. Não use para regressão de código após uma correção (regression-testing).
[Testes de regressão](../skills/regression-testing/SKILL.md) | skills | Use para garantir que uma correção, refatoração ou atualização de dependência não quebrou o que já funcionava: análise de impacto, teste que reproduz o defeito, consumidores afetados, linha de base, git bisect e testes instáveis. Não use para a matriz entre aparelhos e redes (regression-tester) nem para diferença de capturas de tela (visual-regression).
[Verificação final por evidência](../skills/self-verification/SKILL.md) | skills | Use para integrar resultados de uma tarefa complexa, revisar alegações de conclusão ou resolver uma falha antes da entrega.
[Regressão visual](../skills/visual-regression/SKILL.md) | skills | Use para detectar mudanças visuais não intencionais comparando capturas antes e depois (Playwright toHaveScreenshot ou equivalente): ambiente fixo, fontes e dados estáveis, animações desligadas, máscaras, limiares, larguras e estados (foco, erro, modal), revisão das diferenças e atualização justificada das referências. Não use para testes funcionais de regressão (regression-testing).

## Vídeo

Recurso / Resource | Tipo / Type | Uso / Purpose
---|---|---
[Grade de transmissões](../skills/multi-stream-rendering/SKILL.md) | skills | Use para renderizar grades com muitos vídeos (reuniões, câmeras, transmissões): chave estável por fonte, um elemento por track com srcObject, sem recriar ao reordenar, pausar ou reduzir o que não está visível com IntersectionObserver, simulcast e camadas por tamanho do tile, limites de decodificação e memória, e liberação de tracks encerradas. Não use para conexão (webrtc-engineer).
[Desempenho de mídia em tempo real](../skills/performance-engineer/SKILL.md) | skills | Use para diagnosticar desempenho de mídia em chamadas WebRTC: quadros perdidos, congelamentos, FPS, jitter, perda de pacotes, limitação por CPU ou banda, medidos com getStats em deltas por intervalo. Não use para páginas lentas ou Core Web Vitals (performance-engineering) nem para falha de conexão ICE (webrtc-engineer).
[WebRTC: sinalização e conectividade](../skills/webrtc-engineer/SKILL.md) | skills | Use para diagnosticar e construir chamadas WebRTC que não conectam, caem ou não reconectam: sinalização e oferta/resposta, ICE, STUN e TURN (UDP, TCP e TLS 443), candidatos e pares, NAT e firewall corporativo, restartIce, codecs, getStats e chrome://webrtc-internals. Não use para qualidade de vídeo numa chamada já conectada (performance-engineer) nem para a interface (ui-ux-designer).

## Web

Recurso / Resource | Tipo / Type | Uso / Purpose
---|---|---
[Engenharia de interfaces](../skills/frontend-engineering/SKILL.md) | skills | Use para implementar ou corrigir componentes interativos e estado no cliente (React, Vue, Svelte ou HTML/JS): fonte de verdade, estado na URL, carregamento, erro e vazio, corrida entre respostas, cancelamento, hidratação, foco e tamanho do bundle. Não use para visual e identidade (premium-web-design) nem para uma funcionalidade inteira com API e banco (fullstack-development).
[Desenvolvimento ponta a ponta](../skills/fullstack-development/SKILL.md) | skills | Use para entregar uma funcionalidade de ponta a ponta (tela, API, regra de negócio e banco) em fatias verticais: contrato, migração compatível, validação e autorização no servidor, testes por camada e por fluxo, feature flag e implantação em etapas. Não use quando a mudança fica só no cliente (frontend-engineering) ou só no serviço (backend-engineering).
[Portfólio interativo](../skills/interactive-portfolio/SKILL.md) | skills | Use para criar um portfólio com projetos interativos ou cena 3D: estudos de caso (papel, problema, processo, resultado), índice HTML navegável sem canvas, links profundos e histórico, carregamento progressivo da cena, alternativa estática, movimento reduzido, SEO e direitos de uso das imagens. Não use para sites institucionais (professional-web-builder).
[Páginas de conversão](../skills/landing-page-builder/SKILL.md) | skills | Use para criar ou melhorar uma landing page de campanha, produto ou serviço com uma conversão principal: proposta clara, CTA único, prova autorizada, objeções, formulário curto com estados, LCP rápido, metadados de busca e compartilhamento, consentimento e medição sem dados pessoais. Não use para sites com várias seções institucionais (professional-web-builder).
[Construção de sites profissionais](../skills/professional-web-builder/SKILL.md) | skills | Use para criar ou ampliar um site institucional ou profissional com várias páginas: objetivos, arquitetura de informação e mapa do site, escolha de pilha (HTML estático, gerador ou framework), conteúdo, SEO técnico, formulários, desempenho, acessibilidade, analytics com consentimento e publicação. Não use para uma única página de conversão (landing-page-builder) nem só para a direção visual (premium-web-design).
