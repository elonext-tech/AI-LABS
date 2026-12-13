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

Run `python3 -m orchestration.benchmark` from the repository root. This compares keyword and concept retrieval on eight labeled queries and checks local CLI prerequisites. No model request is made by default. The examples exercise a small manually curated bilingual vocabulary, not a held-out evaluation of general intelligence.

Na raiz, execute `python3 -m orchestration.benchmark`. A comparação padrão mede acertos na primeira posição e nas três primeiras em oito consultas conhecidas. As durações variam. A busca usa vetores esparsos, similaridade de cosseno e termos equivalentes definidos localmente. Não usa embeddings neurais.

### Contexto e controle / Context and control

- `skills` permanece obrigatória quando indicada. A missão pode incluir `"optional_skills":["spreadsheet-report","android-engineer"]`. O controlador verifica os hashes e inclui no máximo uma opção relevante que caiba no limite de caracteres. O JSON enviado é compacto. O painel apresenta tokens e custos só quando informados.
- `optional_skills` allows at most one matching extra within the character budget. Required skills remain intact. The controller pins the content fingerprints at creation. Compact JSON reduces formatting overhead. Characters do not measure billable tokens.
- Após o prefixo de tarefa do comando status, use `remember arquivo.txt` para gravar uma nota local em texto claro no histórico privado. `recall planilha` imprime notas relacionadas. Não use dados sensíveis. A memória não entra no prompt nem no painel.
- Replace status with `remember file.txt` to persist a plaintext note and vector in the task journal. Use `recall spreadsheet` for local retrieval. Keep notes free of secrets. They stay out of provider requests and the dashboard.
- Só declare `"independent_steps":true` para etapas sem dependência entre si. Em estado ready, `prioritize planilha` grava a nova ordem das pendências por relevância. Não muda os critérios nem o plano original.
- Only declare independent steps when their order is immaterial. In ready state, `prioritize spreadsheet` reranks pending steps and saves a checkpoint. The original plan and criteria stay locked.

### MCP e isolamento / MCP and isolation

O SDK Python opcional `mcp` foi testado na versão 1.29.0. Em um ambiente revisado, configure o cliente para iniciar `python3 -m orchestration.mcp_server` na raiz por stdio. A única ferramenta, `find_skills`, recebe query e limit e retorna nomes públicos. Restrinja o ambiente do processo.

The optional MCP server requires the Python MCP SDK (tested with 1.29.0). Launch the module above over stdio in a trusted checkout with minimal environment variables. It exposes only public first-party skill lookup. The server does not expose shell access, task state or provider controls.

Para a integração opcional, revise a imagem e baixe-a no Docker local com `docker pull python@sha256:5b5fe805d367f8f5a359ded6ab2652b7f9a206453ee6ee789c0045ba6ec15016`. Execute `python3 -m tests.runtime_integrations` para verificar o MCP e os dois validadores fixos em contêineres descartáveis sem rede ou volumes. Somente esses validadores usam Docker.

Review the pinned image before pulling it into a trusted local Docker daemon. The integration command starts temporary containers and a local MCP process. Only fixed JSON validators run inside Docker. Provider CLIs still run on the host. No arbitrary code submitted by a model is executed by the benchmark.

### Avaliação externa opcional / Optional live evaluation

A opção `--authorize-live-usd` do benchmark exige uma reserva positiva, Docker e os dois clientes configurados. Use somente após autorizar dados e gastos e configurar limites nos provedores. Pode enviar até quatro chamadas pagas. O valor é dividido em quatro reservas locais e não limita a fatura. O teste cria repositórios temporários com dados fictícios e avalia uma soma fixa. A revisão verifica apenas a menção ao resultado. Não publique saídas privadas.

The live option reserves one quarter of the supplied amount per call. Each direction tests a proposal and an independent review on the same synthetic task with roles reversed. The isolated validator compares the proposed JSON to the expected answer. A reviewer mentioning the expected number does not prove reasoning quality. This is a smoke test, not a model ranking or an induced provider outage. Set external spending controls first. When a provider fails, inspect the status before retrying. The dashboard lists the last 30 recorded attempts, including model identifiers when supplied.
