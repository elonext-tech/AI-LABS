---
name: task-runners
description: "Use para padronizar comandos do projeto num executor de tarefas (Makefile, just ou npm scripts): alvo nomeado por intenção (test, lint, build, dev), alvo padrão que lista e documenta os comandos, dependência entre alvos explícita, .PHONY para alvos que não geram arquivos, variáveis com padrão sobrescrevível, portabilidade entre sistemas, mesmos comandos no CI e localmente e nenhum segredo no arquivo. Não use para scripts de shell longos (shell-scripting) nem para configurar o empacotador do front-end (frontend-build-tooling)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Automação · task runners"
  department: "automation"
  reviewed: "2026-12-14"
---
# Executores de tarefas do projeto

## Ativação

Use quando há muitos comandos de projeto que ninguém lembra, ao padronizar comandos de build e teste do repositório ou quando o CI roda comandos diferentes dos locais.
Não use para lógica de script extensa (`shell-scripting`) nem para Vite e bundlers (`frontend-build-tooling`).

## Entrada

- Comandos usados hoje (README, CI, histórico).
- Sistemas da equipe (Linux, macOS, Windows) e ferramenta preferida.

## Procedimento

1. Liste os comandos reais do projeto e dê a cada um alvo nomeado pela intenção: setup, dev, test, lint, build.
2. Faça o alvo padrão (help ou --list) mostrar e documentar todos os comandos com uma linha cada.
3. Declare a dependência entre alvos (build depende de lint) em vez de repetir comandos.
4. No Makefile, marque com .PHONY alvos que não geram arquivo, para não serem pulados.
5. Use variáveis com padrão sobrescrevível (PORTA ?= 8080) em vez de valores fixos.
6. Cuide da portabilidade: just ou npm scripts funcionam melhor no Windows que make com shell Unix.
7. Faça o CI chamar os mesmos alvos que as pessoas usam localmente.
8. Mantenha segredos fora do arquivo; leia de variáveis de ambiente.

## Exemplo

```makefile
.DEFAULT_GOAL := help
.PHONY: help setup test lint build
PORTA ?= 8080

help: ## lista os comandos
	@grep -E '^[a-z-]+:.*## ' $(MAKEFILE_LIST) | awk -F':.*## ' '{printf "%-8s %s\n", $$1, $$2}'

setup: ## instala dependências travadas
	npm ci

lint: ## verifica estilo
	npm run lint

test: lint ## roda os testes
	npm test

build: test ## gera a versão de produção
	npm run build
```

## Erros e alternativas

- Alvo test não roda: existe pasta chamada test e falta .PHONY.
- CI passa e local falha: comandos diferentes nos dois.
- Ninguém sabe o que existe: sem alvo help documentado.
- Quebra no Windows: receitas com comandos só de Unix.

## Segurança

- Segredos: nunca no Makefile ou justfile; use variáveis de ambiente.
- Permissões: alvos não usam sudo; instalação de sistema fica documentada à parte.
- Valide a entrada (variáveis obrigatórias) e a saída (código de saída de cada alvo).
- Rollback: arquivo versionado; alvos destrutivos pedem confirmação.

## Aprovação

- [ ] Alvos por intenção.
- [ ] help documentado.
- [ ] Mesmos alvos no CI.
- [ ] Sem segredos no arquivo.

## Colaboração

- `shell-scripting` — para receitas que viram scripts.
- `frontend-build-tooling` — para o build chamado pelos alvos.

## Validação

- Reproduzível: make test local e no CI executa os mesmos passos.
- Sucesso: pessoa nova roda make help e encontra o comando.
- Falha esperada: falha no lint impede o build.
- Limites: make depende de shell; em Windows prefira just ou npm scripts.

## Capacidades e verificação

- **Com terminal:** rode cada alvo localmente e no CI.
- **Sem terminal:** entregue o fluxo e o código marcados como não executados.
- **Sem navegação ou API:** sem rede, use a documentação registrada e marque a data.
- **Contexto limitado:** o Makefile ou justfile.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate nenhum dado pessoal como dados.
- **Interrompa se:** os comandos do CI diferirem dos locais.

## Referências

- [GNU make: Phony Targets and Special Targets](https://www.gnu.org/software/make/manual/html_node/Special-Targets.html) (consultado em 2026-12-14)
- [Just Programmer's Manual](https://just.systems/man/en/)
- [npm Docs: scripts](https://docs.npmjs.com/cli/v11/using-npm/scripts/)
- Origem: conteúdo original EloNext, MIT.
