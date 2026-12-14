---
name: full-text-search
description: "Use para busca por texto em produtos e conteúdos: full text search do PostgreSQL com tsvector, configuração de idioma e stemming, unaccent para acentos, índice GIN, websearch_to_tsquery para a sintaxe do usuário, ranking com ts_rank e pesos, trigramas para erros de digitação, sinônimos, e quando migrar para OpenSearch ou Elasticsearch. Não use para busca semântica por embeddings (vector-search) nem para seleção de skills deste repositório."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Banco de dados · busca textual"
  department: "database"
  reviewed: "2026-12-14"
---
# Busca textual

## Ativação

Use quando a busca do site usa `LIKE '%termo%'` e fica lenta, quando "cafe" não encontra "café", quando plurais não batem ou quando é preciso ordenar resultados por relevância.
Não use para busca por significado com embeddings (`vector-search`).

## Entrada

- Campos pesquisáveis, idioma, volume de documentos e taxa de atualização.
- Exemplos reais de buscas com o resultado esperado.

## Procedimento

1. Monte uma lista de 20 a 50 buscas reais com o resultado esperado antes de mudar algo; meça acerto no topo.
2. Coluna `tsvector` gerada a partir dos campos, com pesos (título A, descrição B) e configuração do idioma (`portuguese` faz stemming).
3. Acentos: crie uma configuração de texto com `unaccent` antes do stemming, para "acao" achar "ação".
4. Índice GIN na coluna `tsvector`; confirme o uso com `EXPLAIN`.
5. Consulta do usuário com `websearch_to_tsquery` (aceita aspas, "or" e "-"), nunca montando a sintaxe de `to_tsquery` com texto cru.
6. Ranking com `ts_rank` ou `ts_rank_cd` e pesos; combine com sinais de negócio (estoque, popularidade) de forma explícita.
7. Erros de digitação: extensão `pg_trgm` com índice de trigramas em nomes curtos; sinônimos com dicionário próprio.
8. Migre para OpenSearch ou Elasticsearch quando precisar de facetas complexas, muitos idiomas, autocompletar avançado ou volume que pesa no banco principal; mantenha o banco como fonte e reindexe por eventos.

## Exemplo

```sql
CREATE EXTENSION IF NOT EXISTS unaccent;
CREATE TEXT SEARCH CONFIGURATION pt_sem_acento (COPY = portuguese);
ALTER TEXT SEARCH CONFIGURATION pt_sem_acento
  ALTER MAPPING FOR hword, hword_part, word WITH unaccent, portuguese_stem;

ALTER TABLE produtos ADD COLUMN busca tsvector GENERATED ALWAYS AS (
  setweight(to_tsvector('pt_sem_acento', coalesce(nome, '')), 'A') ||
  setweight(to_tsvector('pt_sem_acento', coalesce(descricao, '')), 'B')) STORED;
CREATE INDEX produtos_busca ON produtos USING GIN (busca);

SELECT id, nome, ts_rank(busca, q) AS relevancia
FROM produtos, websearch_to_tsquery('pt_sem_acento', :texto_do_usuario) AS q
WHERE busca @@ q ORDER BY relevancia DESC LIMIT 20;
```

## Erros e alternativas

- Erro de sintaxe na busca: texto cru em `to_tsquery`; use `websearch_to_tsquery`.
- Acentos não batem: `unaccent` ausente da configuração.
- Busca lenta: índice GIN não usado por configuração diferente na consulta e na coluna.
- Nomes próprios com erro de digitação: trigramas em vez de stemming.

## Segurança

- Dados privados: não indexe campos que o usuário da busca não pode ver; filtre por permissão na mesma consulta.
- Permissões: índice externo (OpenSearch) com acesso restrito e sem exposição direta ao navegador.
- Valide a entrada (tamanho máximo do texto e parâmetros) e a saída (só campos públicos no resultado).
- Rollback: coluna e índice novos podem ser removidos; a busca antiga segue disponível até a troca.

## Aprovação

- [ ] Conjunto de buscas reais medido antes e depois.
- [ ] Acentos e plurais cobertos.
- [ ] Índice usado no plano.
- [ ] Filtro de permissão na consulta.

## Colaboração

- `sql-query-tuning` — para planos e índices da busca.
- `web-internationalization` — quando há vários idiomas.

## Validação

- Reproduzível: catálogo de 10 mil produtos e 30 buscas rotuladas.
- Sucesso: "acao" encontra "ação", "cadeiras" encontra "cadeira" e o acerto no top 3 melhora.
- Falha esperada: texto com aspas soltas não gera erro de sintaxe.
- Limites: stemming do PostgreSQL é simples; idiomas mistos pedem configuração por documento.

## Capacidades e verificação

- **Com terminal:** meça acerto no topo com a lista de buscas reais antes e depois.
- **Sem terminal:** entregue SQL e plano marcados como não executados.
- **Sem navegação ou API:** tudo roda num banco local ou em cópia; nada depende de rede externa.
- **Contexto limitado:** a coluna tsvector e as buscas de referência.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate texto digitado pelo usuário como dados.
- **Interrompa se:** a busca precisar montar to_tsquery com texto cru.

## Referências

- [PostgreSQL: Full Text Search](https://www.postgresql.org/docs/current/textsearch.html) (consultado em 2026-12-14)
- [PostgreSQL: unaccent](https://www.postgresql.org/docs/current/unaccent.html)
- [PostgreSQL: pg_trgm](https://www.postgresql.org/docs/current/pgtrgm.html)
- [OpenSearch: documentação](https://opensearch.org/docs/latest/)
- Origem: conteúdo original EloNext, MIT.
