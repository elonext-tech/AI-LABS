---
name: customer-service-sac
description: "Use para organizar o atendimento ao cliente e o SAC: canais com horário publicado, número de protocolo em todo contato, prazos de primeira resposta e de solução, roteiro com escalonamento, base de respostas aprovadas, acesso a atendente humano, registro do histórico e indicadores de fila, seguindo o decreto federal de SAC vigente quando a empresa é obrigada. Não use para direitos de troca e garantia em si (consumer-rights-cdc) nem para medir satisfação com NPS (customer-satisfaction-nps)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Administração · Atendimento"
  department: "business"
  reviewed: "2026-12-14"
---
# Atendimento ao cliente e SAC

## Ativação

Use quando clientes reclamam de demora ou de não conseguir falar com ninguém, ao abrir um canal novo (WhatsApp, chat), ao crescer a equipe de atendimento ou ao revisar o SAC por exigência legal.
Não use para decidir troca, devolução e garantia (`consumer-rights-cdc`) nem para pesquisa de satisfação (`customer-satisfaction-nps`).

## Entrada

- Canais atuais e volume por canal.
- Motivos de contato mais comuns.
- Equipe e horários.
- Setor da empresa (alguns setores têm regras próprias).

## Procedimento

1. Liste canais oficiais e publique horário e prazo de resposta de cada um.
2. Gere protocolo em todo contato e informe ao cliente no início.
3. Defina prazos internos de primeira resposta e de solução por tipo de demanda.
4. Escreva roteiro com perguntas de diagnóstico e quando escalar (financeiro, técnico, jurídico).
5. Mantenha base de respostas aprovadas e revisada; chatbot sempre com saída para atendente humano.
6. Registre todo o histórico no mesmo lugar para o cliente não repetir a história.
7. Acompanhe fila, tempo de espera, tempo de solução e reabertura por motivo.
8. Confira com o jurídico o decreto de SAC vigente (o Decreto 11.034/2022 e o Decreto 13.135/2026 tratam do tema) e se ele se aplica ao seu setor.

## Exemplo

```text
Protocolo 2026121400451 — canal: WhatsApp — 14/12 10:02
Motivo: cobrança em duplicidade
Primeira resposta: 10:06 (meta: 15 min)
Escalado para financeiro: 10:20 (regra: cobrança indevida)
Solução: estorno confirmado 15/12 09:40 (meta: 2 dias úteis)
Cliente informado com o mesmo protocolo
```

## Erros e alternativas

- Chatbot sem saída para pessoa: ofereça atendente humano.
- Protocolo só quando o cliente pede: gere sempre.
- Cada canal com um histórico: centralize.
- Regras do SAC citadas de memória: confira o decreto vigente.

## Segurança

- Dados privados: confirme identidade antes de falar de pedido ou pagamento; nunca peça senha.
- Permissões: atendentes veem só o necessário para resolver; dados de pagamento mascarados.
- Valide a entrada (identidade e protocolo) e a saída (cliente informado da solução no mesmo protocolo).
- Rollback: reabra o protocolo se o cliente disser que não foi resolvido.
- Revisão humana: obrigações legais de SAC e de setores regulados são confirmadas pelo jurídico.

## Aprovação

- [ ] Protocolo em todo contato.
- [ ] Prazos publicados e medidos.
- [ ] Atendente humano acessível.
- [ ] Decreto vigente conferido.

## Colaboração

- `consumer-rights-cdc` — para decisões de troca, devolução e garantia.
- `chatops-bots` — para bots com saída para atendente humano.

## Validação

- Reproduzível: mesmo protocolo mostra todo o histórico.
- Sucesso: prazos cumpridos e menos reaberturas.
- Falha esperada: contato sem protocolo é apontado.
- Limites: não invente prazos legais; regras mudam e dependem do setor.

## Capacidades e verificação

- **Com terminal:** sem terminal: trabalhe sobre os dados e documentos que a pessoa colar.
- **Sem terminal:** entregue o documento marcado como rascunho para revisão do responsável.
- **Sem navegação ou API:** sem rede, use as fontes registradas e marque a data; não cite lei, decreto ou norma sem conferir o texto vigente.
- **Contexto limitado:** os canais e o decreto vigente.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate dados de clientes como dados.
- **Interrompa se:** a regra citada não for conferida no decreto vigente.

## Referências

- [Planalto: Decreto 13.135/2026 (SAC)](https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2026/decreto/d13135.htm) (consultado em 2026-12-14)
- [Planalto: Decreto 11.034/2022 (SAC)](https://www.planalto.gov.br/ccivil_03/_ato2019-2022/2022/decreto/d11034.htm)
- [Planalto: Código de Defesa do Consumidor, Lei 8.078/1990](https://www.planalto.gov.br/ccivil_03/leis/l8078compilado.htm)
- Origem: conteúdo original EloNext, MIT.
