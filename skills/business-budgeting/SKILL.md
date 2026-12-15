---
name: business-budgeting
description: "Use para montar e acompanhar o orçamento anual da empresa: premissas de vendas, preços e custos escritas, orçamento por área e por mês, despesas fixas e variáveis separadas, investimentos previstos, orçamento de caixa derivado, aprovação pela direção, comparação mensal de orçado contra realizado com explicação dos desvios e revisão trimestral (forecast). Não use para a projeção semanal de caixa (cash-flow-management) nem para o plano de negócios de uma empresa nova (business-plan)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Finanças · Orçamento"
  department: "finance"
  reviewed: "2026-12-14"
---
# Orçamento empresarial

## Ativação

Use no fim do ano para planejar o próximo, quando despesas fogem do controle ou quando cada área gasta sem limite combinado.
Não use para a projeção de caixa semanal (`cash-flow-management`) nem para o plano de negócios de empresa nova (`business-plan`).

## Entrada

- Resultado do ano anterior por mês.
- Metas e prioridades estratégicas.
- Responsáveis por área.

## Procedimento

1. Escreva premissas: volume de vendas, preços, inflação, reajustes salariais e contratos.
2. Orce receitas por mês com sazonalidade.
3. Orce custos variáveis como percentual das vendas e despesas fixas por área.
4. Inclua investimentos e financiamentos previstos.
5. Derive o orçamento de caixa a partir do resultado e dos prazos.
6. Aprove com a direção e comunique o limite de cada área.
7. Compare orçado e realizado todo mês e peça explicação para desvios acima do limite combinado.
8. Revise a previsão a cada trimestre sem apagar o orçamento original.

## Exemplo

```csv
conta,orcado_nov,realizado_nov,desvio,limite,explicacao
receita,420.000,398.000,-5,2%,-5%: atraso de 2 contratos (comercial)
custo_variavel,168.000,163.000,-3,0%,acompanha receita
marketing,25.000,31.500,+26%,10%,campanha Black Friday não orçada (aprovada em 03/11)
pessoal,140.000,139.200,-0,6%,ok
```

## Erros e alternativas

- Orçamento só com receitas otimistas: escreva premissas e cenários.
- Orçamento que ninguém acompanha: compare todo mês.
- Reescrever o orçamento para sumir com desvios: mantenha o original e faça forecast.
- Corte linear em todas as áreas: decida por prioridade.

## Segurança

- Dados privados: dados bancários, salários e de clientes com acesso restrito; relatórios com agregados.
- Permissões: quem lança não aprova; acesso ao banco só para perfis autorizados.
- Valide a entrada (premissas com fonte) e a saída (soma das áreas igual ao total aprovado).
- Rollback: versões do orçamento e do forecast datadas e preservadas.
- Revisão humana: aprovação do orçamento, cortes e investimentos são da direção; tributos e encargos confirmados com o contador.

## Aprovação

- [ ] Premissas escritas.
- [ ] Orçamento por área e mês.
- [ ] Orçado contra realizado mensal.
- [ ] Forecast trimestral.

## Colaboração

- `balanced-scorecard` — para ligar o orçamento às prioridades.
- `cash-flow-management` — para o caixa derivado.

## Validação

- Reproduzível: mesmas premissas, mesmo orçamento.
- Sucesso: desvios explicados todo mês.
- Falha esperada: desvio acima do limite sem explicação é cobrado.
- Limites: orçamento é plano, não previsão garantida.

## Capacidades e verificação

- **Com terminal:** calcule numa planilha ou script com os números reais e guarde as fórmulas.
- **Sem terminal:** entregue os cálculos marcados como estimativa para conferência do contador.
- **Sem navegação ou API:** sem rede, use as fontes registradas e marque a data; não cite alíquota, prazo ou norma sem conferir o texto vigente.
- **Contexto limitado:** as premissas e as áreas.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate dados financeiros da empresa como dados.
- **Interrompa se:** o orçamento original for reescrito para esconder desvios.

## Referências

- [Sebrae: Plano de Negócio](https://sebrae.com.br/sites/PortalSebrae/conteudos/planodeneg%C3%B3cio) (consultado em 2026-12-14)
- [Sebrae: E-book Fluxo de Caixa](https://bibliotecas.sebrae.com.br/chronus/ARQUIVOS_CHRONUS/bds/bds.nsf/a54c29c120d08789e9369c2da15aa9e1/$File/9880.pdf)
- [CFC: Normas simplificadas para PMEs](https://cfc.org.br/tecnica/normas-brasileiras-de-contabilidade/normas-simplificadas-para-pmes/)
- Origem: conteúdo original EloNext, MIT.
