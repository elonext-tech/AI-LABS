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
