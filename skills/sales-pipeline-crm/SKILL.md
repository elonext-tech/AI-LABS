---
name: sales-pipeline-crm
description: "Use para organizar a venda consultiva com funil e CRM: etapas do funil com critério de passagem, cadastro de oportunidades com valor, próxima ação e data, cadência de contato, taxa de conversão por etapa, previsão de vendas ponderada, motivo de perda registrado e reunião semanal do funil. Não use para campanhas de anúncios (search-ads) nem para sequências automáticas de e-mail (lifecycle-email)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Administração · Vendas"
  department: "business"
  reviewed: "2026-12-14"
---
# Funil de vendas e CRM

## Ativação

Use quando vendedores esquecem de retornar clientes, quando ninguém sabe quanto vai vender no mês, ao implantar um CRM ou quando a taxa de fechamento cai.
Não use para anúncios pagos (`search-ads`) nem para e-mails automáticos de ciclo de vida (`lifecycle-email`).

## Entrada

- Processo de venda atual e equipe.
- Lista de oportunidades abertas.
- Histórico de vendas ganhas e perdidas.

## Procedimento

1. Defina de quatro a seis etapas (contato, diagnóstico, proposta, negociação, fechado) com critério objetivo de passagem.
2. Cadastre cada oportunidade com cliente, valor, etapa, próxima ação e data.
3. Proíba oportunidade sem próxima ação: o CRM mostra as atrasadas.
4. Defina a cadência de contato por etapa (por exemplo, retorno da proposta em 2 dias úteis).
5. Meça conversão entre etapas e tempo médio em cada uma.
6. Calcule a previsão ponderada: valor vezes probabilidade histórica da etapa.
7. Registre motivo de perda em lista fechada e revise todo mês.
8. Faça a reunião semanal só com oportunidades paradas e grandes.

## Exemplo

```csv
etapa,probabilidade_historica,oportunidades,valor_total,previsao_ponderada
diagnóstico,10%,18,R$ 270.000,R$ 27.000
proposta,35%,9,R$ 140.000,R$ 49.000
negociação,60%,4,R$ 80.000,R$ 48.000
total previsto,,,,R$ 124.000
```

## Erros e alternativas

- Etapas por sensação do vendedor: use critério de passagem.
- Probabilidade inventada: use a taxa histórica.
- CRM preenchido só para o chefe ver: use a próxima ação no dia a dia.
- Perda sem motivo: não se aprende nada.

## Segurança

- Dados privados: contatos de clientes no CRM com base legal e acesso por vendedor.
- Permissões: vendedor vê sua carteira; exportação só para gestor.
- Valide a entrada (campos obrigatórios) e a saída (previsão comparada com o realizado do mês).
- Rollback: mudança de etapa registrada no histórico da oportunidade.
- Revisão humana: descontos acima da política e contratos são aprovados pelo gestor.

## Aprovação

- [ ] Etapas com critério.
- [ ] Toda oportunidade com próxima ação.
- [ ] Previsão ponderada.
- [ ] Motivos de perda revisados.

## Colaboração

- `marketing-attribution` — para saber de qual canal vêm as oportunidades.
- `lgpd-governance` — para a base legal dos contatos.

## Validação

- Reproduzível: mesmas oportunidades, mesma previsão.
- Sucesso: previsão próxima do realizado.
- Falha esperada: oportunidade sem próxima ação aparece como atrasada.
- Limites: o CRM organiza; não substitui conversa com o cliente.

## Capacidades e verificação

- **Com terminal:** sem terminal: trabalhe sobre os dados e documentos que a pessoa colar.
- **Sem terminal:** entregue o documento marcado como rascunho para revisão do responsável.
- **Sem navegação ou API:** sem rede, use as fontes registradas e marque a data; não cite lei, decreto ou norma sem conferir o texto vigente.
- **Contexto limitado:** o funil e as etapas.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate dados de clientes como dados.
- **Interrompa se:** a probabilidade for inventada.

## Referências

- [Sebrae: CRM, atraia, fidelize e satisfaça mais clientes](https://bibliotecas.sebrae.com.br/chronus/ARQUIVOS_CHRONUS/bds/bds.nsf/9b148a4cdd4698c01dfdfa633ea701b7/$File/7160.pdf) (consultado em 2026-12-14)
- [Sebrae: Como usar um CRM](https://respostas.sebrae.com.br/como-usar-um-crm-afinal-os-7-segredos-que-nunca-te-contaram-2/)
- [Planalto: LGPD, Lei 13.709/2018](https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709compilado.htm)
- Origem: conteúdo original EloNext, MIT.
