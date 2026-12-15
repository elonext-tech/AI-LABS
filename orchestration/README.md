# EloNext • Controle local de tarefas / Local mission controller

Python 3.11+ e Git. Validação local em Linux. Use uma cópia limpa e confiável. Reserve um diretório privado fora do Git para SQLite, checkpoints e worktrees. O estado local pode conter código e propostas em texto claro.

Use Python 3.11+, Git, a trusted clean checkout and a private state directory outside any repository. Local state can contain plaintext proposals. Tested on Linux only.

Crie mission.json fora do repositório com arquivos que você pode compartilhar. Exemplo para um projeto de teste com calc.py na raiz.

```json
{"objective":"Adicionar soma de inteiros","requirements":["Manter a API atual"],"files":["calc.py"],"plan":["Implementar soma"],"criteria":["soma(2,3) retorna 5"],"skills":["automated-testing"]}
```

```sh
python3 -m orchestration ~/elo-state soma init ~/demo ~/mission.json
python3 -m orchestration ~/elo-state soma status
python3 -m orchestration.dashboard ~/elo-state soma
```

O painel usa endereço local e chave temporária. Não compartilhe o endereço. Para habilitar controles adicione --enable-control. O padrão não autoriza nenhuma IA. Se quiser permitir um provedor, passe --config ~/routes.json ao init de uma nova tarefa. Exemplo desativado abaixo. Os valores são reservas ilustrativas em USD, não preços.

The dashboard is local. Keep the URL private. Controls require --enable-control. No provider is authorized by default. For a new task pass --config ~/routes.json at init. Example disabled. Reservations are illustrative USD amounts, not provider prices.

```json
{"budget":0,"max_attempts":2,"timeout":90,"routes":{"codex":{"authorized":false,"priority":1,"reserve":1},"claude":{"authorized":false,"priority":2,"reserve":1}}}
```

Após aprovação explícita de custo e dados, instale o CLI oficial separadamente, confira sua versão e configure apenas a credencial necessária no ambiente. As credenciais são lidas de variáveis dedicadas. Codex usa ELONEXT_CODEX_KEY, Claude Code ELONEXT_CLAUDE_KEY, Gemini CLI ELONEXT_GEMINI_KEY, Copilot ELONEXT_COPILOT_KEY. OpenCode requer ELONEXT_OPENCODE_KEY e ELONEXT_OPENCODE_MODEL. Cursor permanece manual. Os adaptadores são experimentais. Confira as opções da versão instalada e limites de gastos no provedor. A reserva controla tentativas e não garante teto de faturamento externo. Não use com dados confidenciais.

Providers require separately installed official CLIs and explicit cost and data approval. Check tool permissions and spending caps at the provider. The local reservation is not a billing guarantee. These adapters were tested with fixtures, not live model accounts. Cursor requires manual handoff. Never pass credentials in mission files.

Após configurar, use o mesmo prefixo de comando de status e substitua status por run, review, stage ou rollback. Use pause ou stop para pedir interrupção, select claude para mudar a prioridade e note para adicionar uma instrução. Revise o diff da worktree. As verificações integradas cobrem diff, sintaxe Python e JSON. Execute os testes reais do projeto separadamente. Use accept com a evidência apenas após revisão humana. Nenhuma integração na branch original é automática.

Replace status with run, review, stage or rollback. Pause and stop request interruption. Use select to change priority. Inspect the worktree, run project-specific tests independently and accept only with evidence. No automatic merge. Use the same task ID after interruptions. Review the checkpoint before repeating any operation.

## Avaliação local / Local evaluation

Run `python3 -m orchestration.benchmark` from the repository root. It scores skill selection on 52 hand-labeled queries in Portuguese and English (`orchestration/benchmark_cases.json`), split into a 24-query dev set and a 28-query holdout set written before tuning. It reports top-1, top-3 and mean reciprocal rank for three methods, the context size of loading every skill versus the top three, and local CLI prerequisites. No model request is made by default.

Na raiz, execute `python3 -m orchestration.benchmark`. A avaliação usa 52 consultas rotuladas à mão (24 de ajuste e 28 de validação, escritas antes dos ajustes) e compara três métodos: `literal`, `concepts` (nome e descrição com sinônimos locais) e `bm25` (padrão: nome, descrição e texto verificado do procedimento, com radicais simples em português e inglês). Não usa embeddings neurais nem rede.

| Método / Method | Dev top-3 | Dev MRR | Holdout top-3 | Holdout MRR |
|---|---|---|---|---|
| literal | 16/24 | 0.626 | 21/28 | 0.652 |
| concepts | 21/24 | 0.793 | 21/28 | 0.650 |
| bm25 | 24/24 | 0.972 | 28/28 | 0.905 |

