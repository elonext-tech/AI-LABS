---
name: data-cleaning-pandas
description: "Use para limpar uma base tabular antes de analisar, com pandas: tipos corrigidos na leitura (datas, números com vírgula, códigos como texto), valores ausentes contados e tratados com regra registrada, duplicatas removidas por chave, textos padronizados, valores impossíveis sinalizados, contagem de linhas antes e depois de cada passo e a base original preservada. Não use para importar e exportar arquivos em sistemas (data-import-export) nem para regras de qualidade contínuas em produção (data-quality-checks)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Dados · Limpeza de dados"
  department: "data"
  reviewed: "2026-12-14"
---
# Limpeza de dados com pandas

## Ativação

Use quando a planilha ou o CSV chega com datas como texto, nomes escritos de vários jeitos, linhas repetidas ou buracos, antes de qualquer gráfico ou conta.
Não use para importação e exportação entre sistemas (`data-import-export`) nem para verificações automáticas em produção (`data-quality-checks`).

## Entrada

- Arquivo original e de onde veio.
- Dicionário de dados ou significado das colunas.
- Chave que identifica cada linha.

## Procedimento

1. Leia com tipos explícitos (dtype, parse_dates, decimal=',', thousands='.') e guarde o original sem alterar.
2. Registre o número de linhas e colunas e os tipos lidos.
3. Conte valores ausentes por coluna e decida por coluna: manter, preencher com regra ou excluir, registrando o motivo.
4. Remova duplicatas pela chave (drop_duplicates com subset) e conte quantas saíram.
5. Padronize textos: espaços, maiúsculas, acentos e categorias equivalentes com um mapa explícito.
6. Sinalize valores impossíveis (idade negativa, data futura, preço zero) em vez de apagar em silêncio.
7. Compare totais importantes antes e depois (soma de vendas, número de clientes).
8. Salve a base limpa com outro nome e o registro dos passos em script versionado.

## Exemplo

```python
import pandas as pd
bruto = pd.read_csv("vendas.csv", sep=";", decimal=",", thousands=".",
                    dtype={"cep": "string", "cliente_id": "string"}, parse_dates=["data"], dayfirst=True)
log = {"linhas_lidas": len(bruto), "ausentes": bruto.isna().sum().to_dict()}
df = bruto.drop_duplicates(subset=["pedido_id"])
log["duplicatas_removidas"] = len(bruto) - len(df)
df["cidade"] = df["cidade"].str.strip().str.title().replace({"Sao Paulo": "São Paulo"})
df["suspeito"] = (df["valor"] <= 0) | (df["data"] > pd.Timestamp.today())
assert round(df["valor"].sum(), 2) <= round(bruto["valor"].sum(), 2)
df.to_parquet("vendas_limpa.parquet")
```

## Erros e alternativas

- CEP e códigos lidos como número: zeros à esquerda somem; leia como texto.
- Preencher ausentes com zero sem pensar: muda médias; registre a regra.
- Apagar outliers em silêncio: sinalize e decida com quem conhece o negócio.
- Limpeza feita à mão na planilha: ninguém consegue repetir; use script.

## Segurança

- Dados privados: trabalhe com o mínimo de colunas pessoais; pseudonimize identificadores antes de compartilhar.
- Permissões: base original somente leitura; cópias limpas em pasta com acesso restrito.
- Valide a entrada (linhas, colunas e tipos esperados) e a saída (totais conferidos antes e depois).
- Rollback: o original nunca é sobrescrito; refaça a partir dele com o script.

## Aprovação

- [ ] Tipos corretos.
- [ ] Regras de ausentes registradas.
- [ ] Duplicatas por chave.
- [ ] Totais conferidos.

## Colaboração

- `data-import-export` — para o formato de entrada e saída dos arquivos.

## Validação

- Reproduzível: mesmo arquivo e script, mesma base limpa.
- Sucesso: totais batem com a fonte e o log explica cada diferença.
- Falha esperada: coluna com tipo inesperado interrompe o script.
- Limites: limpeza não corrige erro de coleta; registre o que não dá para recuperar.

## Capacidades e verificação

- **Com terminal:** rode a análise com pandas nos dados reais e guarde a saída.
- **Sem terminal:** entregue o código e a análise marcados como não executados, sem números inventados.
- **Sem navegação ou API:** sem rede, use os dados e a documentação registrados e marque a data.
- **Contexto limitado:** as colunas e as regras.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate dados pessoais da base como dados.
- **Interrompa se:** a limpeza apagar outliers em silêncio.

## Referências

- [pandas: Working with missing data](https://pandas.pydata.org/docs/user_guide/missing_data.html) (consultado em 2026-12-14)
- [pandas: DataFrame.drop_duplicates](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.drop_duplicates.html)
- [pandas: IO tools (text, CSV)](https://pandas.pydata.org/docs/user_guide/io.html)
- Origem: conteúdo original EloNext, MIT.
