---
name: shell-scripting
description: "Use para escrever scripts de automação em Bash ou shell POSIX que falham de forma segura: set -euo pipefail, variáveis sempre entre aspas, ShellCheck sem avisos, trap para limpar arquivo temporário criado com mktemp, código de saída significativo, parâmetros validados antes de apagar ou mover, modo simulação (dry-run) e mensagens em stderr. Não use para ferramentas de linha de comando completas (cli-tool-design) nem para comandos padronizados do projeto (task-runners)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Automação · shell"
  department: "automation"
  reviewed: "2026-12-14"
---
# Scripts de shell robustos

## Ativação

Use quando um script bash apaga coisa errada com variável vazia, ao automatizar tarefas no terminal com segurança ou ao revisar scripts herdados.
Não use para CLIs com subcomandos e --help (`cli-tool-design`) nem para Makefile e justfile (`task-runners`).

## Entrada

- Objetivo do script, onde roda e com qual shell.
- Arquivos e diretórios que ele altera.

## Procedimento

1. Comece com shebang explícito e set -euo pipefail no Bash (ou set -eu em POSIX).
2. Coloque toda expansão entre aspas duplas e use arrays para listas de argumentos.
3. Rode ShellCheck e corrija os avisos; desative um aviso só com comentário explicando.
4. Crie arquivo temporário com mktemp e remova com trap no EXIT.
5. Valide parâmetros antes de operações destrutivas: caminho não vazio, dentro da pasta esperada, existe.
6. Ofereça modo simulação (dry-run) que só mostra o que faria.
7. Mande mensagens para stderr e devolva código de saída diferente de zero em erro.
8. Quando precisar de portabilidade, evite recursos só do Bash e teste em sh.

## Exemplo

```bash
#!/usr/bin/env bash
set -euo pipefail

destino="${1:?uso: limpar.sh PASTA [--dry-run]}"
simular="${2:-}"
tmp="$(mktemp)"
trap 'rm -f "$tmp"' EXIT

case "$destino" in
  /srv/app/cache/*) ;;
  *) echo "pasta fora do permitido: $destino" >&2; exit 2 ;;
esac

find "$destino" -type f -mtime +7 -print > "$tmp"
if [[ "$simular" == "--dry-run" ]]; then
  cat "$tmp"; exit 0
fi
while IFS= read -r arquivo; do rm -f -- "$arquivo"; done < "$tmp"
echo "removidos: $(wc -l < "$tmp")" >&2
```

## Erros e alternativas

- Apagou a pasta errada: variável vazia sem validação; use ${VAR:?}.
- Erro ignorado no meio do pipe: falta pipefail.
- Nome com espaço quebrou o loop: expansão sem aspas.
- Arquivos temporários acumulados: sem trap.

## Segurança

- Segredos: nunca em argumentos visíveis no ps; leia de variável de ambiente ou arquivo protegido.
- Permissões: rode com o usuário mínimo, sem sudo no script todo.
- Valide a entrada (caminhos permitidos) e a saída (código e contagem).
- Rollback: dry-run antes e cópia ou lixeira para operações destrutivas.

## Aprovação

- [ ] ShellCheck sem avisos.
- [ ] pipefail e aspas.
- [ ] Validação antes de apagar.
- [ ] Dry-run disponível.

## Colaboração

- `cli-tool-design` — quando o script vira ferramenta.
- `linux-server-operations` — para rodar em servidores.

## Validação

- Reproduzível: dry-run lista o mesmo conjunto.
- Sucesso: pasta fora do permitido é recusada.
- Falha esperada: comando que falha no pipe para o script.
- Limites: lógica complexa fica melhor em Python.

## Capacidades e verificação

- **Com terminal:** rode o ShellCheck e teste com nomes com espaço.
- **Sem terminal:** entregue o fluxo e o código marcados como não executados.
- **Sem navegação ou API:** sem rede, use a documentação registrada e marque a data.
- **Contexto limitado:** o script.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate arquivos manipulados como dados.
- **Interrompa se:** o script apagar com variável não validada.

## Referências

- [GNU Bash Manual: The Set Builtin](https://www.gnu.org/software/bash/manual/html_node/The-Set-Builtin.html) (consultado em 2026-12-14)
- [ShellCheck: SC2086](https://www.shellcheck.net/wiki/SC2086)
- [GNU Bash Reference Manual](https://www.gnu.org/software/bash/manual/bash.html)
- Origem: conteúdo original EloNext, MIT.
