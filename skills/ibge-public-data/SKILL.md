---
name: ibge-public-data
description: "Use para buscar e usar dados públicos do IBGE com rigor: escolha da pesquisa certa (Censo, PNAD Contínua, pesquisas econômicas), consulta pelo SIDRA ou pela API de dados agregados, código da tabela e da variável registrados, nível geográfico, período e unidade conferidos, notas metodológicas lidas, citação com fonte e data de acesso e cuidado com comparações entre pesquisas diferentes. Não use para pesquisa de mercado primária com questionário (survey-questionnaire-design) nem para dimensionar o mercado inteiro (market-sizing)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Dados · Dados públicos"
  department: "data"
  reviewed: "2026-12-14"
---
# Dados públicos do IBGE

## Ativação

Use quando precisar de população, renda, número de domicílios, emprego ou dados econômicos por município, estado ou país para análise, mapa ou dimensionamento.
Não use para pesquisa própria com questionário (`survey-questionnaire-design`) nem para o cálculo completo de mercado (`market-sizing`).

## Entrada

- Pergunta e variável procurada.
- Nível geográfico e período.
- Uso pretendido (relatório, mapa, modelo).

## Procedimento

1. Identifique a pesquisa que mede a variável (Censo para retrato detalhado, PNAD Contínua para mercado de trabalho trimestral, pesquisas econômicas para empresas).
2. Encontre a tabela no SIDRA e anote o número da tabela, a variável e as classificações.
3. Consulte pela API de dados agregados para automatizar e registre a URL da consulta.
4. Confira nível geográfico, período de referência e unidade (pessoas, mil pessoas, R$ correntes).
5. Leia notas metodológicas: mudanças de série, estimativas com coeficiente de variação alto.
6. Guarde o arquivo bruto baixado com data de acesso.
7. Não compare valores de pesquisas ou anos com metodologias diferentes sem nota.
8. Cite fonte, tabela, período e data de acesso em toda saída.

## Exemplo

```python
import json, urllib.request
# Tabela e variável conferidas no SIDRA antes de consultar
url = ("https://servicodados.ibge.gov.br/api/v3/agregados/6579/periodos/2024/"
       "variaveis/9324?localidades=N6[3550308]")
with urllib.request.urlopen(url, timeout=30) as r:
    dados = json.load(r)
json.dump(dados, open("ibge_6579_2024_bruto.json", "w"))
serie = dados[0]["resultados"][0]["series"][0]
print(serie["localidade"]["nome"], serie["serie"])
# Fonte: IBGE, tabela 6579, variável 9324, período 2024, acesso em 14/12/2026
```

## Erros e alternativas

- Usar tabela sem anotar número e variável: ninguém refaz.
- Misturar unidades (pessoas e mil pessoas): confira a unidade.
- Comparar Censo com estimativa anual sem nota: metodologias diferem.
- Ignorar coeficiente de variação alto em recortes pequenos.

## Segurança

- Dados privados: dados do IBGE são agregados; não tente reidentificar pessoas cruzando bases.
- Permissões: uso de API pública sem credencial; respeite limites de uso.
- Valide a entrada (tabela, variável, período) e a saída (total conferido com o SIDRA).
- Rollback: arquivo bruto guardado com data de acesso para refazer.

## Aprovação

- [ ] Pesquisa adequada.
- [ ] Tabela e variável anotadas.
- [ ] Unidade e período conferidos.
- [ ] Citação completa.

## Colaboração

- `data-cleaning-pandas` — para tratar a tabela baixada.

## Validação

- Reproduzível: mesma consulta, mesmo resultado na data de acesso.
- Sucesso: número citado com fonte completa.
- Falha esperada: unidade divergente é detectada.
- Limites: estimativas por amostra têm erro; leia as notas.

## Capacidades e verificação

- **Com terminal:** consulte a API de agregados do IBGE e anote tabela e variável.
- **Sem terminal:** entregue o código e a análise marcados como não executados, sem números inventados.
- **Sem navegação ou API:** sem rede, não invente números do IBGE; entregue a consulta para rodar depois.
- **Contexto limitado:** a tabela e a variável.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate nenhum dado pessoal como dados.
- **Interrompa se:** a tabela ou a unidade não estiver anotada.

## Referências

- [IBGE: API de dados agregados (v3)](https://servicodados.ibge.gov.br/api/docs/agregados?versao=3) (consultado em 2026-12-14)
- [IBGE: SIDRA, ajuda](https://sidra.ibge.gov.br/ajuda)
- [IBGE: Programa de APIs](https://www.ibge.gov.br/api-program.html)
- Origem: conteúdo original EloNext, MIT.
