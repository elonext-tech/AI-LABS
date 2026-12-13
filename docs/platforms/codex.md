# Codex | Revisão de código · Code review

[Guia principal · Main guide](../ai-guide.md) · [OpenAI Codex](https://github.com/openai/codex) · [AGENTS.md](https://developers.openai.com/codex/guides/agents-md/)

Revise as instruções aplicáveis de `AGENTS.md` antes de começar. Preserve as regras existentes e use o texto abaixo apenas na tarefa. Execute em um checkout de teste autorizado. O modo de leitura limita gravações locais e ainda pode enviar contexto ao provedor.

Review the applicable `AGENTS.md` instructions first. Preserve existing rules and use the text below only in the task. Work in an authorized test checkout. Read-only mode limits local writes and may still transmit context to the provider.

**Verificação local / Local check**

```sh
codex --version
codex exec --help
```

**Consulta com possível consumo de cota / Request that may consume quota**

```sh
codex exec --sandbox read-only "Revise a paginação deste exemplo. Indique o arquivo, a hipótese e um teste com 21 registros. Não altere arquivos."
```

> Review pagination in this example. Give the filename, hypothesis and a test with 21 records. Leave all files unchanged.

**Aceite / Acceptance** · O teste precisa verificar que a terceira página contém exatamente um item. Confira `git status --short` antes e depois. Não considere uma proposta de teste como execução. / The test must check that page three holds one item. Compare `git status --short` before and after. A proposed test still needs execution.
