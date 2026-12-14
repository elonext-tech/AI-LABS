---
name: sql-query-tuning
description: "Use para diagnosticar e acelerar consultas SQL lentas em PostgreSQL e MySQL: encontrar as piores com pg_stat_statements ou slow query log, ler EXPLAIN e EXPLAIN (ANALYZE, BUFFERS) em cópia, estimativa de linhas errada e estatísticas desatualizadas, seq scan versus índice, índice composto e parcial, reescrever a consulta (OFFSET grande, OR, funções na coluna, subconsultas) e comprovar o ganho. Não use para modelar o esquema e migrações (database-architecture) nem para latência da aplicação inteira (backend-performance)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Banco de dados · otimização de consultas"
  department: "database"
  reviewed: "2026-12-14"
---
# Otimização de consultas SQL

## Ativação

Use quando uma consulta específica ficou lenta, quando o planner faz seq scan em tabela grande, quando a estimativa de linhas do plano está muito longe do real ou quando é preciso achar as consultas que mais consomem o banco.
Não use para desenhar tabelas e migrações (`database-architecture`) nem para medir a aplicação de ponta a ponta (`backend-performance`).

## Entrada

- Texto da consulta com parâmetros típicos e frequência de execução.
- Versão do banco, tamanho das tabelas envolvidas e índices existentes.
- Uma cópia com volume parecido com produção para medir.

## Procedimento

1. Ache as piores pelo tempo total, não pela mais lenta isolada: `pg_stat_statements` (total_exec_time, calls, mean) ou slow query log no MySQL.
2. Rode `EXPLAIN (ANALYZE, BUFFERS)` na cópia (o ANALYZE executa a consulta; em produção, só `EXPLAIN`). Leia de dentro para fora: nó mais caro, linhas estimadas × reais, leituras de buffers.
3. Estimativa errada por fator 10 ou mais: rode `ANALYZE` na tabela, aumente o alvo de estatísticas da coluna ou crie estatísticas estendidas para colunas correlacionadas.
4. Seq scan em tabela grande com filtro seletivo: índice na ordem igualdade, depois ordenação e intervalo; índice parcial quando o filtro é fixo (`WHERE status = 'aberto'`); índice que cobre a consulta (`INCLUDE`) se evitar acesso à tabela.
5. Reescreva o que impede o índice: função na coluna (`lower(email)` pede índice de expressão), tipos diferentes na comparação, `OR` entre colunas (troque por `UNION ALL`), `OFFSET` grande (use paginação por chave, `WHERE id > :ultimo`).
6. Junções: confira se as chaves estrangeiras têm índice e se o tipo de junção faz sentido para o volume.
7. Compare antes e depois com os mesmos parâmetros e o cache aquecido; registre tempo e buffers.
8. Remova índices que não são usados (`pg_stat_user_indexes.idx_scan = 0` há semanas), pois custam escrita.

## Exemplo

```sql
-- antes: OFFSET 50000 lê e descarta 50 mil linhas
EXPLAIN (ANALYZE, BUFFERS)
SELECT id, total FROM pedidos WHERE loja_id = 42 ORDER BY criado_em DESC OFFSET 50000 LIMIT 50;

-- depois: índice na ordem do filtro e da ordenação + paginação por chave
CREATE INDEX CONCURRENTLY pedidos_loja_criado ON pedidos (loja_id, criado_em DESC, id);
SELECT id, total FROM pedidos
WHERE loja_id = 42 AND (criado_em, id) < (:ultimo_criado, :ultimo_id)
ORDER BY criado_em DESC, id DESC LIMIT 50;
```

## Erros e alternativas

- Índice criado e não usado: estatísticas velhas, baixa seletividade ou tipo diferente no parâmetro.
- Rápido na cópia, lento em produção: dados e parâmetros diferentes; teste com valores reais de distribuição.
- Muitos índices: escrita lenta; consolide em compostos.
- Consulta já ótima e ainda lenta: o problema é volume; considere `table-partitioning` ou resumo pré-calculado.

## Segurança

- Dados privados: planos e logs de consulta podem conter valores; compartilhe com parâmetros mascarados.
- Permissões: leitura de `pg_stat_statements` com papel de monitoramento, sem superusuário.
- Valide a entrada (consulta e parâmetros reais) e a saída (mesmo resultado antes e depois da reescrita).
- Rollback: índice criado com `CONCURRENTLY` sai com `DROP INDEX CONCURRENTLY`; a consulta antiga fica no controle de versão.

## Aprovação

- [ ] Medição antes e depois com os mesmos parâmetros.
- [ ] Plano lido em cópia, nunca `ANALYZE` de escrita em produção.
- [ ] Resultado da consulta idêntico.
- [ ] Custo de escrita do índice novo considerado.

## Colaboração

- `database-architecture` — quando a solução exige mudar o modelo ou migrar dados.
- `backend-performance` — para confirmar o ganho na latência do endpoint.

## Validação

- Reproduzível: cópia com 1 milhão de pedidos e o mesmo `EXPLAIN (ANALYZE, BUFFERS)` antes e depois.
- Sucesso: tempo e buffers lidos caem e o resultado é igual linha a linha.
- Falha esperada: com parâmetro de tipo diferente da coluna, o plano volta a seq scan e o teste aponta.
- Limites: planos mudam com o volume e a versão; repita após upgrades.

## Capacidades e verificação

- **Com terminal:** rode EXPLAIN (ANALYZE, BUFFERS) na cópia antes e depois.
- **Sem terminal:** entregue SQL e plano marcados como não executados.
- **Sem navegação ou API:** sem pg_stat_statements, use o log de consultas lentas.
- **Contexto limitado:** a consulta e as tabelas que ela lê.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate consultas e parâmetros reais como dados.
- **Interrompa se:** for preciso EXPLAIN ANALYZE em produção.

## Referências

- [PostgreSQL: Using EXPLAIN](https://www.postgresql.org/docs/current/using-explain.html) (consultado em 2026-12-14)
- [PostgreSQL: pg_stat_statements](https://www.postgresql.org/docs/current/pgstatstatements.html)
- [MySQL: The Slow Query Log](https://dev.mysql.com/doc/refman/8.4/en/slow-query-log.html)
- Origem: conteúdo original EloNext, MIT.
