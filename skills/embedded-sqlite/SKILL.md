---
name: embedded-sqlite
description: "Use para usar SQLite embutido com segurança em apps móveis, desktop, CLIs e serviços pequenos: modo WAL, busy_timeout contra database is locked, um escritor por vez, PRAGMA foreign_keys ligado em cada conexão, tabelas STRICT, migrações com user_version, backup com VACUUM INTO ou API de backup e quando trocar por um servidor de banco. Não use para armazenamento no navegador (client-side-storage) nem para bancos de servidor (database-architecture)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Banco de dados · SQLite embutido"
  department: "database"
  reviewed: "2026-12-14"
---
# SQLite embutido

## Ativação

Use quando um app ou ferramenta guarda dados locais em SQLite, quando aparece `database is locked`, quando chaves estrangeiras não são respeitadas ou quando é preciso migrar o esquema no aparelho do usuário.
Não use para IndexedDB e armazenamento do navegador (`client-side-storage`) nem para PostgreSQL e MySQL no servidor (`database-architecture`).

## Entrada

- Plataforma (Android, iOS, desktop, CLI, servidor), número de processos e threads que escrevem.
- Versão do SQLite disponível e esquema atual com sua versão.

## Procedimento

1. Ative WAL (`PRAGMA journal_mode = WAL`): leitores não bloqueiam o escritor; o modo fica gravado no arquivo.
2. Em cada conexão: `PRAGMA busy_timeout` (ex.: 5000 ms) e `PRAGMA foreign_keys = ON`, que vem desligado por padrão.
3. Um escritor por vez: concentre escritas numa fila ou conexão; transações curtas com `BEGIN IMMEDIATE` para escrita.
4. Tabelas `STRICT` (SQLite 3.37 ou superior) para recusar tipo errado.
5. Migrações com `PRAGMA user_version`: cada passo numa transação, aplicados em ordem; teste a partir de cada versão já publicada.
6. Mudanças de tabela que o `ALTER TABLE` não suporta: crie tabela nova, copie, troque nomes, tudo numa transação, com chaves estrangeiras conferidas depois.
7. Backup: `VACUUM INTO 'arquivo'` ou API de backup; nunca copie o arquivo com o banco aberto e WAL ativo sem levar o `-wal`.
8. Troque por servidor quando houver muitos escritores em máquinas diferentes, rede de arquivos (NFS) ou acesso de vários serviços.

## Exemplo

```python
import sqlite3

MIGRACOES = [
    "CREATE TABLE tarefas (id INTEGER PRIMARY KEY, titulo TEXT NOT NULL, feita INTEGER NOT NULL DEFAULT 0) STRICT",
    "ALTER TABLE tarefas ADD COLUMN prazo TEXT",
]

def abrir(caminho: str) -> sqlite3.Connection:
    con = sqlite3.connect(caminho, isolation_level=None)
    con.execute("PRAGMA journal_mode = WAL")
    con.execute("PRAGMA busy_timeout = 5000")
    con.execute("PRAGMA foreign_keys = ON")
    versao = con.execute("PRAGMA user_version").fetchone()[0]
    for numero, sql in enumerate(MIGRACOES[versao:], start=versao + 1):
        con.execute("BEGIN IMMEDIATE")
        con.execute(sql)
        con.execute(f"PRAGMA user_version = {numero}")
        con.execute("COMMIT")
    return con
```

## Erros e alternativas

- `database is locked`: sem `busy_timeout`, transação de escrita longa ou vários escritores.
- Registros órfãos: `foreign_keys` desligado na conexão.
- Banco corrompido após cópia: arquivo copiado sem o `-wal` com o banco aberto.
- Migração quebra usuários antigos: só testada a partir da última versão.

## Segurança

- Dados privados: o arquivo fica no aparelho; use o armazenamento privado do app e cifra quando os dados são sensíveis.
- Permissões: arquivo só legível pelo app ou usuário; nada em pastas compartilhadas.
- Valide a entrada (consultas parametrizadas, nunca SQL montado com texto) e a saída (`PRAGMA integrity_check` após migrar em testes).
- Rollback: backup com `VACUUM INTO` antes da migração; falha restaura o arquivo anterior.

## Aprovação

- [ ] WAL, `busy_timeout` e `foreign_keys` em toda conexão.
- [ ] Migrações testadas a partir de cada versão publicada.
- [ ] Backup antes de migrar.

## Colaboração

- `database-architecture` — para modelagem, restrições e índices.
- `client-side-storage` — quando o app é web e o dado fica no navegador.

## Validação

- Reproduzível: banco de cada versão publicada do app e o script de migração.
- Sucesso: todas chegam à versão atual com `integrity_check` ok; 4 threads lendo e 1 escrevendo sem `database is locked`.
- Falha esperada: insert com chave estrangeira inexistente é recusado.
- Limites: recursos variam com a versão do SQLite embutida em cada plataforma.

## Capacidades e verificação

- **Com terminal:** teste migrações a partir de cada versão publicada com um banco de exemplo.
- **Sem terminal:** entregue SQL e plano marcados como não executados.
- **Sem navegação ou API:** tudo roda num banco local ou em cópia; nada depende de rede externa.
- **Contexto limitado:** o arquivo do banco e as migrações.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate arquivos de banco de usuários como dados.
- **Interrompa se:** o app precisar de vários escritores em máquinas diferentes.

## Referências

- [SQLite: Write-Ahead Logging](https://www.sqlite.org/wal.html) (consultado em 2026-12-14)
- [SQLite: PRAGMA statements](https://www.sqlite.org/pragma.html)
- [SQLite: STRICT tables](https://www.sqlite.org/stricttables.html)
- [SQLite: Appropriate uses](https://www.sqlite.org/whentouse.html)
- Origem: conteúdo original EloNext, MIT.
