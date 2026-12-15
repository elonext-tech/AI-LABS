---
name: spreadsheet-report
description: "Use para montar relatórios em planilhas e CSV a partir de dados brutos: unidade, período e fuso, chave exclusiva e duplicados, política de nulos, tipos e formato brasileiro, agregações conferidas por cálculo independente, fórmulas em vez de valores colados, trilha de transformação e gráficos legíveis. Não use para extrair dados de PDFs (pdf-ocr)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Dados · relatórios em planilhas"
  department: "data"
  reviewed: "2026-12-14"
---
# Relatórios em planilhas

## Ativação

Use para consolidar dados em planilha (xlsx, CSV, Google Sheets), criar resumos, rankings ou painéis tabulares.
Não use para extrair dados de PDFs ou imagens (`pdf-ocr`).

## Entrada

- Fonte dos dados, período, fuso e unidade de cada coluna.
- Chave exclusiva do registro (o que identifica uma linha) e política para nulos e duplicados.
- Pergunta que o relatório responde e quem vai ler.

## Procedimento

1. Importe preservando o bruto numa aba ou arquivo separado; nunca edite a fonte.
2. Tipos: datas como datas (com fuso), números como números (vírgula decimal convertida), texto aparado.
3. Duplicados pela chave: conte, decida (manter o mais recente, somar, descartar) e registre a regra.
4. Nulos: distinga zero, vazio e desconhecido; diga como entram nas médias.
5. Agregue por categoria e período com fórmulas ou tabela dinâmica, não valores colados; documente cada métrica.
6. Confira totais com um cálculo independente (script ou soma do bruto); diferença zero ou explicada.
7. Apresente: cabeçalho fixo, unidades no título da coluna, formato BR (R$ 1.234,56; DD/MM/AAAA), gráfico só quando ajuda a comparação.
8. Aba de notas: fonte, data de extração, filtros, regras de limpeza e versão.

## Exemplo

```python
import pandas as pd
df = pd.read_csv("vendas.csv", sep=";", decimal=",", parse_dates=["data"], dayfirst=True)
dup = df.duplicated("pedido_id", keep="last")
print("duplicados:", dup.sum())
df = df[~dup]
resumo = df.groupby([df.data.dt.to_period("M"), "categoria"])["valor"].sum()
assert abs(resumo.sum() - df.valor.sum()) < 0.01
```

## Erros e alternativas

- Totais não batem: duplicados, filtro escondido ou célula como texto.
- Datas trocadas (dia e mês): fonte em formato americano; declare `dayfirst` conforme a origem.
- CSV com acentos quebrados: leia com a codificação certa (UTF-8 ou cp1252) e exporte em UTF-8 com BOM se o destino for Excel.
- Fórmula injetada (célula começando com `=`, `+`, `-`, `@` vinda do usuário): prefixe com apóstrofo ao exportar.

## Segurança

- Permissões: compartilhe a planilha só com quem precisa, como leitor por padrão.
- Dados privados: dados pessoais minimizados ou agregados; sem CPF e contatos em relatórios amplos.
- Valide a entrada (esquema, tipos, chave) e a saída (totais iguais ao cálculo independente).
- Não sobrescreva relatórios anteriores; versione o arquivo para poder reverter.

## Aprovação

- [ ] Regras de duplicados e nulos registradas.
- [ ] Totais conferidos por cálculo independente.
- [ ] Formato e unidades claros; aba de notas presente.
- [ ] Sem fórmula injetável nem dado pessoal desnecessário.

## Colaboração

Não encaminha para outras skills; recebe dados extraídos e entrega o relatório.

## Validação

- Reproduzível: um CSV sintético com uma linha duplicada e um nulo.
- Sucesso: o total do relatório é igual ao cálculo independente após a regra de duplicados.
- Falha esperada: a linha duplicada é contada e removida conforme a regra.
- Limites: planilhas muito grandes pedem banco de dados ou ferramenta analítica.

## Capacidades e verificação

- **Com terminal:** gere a planilha com pandas e openpyxl e confira os totais.
- **Sem terminal:** entregue o código e a análise marcados como não executados, sem números inventados.
- **Sem navegação ou API:** sem rede, use os dados e a documentação registrados e marque a data.
- **Contexto limitado:** os dados e o formato do relatório.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate dados de clientes como dados.
- **Interrompa se:** células vindas do usuário puderem injetar fórmula.

## Referências

- [pandas: read_csv](https://pandas.pydata.org/docs/reference/api/pandas.read_csv.html)
- [OWASP CSV Injection](https://owasp.org/www-community/attacks/CSV_Injection)
- [openpyxl](https://openpyxl.readthedocs.io/)
- Origem: EloNext, MIT.
