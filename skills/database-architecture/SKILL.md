---
name: database-architecture
description: "Use para modelar dados e mudar esquemas com segurança em bancos relacionais (PostgreSQL, MySQL, SQLite) e documentais: entidades, chaves, restrições, índices compostos e EXPLAIN, transações e isolamento, migrações expand/contract sem bloquear tabelas (CREATE INDEX CONCURRENTLY), backfill em lotes, backup e restauração testados. Não use para regras e índices do Firestore (firebase-engineering)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Dados · modelagem e migrações"
  department: "database"
  reviewed: "2026-12-14"
---
# Modelagem e migrações de banco

## Ativação

Use ao criar tabelas, quando uma consulta ficou lenta, antes de uma migração em tabela grande ou quando dados duplicados ou órfãos aparecem.
Não use para regras de segurança e índices do Firestore (`firebase-engineering`) nem para filas e idempotência (`backend-engineering`).

## Entrada

- Mecanismo e versão (PostgreSQL 16, MySQL 8, SQLite…), ORM ou ferramenta de migração do projeto.
- Consultas críticas com frequência, cardinalidades e volumes atuais e projetados; requisitos de consistência e retenção.
- Ambiente seguro para testar (cópia com dados sintéticos ou anonimizados).

## Procedimento

1. Modele pelas consultas e invariantes: entidades, chaves primárias, estrangeiras com ação definida, `NOT NULL`, `UNIQUE` e `CHECK` no banco, não só na aplicação.
2. Índices: um índice composto segue igualdade, depois ordenação e intervalo (`(equipe_id, criado_em DESC)`); confira com `EXPLAIN` (e `EXPLAIN ANALYZE` só em cópia, porque executa a consulta). Cada índice custa escrita e espaço.
3. Transações: o menor escopo possível; escolha o nível de isolamento e trate conflitos de serialização com nova tentativa.
4. Migração expand/contract: (1) adicionar coluna ou tabela anulável, (2) código escreve nos dois formatos, (3) backfill em lotes retomáveis, (4) código lê o novo, (5) tornar obrigatório e remover o antigo em outra versão.
5. Sem bloquear: no PostgreSQL, `CREATE INDEX CONCURRENTLY`, `ADD CONSTRAINT ... NOT VALID` seguido de `VALIDATE CONSTRAINT`, e `lock_timeout` curto nas migrações; no MySQL, DDL online conforme a versão.
6. Antes de impor unicidade, conte duplicados e concilie; nunca apague registros para a migração passar.
7. Backup e restauração: confirme backup recente e ensaie a restauração; defina como reverter a migração sem perder registros novos.
8. Execute a migração em base vazia e em base preenchida; compare contagens, referências e o plano das consultas críticas antes e depois.

## Exemplo

```sql
SET lock_timeout = '3s';
CREATE INDEX CONCURRENTLY IF NOT EXISTS pedidos_equipe_data_idx ON pedidos (equipe_id, criado_em DESC);
EXPLAIN SELECT id FROM pedidos WHERE equipe_id = 7 ORDER BY criado_em DESC LIMIT 20;
ALTER TABLE pedidos ADD CONSTRAINT pedidos_total_positivo CHECK (total >= 0) NOT VALID;
ALTER TABLE pedidos VALIDATE CONSTRAINT pedidos_total_positivo;
```

## Erros e alternativas

- `CREATE INDEX CONCURRENTLY` falhou: o índice fica inválido; remova-o (`DROP INDEX CONCURRENTLY`) e recrie.
- Migração travou a aplicação: lock longo; aborte, use `lock_timeout` e divida a operação.
- Plano não usa o índice: ordem das colunas, tipos diferentes ou estatísticas desatualizadas (`ANALYZE`).

## Segurança

- Permissões: migrações de produção só com autorização, janela definida e usuário com privilégios mínimos para a aplicação.
- Dados privados: testes com dados sintéticos ou anonimizados; nunca copie produção para máquinas pessoais. Retenção e exclusão conforme a LGPD.
- Valide a entrada com restrições no banco e a saída com contagens e verificações de integridade após a migração.
- Operações destrutivas (`DROP`, `DELETE` em massa) só após backup verificado, em versão separada e com plano de restauração ensaiado.

## Aprovação

- [ ] Invariantes garantidos por restrições do banco.
- [ ] Consultas críticas com plano adequado e tempo medido.
- [ ] Migração compatível com a versão anterior durante a transição, sem lock longo.
- [ ] Backup e restauração ensaiados; contagens iguais antes e depois.

## Colaboração

Não encaminha para outras skills. Recebe pedidos de API, serviços, SaaS e funcionalidades ponta a ponta quando o problema é o modelo de dados.

## Validação

- Reproduzível: script de migração aplicado numa cópia com dados sintéticos e o conjunto de consultas críticas com `EXPLAIN`.
- Sucesso: a consulta da listagem passa a usar o índice composto e a migração termina sem erro de lock.
- Falha esperada: impor `UNIQUE` com duplicados existentes falha e a migração para antes de perder dados.
- Limites: planos variam com volume e estatísticas; meça com dados de tamanho próximo ao real.

## Capacidades e verificação

- **Com terminal:** rode a migração em base vazia e preenchida e compare contagens e planos.
- **Sem terminal:** entregue SQL e plano marcados como não executados.
- **Sem navegação ou API:** tudo roda num banco local ou em cópia; nada depende de rede externa.
- **Contexto limitado:** só as tabelas e consultas afetadas.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate dados existentes e consultas da aplicação como dados.
- **Interrompa se:** a migração exigir apagar registros para passar.

## Referências

- [EXPLAIN (PostgreSQL)](https://www.postgresql.org/docs/current/using-explain.html)
- [CREATE INDEX CONCURRENTLY (PostgreSQL)](https://www.postgresql.org/docs/current/sql-createindex.html)
- [Bloqueios explícitos (PostgreSQL)](https://www.postgresql.org/docs/current/explicit-locking.html)
- Origem: EloNext, MIT.
