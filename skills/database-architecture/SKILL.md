---
name: database-architecture
description: "Use para modelar persistência, definir índices e restrições ou alterar esquemas de forma compatível com dados existentes."
---

# Arquitetura e migrações de dados

## Quando usar

Use para modelar persistência, definir índices e restrições ou alterar esquemas de forma compatível com dados existentes.

## Ferramentas

Ferramenta de migração já adotada, console do banco em ambiente isolado, dados sintéticos representativos e plano de execução do mecanismo em uso.

## Procedimento

1. Escreva as consultas críticas, cardinalidades, volumes esperados e garantias de consistência. Mapeie entidades, chaves, propriedade dos registros e política de retenção.
2. Compare leituras, escritas, armazenamento e custo dos índices propostos. Use as regras de integridade do mecanismo e documente as que precisam ser garantidas pela aplicação.
3. Em uma cópia isolada, capture o plano inicial e teste dados ausentes, duplicados e no limite. Verifique bloqueios e impacto sobre leitores concorrentes.
4. Prepare uma migração incremental compatível com a versão anterior. Adicione campos antes de exigir seu preenchimento. Planeje preenchimento em lotes retomáveis e verificação de integridade.
5. Execute a migração sobre uma base vazia e outra já preenchida. Compare totais, referências e consultas antes e depois. Ensaie restauração ou reversão sem perder registros novos.

## Exemplo

Para uma listagem limitada por organização e ordenada por data, examine `EXPLAIN SELECT id FROM pedidos WHERE equipe_id = 7 ORDER BY criado_em DESC LIMIT 20` em dados sintéticos. Compare com um índice composto candidato e contabilize o custo de escrita.

## Aprovação

Os invariantes permanecem válidos, a versão anterior continua lendo durante a transição e há evidência reproduzível de tempo, bloqueios e recuperação.

## Tratamento de erros

Se surgirem duplicidades, interrompa a imposição de unicidade e gere uma contagem agregada para conciliação. Não exclua registros para fazer a migração passar.

## Limitações

Planos e sintaxe variam por mecanismo. EXPLAIN ANALYZE executa a consulta. Só use em contexto seguro. Não migre produção nem copie dados privados sem autorização.

## Referências oficiais

- [Planos de execução no PostgreSQL](https://www.postgresql.org/docs/current/using-explain.html)
- [Índices no Firestore](https://firebase.google.com/docs/firestore/query-data/index-overview)
- [Migrações em Room](https://developer.android.com/training/data-storage/room/migrating-db-versions)
