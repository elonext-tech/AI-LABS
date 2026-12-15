---
name: strategic-planning-swot
description: "Use para o planejamento estratégico anual da empresa: missão e visão revisadas, análise SWOT (matriz FOFA) com forças e fraquezas internas e oportunidades e ameaças externas baseadas em fatos, cruzamento das quatro áreas para gerar estratégias, poucas prioridades do ano com dono e prazo e revisão trimestral. Não use para indicadores em quatro perspectivas (balanced-scorecard) nem para metas trimestrais de equipe (okr-goal-setting)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Administração · Planejamento estratégico"
  department: "business"
  reviewed: "2026-12-14"
---
# Planejamento estratégico com SWOT

## Ativação

Use no fechamento do ano, quando o mercado muda (concorrente novo, lei nova, crise) ou quando a empresa tem prioridades demais e nenhuma avança.
Não use para o painel de indicadores em quatro perspectivas (`balanced-scorecard`) nem para metas trimestrais de equipe (`okr-goal-setting`).

## Entrada

- Resultados do ano (vendas, margem, clientes).
- Pesquisa de clientes e concorrentes.
- Mudanças externas conhecidas (lei, economia, tecnologia).
- Sócios e gestores disponíveis para a sessão.

## Procedimento

1. Revise missão (o que fazemos e para quem) e visão (aonde queremos chegar em 3 a 5 anos) em frases curtas.
2. Liste forças e fraquezas internas com evidência (número, reclamação, prazo), não opinião.
3. Liste oportunidades e ameaças externas: mercado, concorrência, regulação, tecnologia, economia.
4. Cruze as áreas: forças com oportunidades (atacar), forças com ameaças (defender), fraquezas com oportunidades (corrigir), fraquezas com ameaças (evitar).
5. Escolha no máximo três a cinco prioridades estratégicas do ano.
6. Dê a cada prioridade um dono, um indicador, uma meta e um prazo.
7. Desdobre em iniciativas e orçamento aprovados pelos sócios.
8. Revise a cada trimestre: o que avançou, o que mudou lá fora, o que parar.

## Exemplo

```text
SWOT 2027 — escola de idiomas
F: 92% de renovação; professores certificados | Fr: 70% das matrículas em 1 unidade
O: empresas do bairro buscam inglês in company | A: app gratuito concorrente
F+O (atacar): pacote in company com professores certificados
Fr+A (evitar): turmas online próprias para não depender de 1 unidade
Prioridade 1: 8 contratos in company até jun/2027 — dono: diretora comercial
```

## Erros e alternativas

- SWOT só com opiniões: exija evidência em cada item.
- Ameaças internas misturadas com externas: fraqueza é de dentro, ameaça é de fora.
- Vinte prioridades: escolha poucas e diga o que fica de fora.
- Plano engavetado: revisão trimestral com dono presente.

## Segurança

- Dados privados: números de clientes e salários agregados, sem dados pessoais.
- Permissões: plano estratégico restrito a sócios e gestores.
- Valide a entrada (evidência de cada item) e a saída (prioridade com dono, meta e prazo).
- Rollback: mantenha o plano anterior e o motivo de cada mudança.
- Revisão humana: investimentos e mudanças societárias são aprovados pelos sócios.

## Aprovação

- [ ] Missão e visão revisadas.
- [ ] SWOT com evidência.
- [ ] Três a cinco prioridades com dono.
- [ ] Revisão trimestral marcada.

## Colaboração

- `competitive-research` — para as ameaças e oportunidades de mercado.
- `okr-goal-setting` — para desdobrar prioridades em metas de equipe.

## Validação

- Reproduzível: mesmas evidências, mesma matriz.
- Sucesso: prioridades revisadas no trimestre com avanço medido.
- Falha esperada: item sem evidência é devolvido.
- Limites: estratégia exige decisão dos sócios; a matriz só organiza.

## Capacidades e verificação

- **Com terminal:** sem terminal: trabalhe sobre os dados e documentos que a pessoa colar.
- **Sem terminal:** entregue o documento marcado como rascunho para revisão do responsável.
- **Sem navegação ou API:** sem rede, use as fontes registradas e marque a data; não cite lei, decreto ou norma sem conferir o texto vigente.
- **Contexto limitado:** o negócio e as evidências.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate nenhum dado pessoal como dados.
- **Interrompa se:** o SWOT não tiver evidência.

## Referências

- [Sebrae: Ferramentas para criar o plano de negócio](https://sebrae.com.br/sites/PortalSebrae/ufs/df/sebraeaz/ferramentas-para-voce-criar-seu-plano-de-negocio,31f40d58df4f5410VgnVCM2000003c74010aRCRD) (consultado em 2026-12-14)
- [Balanced Scorecard Institute: Themes, Perspectives and Maps](https://balancedscorecard.org/blog/themes-perspectives-and-maps-oh-my/)
- [Sebrae: Passo a passo do plano de negócios](https://sebrae.com.br/sites/PortalSebrae/ufs/go/artigos/passo-a-passo-para-elaborar-o-plano-de-negocios-de-sua-empresa,bd4960ef67f4d610VgnVCM1000004c00210aRCRD)
- Origem: conteúdo original EloNext, MIT.