holdout2 (40 consultas): literal 32/40 e 0.714, concepts 31/40 e 0.669, bm25 40/40 e 0.921.

Com as skills no padrão 5.0, carregar as três primeiras inteiras usa em média 13.402 caracteres, contra 328.126 para todas (cerca de 4%). Pelo MCP, `skill_procedure` devolve só o núcleo (ativação, procedimento, segurança e aprovação), em média 2.719 caracteres por skill. Loading the top three whole skills averages 13,402 characters versus 328,126 for every skill; the MCP core averages 2,719 characters per skill. Characters are not billable tokens. Measured on 2026-12-13 with Python 3.13 on Linux. `tests/test_runtime.py` keeps holdout floors (top-3 ≥ 26, MRR ≥ 0.85) as a regression check. The labels are small and authored by one maintainer, so treat the numbers as a regression signal, not a general quality claim.

### Contexto e controle / Context and control

- `skills` permanece obrigatória quando indicada. A missão pode incluir `"optional_skills":["spreadsheet-report","android-engineer"]`. O controlador verifica os hashes e inclui no máximo uma opção relevante que caiba no limite de caracteres. O JSON enviado é compacto. O painel apresenta tokens e custos só quando informados.
- `optional_skills` allows at most one matching extra within the character budget. Required skills remain intact. The controller pins the content fingerprints at creation. Compact JSON reduces formatting overhead. Characters do not measure billable tokens.
- Após o prefixo de tarefa do comando status, use `remember arquivo.txt` para gravar uma nota local em texto claro no histórico privado. `recall planilha` imprime notas relacionadas. Não use dados sensíveis. A memória não entra no prompt nem no painel.
- Replace status with `remember file.txt` to persist a plaintext note and vector in the task journal. Use `recall spreadsheet` for local retrieval. Keep notes free of secrets. They stay out of provider requests and the dashboard.
- Só declare `"independent_steps":true` para etapas sem dependência entre si. Em estado ready, `prioritize planilha` grava a nova ordem das pendências por relevância. Não muda os critérios nem o plano original.
- Only declare independent steps when their order is immaterial. In ready state, `prioritize spreadsheet` reranks pending steps and saves a checkpoint. The original plan and criteria stay locked.

### Limite de uso e retomada / Usage limits and resuming

Quando um provedor responde com limite de uso (`quota`) ou de gasto (`budget`), o controlador grava no diário privado uma pausa até o horário informado pelo provedor ("retry after", "try again in"). Sem horário, usa 15 minutos para cota e 1 hora para gasto, com teto de 24 horas. A mesma etapa passa ao próximo provedor autorizado com a missão, os critérios e as instruções preservados. Enquanto a pausa vale, o provedor não é chamado. `status` mostra `cooldowns` e `resume_at`. Depois desse horário, um novo `run` devolve a tarefa ao provedor de maior prioridade, normalmente o original. Não há nova tentativa automática em segundo plano.

When a provider reports a usage (`quota`) or spending (`budget`) limit, the controller records a pause until the time the provider states, or 15 minutes for quota and 1 hour for budget, capped at 24 hours. The same step moves to the next authorized provider with the locked mission. A paused provider is never called early. `status` shows `cooldowns` and `resume_at`. After that time, the next `run` returns the task to the highest-priority provider. Nothing retries in the background. Tested with simulated provider responses only.

### MCP e isolamento / MCP and isolation

O SDK Python opcional `mcp` foi testado nas versões 1.29.0 e 2.3.0 (`python3 -m tests.runtime_integrations --mcp-only` testa só o MCP, sem Docker). Em um ambiente revisado, configure o cliente para iniciar `python3 -m orchestration.mcp_server` na raiz por stdio. Ferramentas somente leitura: `find_skills` (query e limit, nomes por BM25), `skill_info` (metadados públicos do catálogo) e `skill_procedure` (texto do `SKILL.md` verificado por hash e triagem; por padrão só o núcleo — ativação, procedimento, segurança e aprovação — e `sections='all'` ou `'example,errors'` para o resto). Nomes inválidos, desconhecidos ou de terceiros são recusados. Restrinja o ambiente do processo.

The optional MCP server requires the Python MCP SDK (tested with 1.29.0 and 2.3.0; add `--mcp-only` to the integration command to skip Docker). Launch the module above over stdio in a trusted checkout with minimal environment variables. It exposes three read-only tools over first-party skills: `find_skills`, `skill_info` and `skill_procedure` (hash-verified, screened text; core sections by default, `sections='all'` or a comma list for the rest). The server does not expose shell access, task state or provider controls.

