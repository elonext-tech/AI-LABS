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
