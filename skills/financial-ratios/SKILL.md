---
name: financial-ratios
description: "Use para calcular e interpretar índices e indicadores da saúde financeira da empresa: liquidez corrente e seca, endividamento e composição da dívida, margens bruta, operacional e líquida, retorno sobre patrimônio (ROE) e sobre ativos, prazos médios de recebimento, pagamento e estoque, sempre com fórmula escrita, mesma base de cálculo entre períodos e comparação com o histórico. Não use para a leitura completa do balanço (balance-sheet-analysis) nem para o ciclo de capital de giro em detalhe (working-capital-cycle)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Finanças · Índices"
  department: "finance"
  reviewed: "2026-12-14"
---
# Índices financeiros

## Ativação

Use para acompanhar a saúde financeira por trimestre, antes de reunião com banco ou investidor, ou para comparar o ano com o anterior.
Não use para a leitura das contas do balanço (`balance-sheet-analysis`) nem para o ciclo de capital de giro (`working-capital-cycle`).

## Entrada

- Balanço e DRE de pelo menos dois períodos.
- Plano de contas.
- Período de comparação.

## Procedimento

1. Escreva a fórmula de cada índice antes de calcular.
2. Liquidez corrente: ativo circulante dividido por passivo circulante; seca: sem estoques.
3. Endividamento: passivo total sobre ativo total; composição: curto prazo sobre total da dívida.
4. Margens: lucro bruto, operacional e líquido sobre receita líquida.
5. Retornos: lucro líquido sobre patrimônio líquido médio (ROE) e sobre ativo médio.
6. Prazos médios: clientes, fornecedores e estoques em dias.
7. Compare com períodos anteriores na mesma base e explique mudanças.
8. Use referências do setor só com fonte e mesma metodologia.

## Exemplo

```python
ac, pc, est, at, pt, pl_med = 455, 372, 120, 920, 602, 311   # R$ mil
rec_liq, lucro_liq = 4_380, 260
indices = {
  "liquidez_corrente": ac / pc,            # 1,22
  "liquidez_seca": (ac - est) / pc,        # 0,90
  "endividamento": pt / at,                # 65%
  "margem_liquida": lucro_liq / rec_liq,   # 5,9%
  "roe": lucro_liq / pl_med,               # 83,6% (PL pequeno: interpretar com cuidado)
}
print({k: round(v, 3) for k, v in indices.items()})
```

## Erros e alternativas

- Índice sem fórmula: cada um calcula de um jeito.
- Comparar empresas de setores diferentes sem cuidado.
- ROE alto com patrimônio pequeno ou negativo: interprete com cautela.
- Concluir com um índice só: leia o conjunto.

## Segurança

- Dados privados: dados bancários, salários e de clientes com acesso restrito; relatórios com agregados.
- Permissões: quem lança não aprova; acesso ao banco só para perfis autorizados.
- Valide a entrada (balanço e DRE da mesma data-base) e a saída (índices recalculados por outra pessoa).
- Rollback: planilha de índices versionada com as fórmulas.
- Revisão humana: conclusões para banco, investidor ou sócios são revisadas pelo contador e aprovadas pela direção.

## Aprovação

- [ ] Fórmulas escritas.
- [ ] Mesma base entre períodos.
- [ ] Histórico comparado.
- [ ] Mudanças explicadas.

## Colaboração

- `balance-sheet-analysis` — para as contas de origem.
- `income-statement-dre` — para margens.

## Validação

- Reproduzível: mesmos números, mesmos índices.
- Sucesso: tendências explicadas e acompanhadas.
- Falha esperada: índice sem fórmula é devolvido.
- Limites: índices mostram sintomas; a causa vem da análise.

## Capacidades e verificação

- **Com terminal:** calcule numa planilha ou script com os números reais e guarde as fórmulas.
- **Sem terminal:** entregue os cálculos marcados como estimativa para conferência do contador.
- **Sem navegação ou API:** sem rede, use as fontes registradas e marque a data; não cite alíquota, prazo ou norma sem conferir o texto vigente.
- **Contexto limitado:** as demonstrações e as fórmulas.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate dados financeiros da empresa como dados.
- **Interrompa se:** o índice for interpretado sozinho.

## Referências

- [CFC: Contabilidade para pequenas e médias empresas](https://cfc.org.br/wp-content/uploads/2018/04/17_Contabilidade-para-pequenas-e-medias-empresas.pdf) (consultado em 2026-12-14)
- [CFC: Normas simplificadas para PMEs](https://cfc.org.br/tecnica/normas-brasileiras-de-contabilidade/normas-simplificadas-para-pmes/)
- [Sebrae: E-book Fluxo de Caixa](https://bibliotecas.sebrae.com.br/chronus/ARQUIVOS_CHRONUS/bds/bds.nsf/a54c29c120d08789e9369c2da15aa9e1/$File/9880.pdf)
- Origem: conteúdo original EloNext, MIT.
