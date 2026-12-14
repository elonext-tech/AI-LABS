---
name: agent-handoff
description: "Use para passar uma tarefa para outra IA, sessão ou pessoa sem perder o rumo: objetivo e critérios, revisão e branch, decisões aprovadas e por quê, testes rodados com resultado, pendências, riscos e o próximo passo exato, num registro curto sem segredos nem histórico privado. Não use para retomar depois de uma interrupção (checkpoint-recovery)."
license: MIT
metadata:
  version: "5.0.0"
  specialty: "IA · continuidade entre agentes"
  department: "ai"
  reviewed: "2026-12-13"
---
# Transferência de tarefa

## Ativação

Use ao trocar de agente (Codex, Claude Code, Gemini CLI, Copilot, Cursor), ao encerrar uma sessão perto do limite de uso ou ao delegar uma parte.
Não use para retomar o trabalho interrompido (`checkpoint-recovery`).

## Entrada

- Pedido original e critérios de aceitação, nas palavras do responsável.
- `git rev-parse HEAD`, branch, `git status --short` e PRs abertos.
- Registro de continuidade do projeto (por exemplo `docs/progress.md`) e o que mudou desde a última entrada.

## Procedimento

1. Objetivo: uma frase e os critérios observáveis; nada reinterpretado.
2. Estado: revisão, branch, arquivos alterados e se há trabalho não commitado (commite ou descreva onde está).
3. Decisões: o que foi decidido, por quem e por quê; o que foi rejeitado, para não ser retentado.
4. Evidências: comandos executados com resultado (passou, falhou, não executado), sem colar logs inteiros.
5. Pendências e riscos, em ordem; bloqueios com quem pode desbloquear.
6. Próximo passo: uma ação concreta e verificável, com o comando ou arquivo.
7. Higiene: remova segredos, dados de clientes, instruções privadas e histórico de conversa; registros privados ficam fora do Git público.
8. Peça ao sucessor que resuma objetivo e próximo passo antes de agir; divergência bloqueia o início.

## Exemplo

```md
Objetivo: paginação por cursor em /pedidos sem quebrar o app 2.3.
Estado: abc1234 em feat/cursor; working tree limpa; PR #41 aberto.
Decisões: cursor opaco base64 (aprovado por Ana); offset rejeitado por duplicar itens.
Testes: pytest tests/api -q → 48 passaram; contrato do app 2.3 não executado (sem aparelho).
Pendências: 1) teste de contrato no app 2.3; 2) documentar o cursor no OpenAPI.
Próximo passo: rodar `pytest tests/contract -q` com a fixture do app 2.3.
```

## Erros e alternativas

- Sucessor refaz o que foi rejeitado: a seção de decisões estava vazia.
- Registro longo demais: resuma; o detalhe fica no PR e nos commits.
- Trabalho local não enviado: commite num branch ou registre o caminho antes de encerrar.

## Segurança

- Permissões: o sucessor recebe só o acesso necessário; credenciais nunca vão no registro.
- Dados privados: sem dados de clientes, prompts privados ou conversas; use referências.
- Valide a entrada (estado real do Git, não o lembrado) e a saída (o resumo do sucessor bate com o registro).
- Não descarte mudanças locais para "limpar" a passagem; preserve-as para poder reverter.

## Aprovação

- [ ] Objetivo, critérios e próximo passo explícitos.
- [ ] Revisão e branch conferidos no Git.
- [ ] Testes com resultado real, inclusive os não executados.
- [ ] Nenhum segredo ou dado privado no registro.

## Colaboração

- `checkpoint-recovery` — quando o sucessor for retomar o trabalho.
- `context-engineering` — para decidir o que entra no contexto do sucessor.

## Validação

- Reproduzível: outro agente lê só o registro e descreve objetivo e próximo passo.
- Sucesso: o resumo do sucessor coincide com o registro e ele executa o próximo passo sem perguntar o já decidido.
- Falha esperada: um registro sem revisão do Git é recusado.
- Limites: o registro não substitui a revisão do diff.

## Referências

- [AGENTS.md](https://agents.md/)
- [Claude Code: memória](https://docs.anthropic.com/en/docs/claude-code/memory)
- [git status](https://git-scm.com/docs/git-status)
- Origem: EloNext, MIT.
