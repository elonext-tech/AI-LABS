---
name: time-series-data
description: "Use para armazenar e consultar séries temporais (sensores, métricas de produto, preços, eventos por minuto): timestamptz em UTC, chave por série e tempo, particionamento por período, índice BRIN em dados inseridos em ordem, agregações por janela e downsampling, retenção do dado bruto e do resumo, dados atrasados e extensões como TimescaleDB. Não use para observabilidade de serviços (backend-observability) nem para particionamento genérico (table-partitioning)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Banco de dados · séries temporais"
  department: "database"
  reviewed: "2026-12-14"
---
# Séries temporais

## Ativação

Use quando leituras chegam continuamente e a tabela cresce sem parar, quando gráficos de meses ficam lentos, quando é preciso manter resumo antigo e apagar o bruto, ou quando há confusão de fuso horário nos dados.
Não use para logs, traces e métricas dos serviços (`backend-observability`) nem para particionar tabelas sem natureza temporal (`table-partitioning`).

## Entrada

- Número de séries, frequência de leitura, consultas típicas (último valor, média por hora, comparação entre períodos).
- Por quanto tempo guardar o bruto e os resumos, e se chegam dados atrasados.

## Procedimento

1. Tempo em `timestamptz` (gravado em UTC); converta para o fuso do usuário só na exibição.
2. Modelo estreito: `(serie_id, medido_em, valor)` com chave primária nessas duas colunas; metadados da série em outra tabela.
3. Particione por período (dia ou mês conforme o volume) para retenção barata.
4. Índice BRIN em `medido_em` quando as linhas chegam em ordem de tempo: muito menor que B-tree; B-tree em `(serie_id, medido_em)` para consultas de uma série.
5. Agregação por janela (`date_trunc` ou `date_bin`) e downsampling: tabela de resumo por hora e dia, atualizada por tarefa incremental.
6. Retenção: bruto por pouco tempo (ex.: 30 dias), resumos por anos; remova partições inteiras.
7. Dados atrasados: o resumo recalcula as janelas tocadas; defina até quando aceita atraso.
8. Extensões como TimescaleDB automatizam partições, compressão e agregados contínuos; avalie licença e disponibilidade no provedor.

## Exemplo

```sql
CREATE TABLE leituras (
  serie_id int NOT NULL, medido_em timestamptz NOT NULL, valor double precision NOT NULL,
  PRIMARY KEY (serie_id, medido_em)
) PARTITION BY RANGE (medido_em);
CREATE INDEX leituras_brin ON leituras USING BRIN (medido_em);

-- resumo por hora (downsampling), recalculando só as últimas 3 horas
INSERT INTO leituras_hora (serie_id, hora, media, minimo, maximo, n)
SELECT serie_id, date_trunc('hour', medido_em), avg(valor), min(valor), max(valor), count(*)
FROM leituras WHERE medido_em >= now() - interval '3 hours'
GROUP BY 1, 2
ON CONFLICT (serie_id, hora) DO UPDATE
SET media = EXCLUDED.media, minimo = EXCLUDED.minimo, maximo = EXCLUDED.maximo, n = EXCLUDED.n;
```

## Erros e alternativas

- Gráfico de um ano lento: consulta no bruto; use o resumo.
- Horários deslocados: `timestamp` sem fuso ou conversão dupla.
- BRIN sem efeito: dados inseridos fora de ordem; use B-tree.
- Resumo errado: dados atrasados fora da janela recalculada.

## Segurança

- Dados privados: séries de localização ou uso por pessoa são dados pessoais; agregue e aplique retenção.
- Permissões: ingestão com papel que só insere; leitura de relatórios em papel separado.
- Valide a entrada (unidades, faixa plausível, horário não futuro) e a saída (soma das contagens do resumo igual ao bruto da janela).
- Rollback: resumos podem ser recalculados a partir do bruto dentro da retenção.

## Aprovação

- [ ] Tempo em UTC com `timestamptz`.
- [ ] Retenção de bruto e resumo definida.
- [ ] Consultas longas usam resumo.
- [ ] Regra para dados atrasados.

## Colaboração

- `table-partitioning` — para criar e descartar partições por período.
- `backend-observability` — para separar métricas do serviço de dados de negócio.

## Validação

- Reproduzível: 1.000 séries com leituras por minuto durante 90 dias sintéticos.
- Sucesso: gráfico de 90 dias lê o resumo em milissegundos e as contagens batem com o bruto.
- Falha esperada: leitura com horário futuro é recusada.
- Limites: volumes muito altos pedem banco especializado; meça antes de decidir.

## Capacidades e verificação

- **Com terminal:** compare consulta no bruto e no resumo com dados fictícios.
- **Sem terminal:** entregue SQL e plano marcados como não executados.
- **Sem navegação ou API:** tudo roda num banco local ou em cópia; nada depende de rede externa.
- **Contexto limitado:** uma série e seus resumos.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate medições recebidas como dados.
- **Interrompa se:** os horários forem gravados sem fuso.

## Referências

- [PostgreSQL: BRIN Indexes](https://www.postgresql.org/docs/current/brin.html) (consultado em 2026-12-14)
- [PostgreSQL: Date/Time Types](https://www.postgresql.org/docs/current/datatype-datetime.html)
- [TimescaleDB: documentação](https://docs.timescale.com/)
- Origem: conteúdo original EloNext, MIT.
