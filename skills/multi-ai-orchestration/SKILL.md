---
name: multi-ai-orchestration
description: "Use para dividir uma missão entre várias IAs ou agentes (Codex, Claude Code, Gemini CLI, Copilot, Cursor): entregas independentes com dependências explícitas, um único dono por arquivo, branch ou worktree por agente, contrato e critérios fixos, orçamento e limites, revisão isolada e integração controlada. Não use para a passagem de uma tarefa a um sucessor (agent-handoff)."
license: MIT
metadata:
  version: "5.0.0"
  specialty: "IA · orquestração"
  department: "ai"
  reviewed: "2026-12-13"
---
# Orquestração de várias IAs

## Ativação

Use quando a tarefa é grande o bastante para paralelizar ou exige especialidades diferentes.
Não use para trabalho pequeno (um agente basta) nem para a passagem a um sucessor (`agent-handoff`).

## Entrada

- Missão com objetivo, critérios e arquivos permitidos.
- Agentes disponíveis, o que cada um pode acessar e o custo autorizado.
- Dependências entre as partes.

## Procedimento

1. Divida em entregas com interface clara; desenhe o grafo de dependências (sem ciclos).
2. Um dono por arquivo ou módulo; quem não é dono propõe, não edita.
3. Cada agente trabalha em branch ou `git worktree` próprio a partir da mesma revisão.
4. Contrato fixo por entrega: objetivo, arquivos, critérios e comando de teste; mudanças no contrato passam pelo responsável.
5. Orçamento: limite de tentativas, tempo e gasto por agente; parar ao atingir.
6. Revise cada proposta isolada (testes e diff) antes de integrar; integração em ordem topológica.
7. Conflitos: o dono do arquivo resolve; nunca sobrescreva o trabalho de outro agente.
8. Registro central com estado de cada entrega para retomada.

## Exemplo

```sh
git worktree add ../tarefa-api feat/api      # agente A, dono de api/
git worktree add ../tarefa-ui  feat/ui       # agente B, dono de web/
# integração: api primeiro (ui depende do contrato), depois ui
```

Com o controlador local, cada provedor precisa estar autorizado no arquivo de rotas; por padrão nenhum está.

## Erros e alternativas

- Dois agentes editaram o mesmo arquivo: falhou a regra de dono; integre manualmente e reforce a divisão.
- Partes não encaixam: o contrato de interface não foi definido antes; pause e defina.
- Custo estourou: limites não estavam configurados no provedor; o limite local não garante a fatura.

## Segurança

- Permissões: cada agente com o mínimo de acesso; nenhum faz merge ou publica sozinho.
- Dados privados: não repasse workspaces inteiros, segredos ou dados de clientes a provedores externos.
- Valide a entrada (contrato e revisão base iguais para todos) e a saída (testes de cada entrega e da integração).
- Integração destrutiva (sobrescrever, force push) é proibida; reverter um merge é o caminho de rollback.

## Aprovação

- [ ] Grafo de dependências sem ciclos e dono por arquivo.
- [ ] Contratos fixos e orçamentos definidos.
- [ ] Cada entrega revisada isoladamente antes de integrar.
- [ ] Integração final testada.

## Colaboração

- `agent-handoff` — quando uma entrega muda de agente.
- `cross-agent-review` — para revisar propostas entre agentes.

## Validação

- Reproduzível: duas entregas independentes em worktrees a partir da mesma revisão.
- Sucesso: integração sem conflitos e testes passando após cada merge.
- Falha esperada: uma edição fora dos arquivos do contrato é recusada.
- Limites: compatibilidade com cada cliente de IA só vale onde foi testada.

## Referências

- [git worktree](https://git-scm.com/docs/git-worktree)
- [Anthropic: sistema de pesquisa multiagente](https://www.anthropic.com/engineering/multi-agent-research-system)
- [OpenAI Codex](https://developers.openai.com/codex/)
- Origem: EloNext, MIT.
