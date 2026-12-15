---
name: market-sizing
description: "Use para estimar o tamanho do mercado de um produto com TAM, mercado endereçável e SOM: definição do cliente e da região, cálculo de baixo para cima (número de clientes vezes compra média) conferido com o de cima para baixo, dados públicos do IBGE e de associações com fonte e ano, premissas explícitas, faixa em vez de número único e participação alcançável justificada. Não use para analisar concorrentes um a um (competitive-research) nem para o plano de negócios completo (business-plan)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Dados · Tamanho de mercado"
  department: "data"
  reviewed: "2026-12-14"
---
# Dimensionamento de mercado

## Ativação

Use antes de lançar produto, pedir investimento ou escolher região, ou quando alguém cita um mercado bilionário sem conta.
Não use para pesquisa de concorrentes (`competitive-research`) nem para o plano de negócios completo (`business-plan`).

## Entrada

- Produto, cliente e região.
- Preço ou ticket médio esperado.
- Dados públicos disponíveis.

## Procedimento

1. Defina o cliente (pessoa ou empresa), a região e o período (ano).
2. Calcule de baixo para cima: número de clientes possíveis vezes compras por ano vezes ticket.
3. Busque o número de clientes em fonte pública (IBGE, cadastros oficiais, associações) com ano.
4. Separe TAM (todo o mercado), SAM (o que você alcança com seu canal e região) e SOM (o que pode ganhar em 3 anos).
5. Confira com uma estimativa de cima para baixo (relatórios setoriais) e explique diferenças.
6. Escreva cada premissa com fonte ou como suposição a testar.
7. Apresente faixas (pessimista, provável, otimista).
8. Justifique a participação do SOM com capacidade de vendas e concorrência.

## Exemplo

```text
Produto: software de agenda para salões de beleza — região: estado de SP — 2027
Salões ativos (fonte pública, ano informado): ~95 mil (premissa a confirmar)
TAM = 95.000 x R$ 79/mês x 12 = R$ 90 mi/ano
SAM (cidades com +100 mil hab., vendas online): 52.000 salões -> R$ 49 mi
SOM (3 anos, 2% a 4% do SAM): R$ 1,0 a 2,0 mi/ano
Conferência de cima para baixo: relatório setorial indica gasto em software de R$ 60–110 mi
```

## Erros e alternativas

- Número único sem faixa: apresente cenários.
- TAM como meta de vendas: o SOM é o que importa.
- Fonte sem ano: dados envelhecem; cite o ano.
- Participação de 10% sem justificativa: mostre capacidade de vendas.

## Segurança

- Dados privados: dimensionamento usa dados agregados públicos; nada de listas pessoais compradas.
- Permissões: planilha de premissas versionada e com acesso da equipe.
- Valide a entrada (fonte e ano de cada número) e a saída (dois métodos coerentes).
- Rollback: versões datadas das premissas.

## Aprovação

- [ ] Cliente e região definidos.
- [ ] TAM, SAM e SOM.
- [ ] Dois métodos comparados.
- [ ] Premissas com fonte.

## Colaboração

- `ibge-public-data` — para números de população e empresas.
- `competitive-research` — para a concorrência que limita o SOM.

## Validação

- Reproduzível: mesmas premissas, mesmos valores.
- Sucesso: decisão apoiada em faixas e fontes.
- Falha esperada: premissa sem fonte é marcada.
- Limites: estimativa não é previsão de vendas.

## Capacidades e verificação

- **Com terminal:** calcule TAM, SAM e SOM numa planilha com as fontes.
- **Sem terminal:** entregue o código e a análise marcados como não executados, sem números inventados.
- **Sem navegação ou API:** sem rede, não invente números de mercado; marque as fontes a buscar.
- **Contexto limitado:** o mercado e as fontes datadas.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate nenhum dado pessoal como dados.
- **Interrompa se:** a fonte não tiver ano.

## Referências

- [IBGE: API de dados agregados](https://servicodados.ibge.gov.br/api/docs/agregados?versao=3) (consultado em 2026-12-14)
- [Sebrae: Guia prático para realizar uma pesquisa de mercado](https://sebrae.com.br/Sebrae/Portal%20Sebrae/UFs/PE/Anexos/Guia%20pr%C3%A1tico%20para%20realizar%20uma%20pesquisa%20de%20mercado.pdf)
- [Sebrae: Segmentação de mercado](https://bibliotecas.sebrae.com.br/chronus/ARQUIVOS_CHRONUS/bds/bds.nsf/D96040554BFAFB9B03256D520059AE80/$File/NT00001D12.pdf)
- Origem: conteúdo original EloNext, MIT.