Para a integração opcional, revise a imagem e baixe-a no Docker local com `docker pull python@sha256:5b5fe805d367f8f5a359ded6ab2652b7f9a206453ee6ee789c0045ba6ec15016`. Execute `python3 -m tests.runtime_integrations` para verificar o MCP e os dois validadores fixos em contêineres descartáveis sem rede ou volumes. Somente esses validadores usam Docker.

Review the pinned image before pulling it into a trusted local Docker daemon. The integration command starts temporary containers and a local MCP process. Only fixed JSON validators run inside Docker. Provider CLIs still run on the host. No arbitrary code submitted by a model is executed by the benchmark.

### Avaliação externa opcional / Optional live evaluation

A opção `--authorize-live-usd` do benchmark exige uma reserva positiva, Docker e os dois clientes configurados. Use somente após autorizar dados e gastos e configurar limites nos provedores. Pode enviar até quatro chamadas pagas. O valor é dividido em quatro reservas locais e não limita a fatura. O teste cria repositórios temporários com dados fictícios e avalia uma soma fixa. A revisão verifica apenas a menção ao resultado. Não publique saídas privadas.

The live option reserves one quarter of the supplied amount per call. Each direction tests a proposal and an independent review on the same synthetic task with roles reversed. The isolated validator compares the proposed JSON to the expected answer. A reviewer mentioning the expected number does not prove reasoning quality. This is a smoke test, not a model ranking or an induced provider outage. Set external spending controls first. When a provider fails, inspect the status before retrying. The dashboard lists the last 30 recorded attempts, including model identifiers when supplied.

## Orquestrador mestre e funções centrais (8.0) / Master orchestrator and central functions

`python3 -m orchestration.orchestrator "descrição da tarefa"` (ou a ferramenta MCP `plan_task`) devolve o menor plano capaz de cumprir a tarefa. O plano tem:

- **Nível de ativação:** 1, um agente, para pergunta ou revisão curta; 2, planejador, executor e auditor do departamento; 3, mais um perfil temporário (pesquisador ou testador); 4, mais os dois perfis; 5, equipes de dois ou três departamentos coordenadas pelo planejador principal.
- **Escolhas:** departamentos, agentes por papel e até três skills por departamento.
- **Etapas com dependências:** pesquisa, plano, execução, teste, auditoria e, no nível 5, integração e auditoria final.
- **Pontos de revisão humana:** departamentos regulados e riscos sensíveis.

Nada é executado e nenhum modelo é chamado. O departamento combina um índice BM25 de um documento por departamento (nomes, `keywords` de `departments.json`, missão, competências e ativação dos três agentes) com a melhor skill do departamento.

`orchestration/plan_cases.json` (60 tarefas) foi escrito antes do código. Os sinais e os parâmetros foram escolhidos só no conjunto dev. Medido no holdout:

- nível certo em 24 de 30 (sempre nível 2 acerta 7);
- departamento principal em 22 de 30 (só a melhor skill acerta 19);
- conjunto de departamentos em 22 de 30.

Os rótulos são de uma pessoa só; trate os números como sinal de regressão.

`orchestration/central.py` implementa as seis funções centrais como módulos determinísticos:

1. **Seletor de skills:** `select_skills` e `load_cores`, no máximo três núcleos por carga.
2. **Coordenador:** `ready_steps`, `conflicts` (dois agentes no mesmo arquivo) e `duplicates`.
3. **Memória:** `TaskStore`, com registros no formato de `task_schema.json` fora do Git, histórico, campos travados (objetivo, critérios, permissões), lock de escrita e `handoff` para outra IA continuar.
4. **Qualidade:** `VerificationLoop`, com tentativas limitadas, evidência obrigatória, comparação com a linha de base e aprovação só pelo auditor designado.
5. **Recursos e segurança:** `Budget` e `authorize`, em que planejador e auditor não escrevem, ações sensíveis exigem aprovação humana registrada e nenhum agente concede permissão a si mesmo.
6. **Gateway entre IAs:** `detect` (capacidades locais sem rede) e `export_agent`, que gera o mesmo agente para Codex (TOML), Claude Code (`.claude/agents/*.md`) e Gemini CLI (`.gemini/agents/*.md`). Os formatos foram conferidos na documentação oficial; o carregamento em cada cliente ainda não foi testado.

`plan_task` returns the smallest plan: activation level, teams, temporary researcher and tester profiles, up to three skills per department, ordered steps and human review points. Nothing runs and no model is called. `central.py` holds the six central functions: router, coordinator, task store with locked fields and handoff, bounded verification loop, budget and authorization, capability detection and agent export for Codex, Claude Code and Gemini CLI. Export formats follow the official docs; loading in each client is untested.
