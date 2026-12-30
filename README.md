# <img src="portal/mark.svg" width="26" alt=""> EloNext AI-LABS

<!-- elonext-badges:start -->
[![EloNext Tech](https://img.shields.io/badge/ELONEXT-TECH-111827?style=for-the-badge&logo=github&logoColor=white)](https://github.com/elonext-tech)
[![Linguagem](https://img.shields.io/github/languages/top/elonext-tech/AI-LABS?style=for-the-badge&color=2563EB&label=Linguagem)](https://github.com/elonext-tech/AI-LABS/search?type=code)
[![Último commit](https://img.shields.io/github/last-commit/elonext-tech/AI-LABS/main?style=for-the-badge&color=EA580C&label=%C3%9Altimo%20commit)](https://github.com/elonext-tech/AI-LABS/commits/main/)
[![Tamanho](https://img.shields.io/github/repo-size/elonext-tech/AI-LABS?style=for-the-badge&color=111827&label=Tamanho)](https://github.com/elonext-tech/AI-LABS)
[![Licença](https://img.shields.io/github/license/elonext-tech/AI-LABS?style=for-the-badge&color=2563EB&label=Licen%C3%A7a)](https://github.com/elonext-tech/AI-LABS/blob/main/LICENSE)
<!-- elonext-badges:end -->

<!-- elonext-navigation:start -->
[Portal](https://elonext-tech.github.io/AI-LABS/) · [Catálogo](docs/catalog.md) · [Instalação](#instalação-e-início-rápido) · [Governança](docs/governance.md)
<!-- elonext-navigation:end -->


Português · [English](README.en.md)

Skills, agentes e orquestração de IA organizados em 20 departamentos. Cada tarefa recebe o menor time capaz de resolvê-la, as skills certas e a aprovação de um auditor que não executou o trabalho. Tudo roda localmente, sem chamar modelos ou serviços pagos sem autorização.

[Portal](https://elonext-tech.github.io/AI-LABS/) · [Catálogo por área](docs/catalog.md) · [Guia de uso](docs/ai-guide.md) · [Instalação](docs/library.md) · [Orquestrador](orchestration/README.md) · [Governança](docs/governance.md) · [JSON](catalog.json)

## O que é

| Camada | O que existe | Onde |
|---|---|---|
| Skills | 400 procedimentos próprios, 20 por departamento | [skills/](skills/) |
| Agentes | 60 perfis: planejador, executor e auditor em cada departamento | [agents/](agents/) |
| Perfis temporários | 40 (pesquisador e testador por departamento), ativados só quando o nível pede | [departments.json](orchestration/departments.json) |
| Orquestrador | Níveis 1 a 5, do agente único à colaboração entre departamentos | [orchestrator.py](orchestration/orchestrator.py) |
| Funções centrais | Seletor de skills, coordenação, memória de tarefas, qualidade, recursos e gateway entre plataformas | [central.py](orchestration/central.py) |
| Motor de eficiência | Complexidade, contexto mínimo, cache do repositório e métricas | [efficiency.py](orchestration/efficiency.py) |
| Testing Lab | Suítes reais em Linux, Windows e macOS, com resultados guardados na central interna | [lab.py](orchestration/lab.py) |

O problema que resolve: assistentes de IA sem procedimento entregam trabalho difícil de verificar. Aqui cada pedido passa por um plano, um executor com limite de tentativas, testes e um auditor independente, e o registro da tarefa guarda as evidências.

O portal mostra o ecossistema, roda no navegador o mesmo planejador do orquestrador (paridade testada) e mantém a biblioteca com busca, favoritos, comparação e estúdio.

## Componentes e capacidades

O [catálogo](catalog.json) contém **587 entradas**. Cada entrada identifica um arquivo no repositório. A contagem não indica instalações ou execuções.

- **469 entradas da EloNext** incluem 400 skills, 60 perfis TOML, 4 ferramentas, 3 fluxos de trabalho, 1 verificador de segurança e 1 manifesto de plugin.
- **118 entradas de terceiros** incluem 73 skills, 37 comandos e 8 fichas de plugins. A [edição incorporada](upstream/README.md) preserva a autoria e registra adaptações.
- **8.682 referências externas** ficam em um [índice separado](discovery/references.json). São 6.718 registros de skills e 1.964 de plugins de 11 repositórios. O índice aponta para revisões específicas.



<!-- elonext-architecture:start -->
**Fluxo de trabalho — visão simplificada**

```mermaid
flowchart LR
 P[Pedido] --> O[Orquestrador]
 O --> T[Planejador]
 T --> E[Executor]
 E --> V[Testes]
 V --> A[Auditor independente]
```
<!-- elonext-architecture:end -->

## Departamentos, agentes e orquestração (AI-LABS 8.0)

A biblioteca está organizada em 20 departamentos, com 20 skills próprias e 3 agentes (planejador, executor e auditor) em cada um: **400 de 400 skills** e **20 de 20 departamentos completos** (inteligência artificial e orquestração; engenharia de software; frontend e desenvolvimento web; backend e APIs; banco de dados; design e experiência do usuário; gráficos 3D e animações; desenvolvimento mobile; cibersegurança defensiva; cloud e infraestrutura; comunicação e transmissão digital; jogos e experiências interativas; automação e produtividade; testes, qualidade e desempenho; gestão de projetos e publicação; educação; marketing e produção de conteúdo; administração empresarial; análise de dados e pesquisa de mercado; gestão financeira). A [matriz de responsabilidades](docs/departments.md) mostra o que existe e o que falta. A meta de quantidade está atingida.

Na fase 8.0, cada agente segue um contrato operacional: nível de ativação, limite de tentativas, alternativas sem terminal, rede ou subagentes, registro de tarefa e paradas que exigem decisão humana. O executor nunca aprova o próprio trabalho. O [orquestrador mestre](orchestration/README.md) escolhe o menor time para cada tarefa, do agente individual (nível 1) à colaboração entre departamentos (nível 5). Dois perfis temporários por departamento, pesquisador e testador, entram só quando o nível pede. Requisitos e limitações por plataforma estão em [compatibilidade](docs/compatibility.md). As regras comuns estão em [governança](docs/governance.md).

## Plataformas

- **Codex** — o [manifesto](plugins/elonext/plugin.json) do `elonext-labs` 4.0.0 declara skills. O empacotador inclui as 400 skills próprias. Os [60 perfis de agentes](agents/) exigem revisão e configuração separadas.
- **Claude Code, Gemini CLI, GitHub Copilot CLI, OpenCode e Codex CLI** — o controlador tem adaptadores experimentais testados com respostas simuladas. Confira a versão do cliente antes de autorizar uma execução.
- **Exportação de agentes** — `python3 -c "from orchestration.central import export_agent; print(export_agent('udp_review', 'claude'))"` gera o agente para `.claude/agents/` (Claude Code) ou, com `'gemini'`, para `.gemini/agents/` (Gemini CLI). Os formatos seguem a documentação oficial. O carregamento em cada cliente ainda não foi testado. A situação de cada plataforma está em [compatibilidade](docs/compatibility.json).
- **Cursor e outros assistentes** — transfira o contexto manualmente. Para usar uma skill no Claude Code, consulte o texto em português e adapte as instruções ao ambiente. Os perfis TOML do Codex são específicos dessa plataforma.

## Requisitos

Use Git e Python 3.11 ou superior. A consulta local usa a biblioteca padrão. No Windows, substitua `python3` por `py -3.11 -X utf8` se tiver essa versão instalada. Para pesquisar pela API do GitHub, use o GitHub CLI autenticado.

## Instalação e início rápido

### Consulta e simulação

Na raiz de uma cópia revisada, os comandos abaixo consultam o acervo ou mostram o que seria instalado.

```sh
python3 scripts/labs.py search 3D
python3 scripts/labs.py show udp_graphics
python3 scripts/labs.py compose threejs-engineering shader-development
python3 scripts/labs.py install threejs-engineering
```

### Cópia local

Se precisar de uma cópia, o primeiro comando cria a pasta `AI-LABS`. Entre nela e revise a versão antes de executar os scripts.

```sh
git clone https://github.com/elonext-tech/AI-LABS.git
cd AI-LABS
```

Para consultar o portal localmente, execute o servidor na raiz e abra `http://127.0.0.1:18379/`. Ele serve todo o diretório. Use uma cópia sem arquivos privados e encerre com Ctrl+C.

```sh
python3 -m http.server 18379 --bind 127.0.0.1
```

### Instalação opcional

Após a simulação, `--apply` verifica o conteúdo pelo hash do catálogo e grava a skill em `~/.elonext/`. A instalação recusa sobrescrever um arquivo existente. O [guia](docs/library.md) explica como atualizar com cópia de segurança, restaurar ou gerar um pacote para o Codex.

```sh
python3 scripts/labs.py install threejs-engineering --apply
```

## Exemplos práticos

- **3D** — combine [Three.js](skills/threejs-engineering/SKILL.md) e [shaders](skills/shader-development/SKILL.md). Peça um visualizador para um modelo fornecido e verifique o enquadramento em 360 e 1280 px.
- **Vídeo móvel** — use [WebRTC](skills/webrtc-engineer/SKILL.md) e [Android](skills/android-engineer/SKILL.md) para testar se o áudio continua após interromper o vídeo.
- **Conteúdo e produto** — prepare um [artigo](skills/blog-editor/SKILL.md), desenhe um [chat](skills/chat-design/SKILL.md) ou planeje uma pesquisa de mercado com [PM Skills](upstream/README.md).
- **Serviços e entrega** — revise [Cloudflare](skills/cloudflare-engineering/SKILL.md) e [Firebase](skills/firebase-engineering/SKILL.md). Defina um teste que falhe com [TDD](upstream/engineering/skills/engineering/tdd/SKILL.md), automatize os [testes](skills/automated-testing/SKILL.md) e confira a [entrega](skills/release-check/SKILL.md).

## Arquitetura do repositório

- [skills/](skills/), [agents/](agents/) e [plugins/](plugins/) contêm os recursos próprios.
- [upstream/](upstream/) reúne arquivos de terceiros. [discovery/](discovery/) mantém índices e rotinas de pesquisa.
- [scripts/](scripts/) contém a CLI e o gerador de [index.html](index.html). [portal/](portal/) fornece estilos, fontes e scripts do navegador.
- [orchestration/](orchestration/) controla tarefas locais. [docs/](docs/), [tests/](tests/) e [.github/workflows/](.github/workflows/) reúnem guias, testes e automações.

### Portal estático

O primeiro comando regenera `index.html` e `docs/catalog.md`. O segundo cria uma pasta nova chamada `destino` com os arquivos públicos. Revise o conteúdo antes de publicar.

```sh
python3 scripts/market.py
python3 scripts/site.py destino
```

## Orquestração de agentes

O [controlador](orchestration/README.md) registra o objetivo, arquivos permitidos e progresso em SQLite e checkpoints JSON. Uma tarefa pode passar a outro provedor autorizado em caso de cota esgotada ou falha temporária. Sem rota disponível, o controlador aguarda. Consulte o [guia de transferência](skills/agent-handoff/SKILL.md).

Nenhum provedor vem autorizado. Antes de habilitar um cliente externo, aprove o envio dos dados e o custo. A reserva local não limita a cobrança do provedor. Revise o diff na árvore de trabalho separada e execute os testes do projeto antes de aceitar a proposta. A integração na branch original é manual.

## Pesquisa de recursos externos

Consulte o índice local sem chamar a API.

```sh
python3 scripts/references.py threejs
```

A [pesquisa diária](.github/workflows/discovery.yml) prepara metadados para revisão. Confira a [origem, a revisão e a licença de cada arquivo](discovery/README.md) antes de importar. O fluxo não executa os recursos encontrados nem aprova sua publicação.

## Testes e validação

A suíte cria dados temporários. O verificador confere o catálogo, os links locais e o índice do Git. Execute os comandos em uma cópia limpa.

```sh
python3 -m unittest discover -s tests
python3 scripts/check.py
```

A [integração contínua](.github/workflows/check.yml) executa a suíte completa no Ubuntu. No Windows, macOS e Ubuntu, executa também os testes de qualidade e orquestração com UTF-8 explícito. Os [testes do portal](tests/portal_browser.py) exigem Playwright e Chromium separadamente. `python3 scripts/standards.py` confere os padrões de publicação da [governança](docs/governance.md): assinaturas promocionais, arquivos temporários, código inacabado, links do portal e contagens.

## Segurança e privacidade

Este repositório é público. Mantenha credenciais, dados pessoais e instruções privadas fora de arquivos, exemplos e prompts. Guarde o estado do controlador em uma pasta privada fora do Git. As propostas podem conter código em texto claro. O [Guard](scripts/guard.py) verifica somente o índice do Git. Consulte o [guia](docs/guide.md) e a [política de segurança](SECURITY.md).

## Limitações conhecidas

- O estúdio recomenda por termos e revisa pedidos por regras. A conversa gera texto apenas com um modelo local disponível no navegador. Sem ele, o portal pesquisa o catálogo.
- Alguns guias são listas de verificação curtas. Compare o escopo de nomes semelhantes antes de combinar instruções. Valide recursos experimentais no ambiente de destino.

## Contribuições

Leia as [orientações](CONTRIBUTING.md) e o [código de conduta](CODE_OF_CONDUCT.md). Inclua autoria, licença, exemplo reproduzível e evidências dos testes no pull request.

## Licenças e autoria

O código próprio segue a [licença MIT](LICENSE). [PM Skills](upstream/pm-skills/LICENSE) de Paweł Huryn e os [guias](upstream/engineering/LICENSE) de Matt Pocock mantêm suas licenças. A fonte Manrope usa a [SIL Open Font License](portal/Manrope-OFL.txt). Consulte os [créditos](upstream/README.md) e as [regras de marca](branding/README.md).

Desenvolvido por EloNext Tech.
