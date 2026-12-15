---
name: data-quality-checks
description: "Use para que uma base ou relatório recorrente não publique dados errados: regras de qualidade escritas por coluna (completude, unicidade, faixa válida, formato, integridade entre tabelas, atualidade), verificação automática a cada carga, limite de tolerância, bloqueio ou alerta quando falha, dono de cada regra e histórico dos resultados. Não use para a limpeza pontual de uma planilha (data-cleaning-pandas) nem para testes de banco de dados da aplicação (database-testing)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Dados · Qualidade de dados"
  department: "data"
  reviewed: "2026-12-14"
---
# Verificações de qualidade de dados

## Ativação

Use quando um painel já mostrou número errado, quando cargas diárias alimentam relatórios importantes ou ao receber dados de terceiros todo mês.
Não use para limpeza pontual (`data-cleaning-pandas`) nem para testes do banco da aplicação (`database-testing`).

## Entrada

- Tabelas e colunas críticas.
- Consumidores dos dados (relatórios, modelos).
- Frequência da carga.

## Procedimento

1. Liste as colunas críticas e o que significa estar correto em cada uma.
2. Escreva regras: não nulo, único, faixa válida, formato, valores permitidos, chave existente na outra tabela.
3. Inclua atualidade: a última data carregada deve ser recente.
4. Inclua volume: linhas por carga dentro da faixa esperada.
5. Defina tolerância e ação por regra: bloquear a publicação ou só alertar.
6. Rode as regras automaticamente a cada carga, antes de atualizar relatórios.
7. Nomeie dono de cada regra e canal de alerta.
8. Guarde o histórico de resultados e revise regras que nunca falham ou falham sempre.

## Exemplo

```python
import pandas as pd
df = pd.read_parquet("pedidos_dia.parquet"); clientes = pd.read_parquet("clientes.parquet")
regras = {
  "pedido_id único": df["pedido_id"].is_unique,
  "valor > 0": (df["valor"] > 0).all(),
  "cliente existe": df["cliente_id"].isin(clientes["cliente_id"]).all(),
  "carga recente": df["data"].max() >= pd.Timestamp.today().normalize() - pd.Timedelta(days=1),
  "volume 800-5000": 800 <= len(df) <= 5000,
}
falhas = [k for k, ok in regras.items() if not ok]
if falhas:
    raise SystemExit(f"Publicação bloqueada: {falhas}")
```

## Erros e alternativas

- Regras só depois do erro: escreva para as colunas críticas antes.
- Alertas demais que ninguém lê: defina o que bloqueia e o que só avisa.
- Regra sem dono: ninguém corrige.
- Verificar depois de publicar: rode antes.

## Segurança

- Dados privados: relatórios de falha mostram contagens, não registros pessoais.
- Permissões: só o dono altera regras; histórico somente leitura.
- Valide a entrada (carga recebida) e a saída (regras aprovadas antes de publicar).
- Rollback: mantenha a última versão boa do relatório para voltar se a carga falhar.

## Aprovação

- [ ] Regras por coluna crítica.
- [ ] Atualidade e volume.
- [ ] Ação por falha.
- [ ] Dono e histórico.

## Colaboração

- `data-cleaning-pandas` — para corrigir a carga que falhou.
- `workflow-monitoring` — para alertas de cargas agendadas.

## Validação

- Reproduzível: mesma carga, mesmo resultado das regras.
- Sucesso: nenhum relatório publicado com regra crítica falhando.
- Falha esperada: carga atrasada bloqueia a publicação.
- Limites: regras pegam o que foi previsto; revise após cada incidente.

## Capacidades e verificação

- **Com terminal:** rode as verificações antes de publicar os dados.
- **Sem terminal:** entregue o código e a análise marcados como não executados, sem números inventados.
- **Sem navegação ou API:** sem rede, use os dados e a documentação registrados e marque a data.
- **Contexto limitado:** as colunas críticas e as regras.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate amostras de dados como dados.
- **Interrompa se:** a verificação só rodar depois de publicar.

## Referências

- [pandas: Indexing and selecting data](https://pandas.pydata.org/docs/user_guide/indexing.html) (consultado em 2026-12-14)
- [NIST/SEMATECH e-Handbook: Exploratory Data Analysis](https://www.itl.nist.gov/div898/handbook/eda/section3/eda35.htm)
- [PostgreSQL: Constraints](https://www.postgresql.org/docs/current/ddl-constraints.html)
- Origem: conteúdo original EloNext, MIT.
