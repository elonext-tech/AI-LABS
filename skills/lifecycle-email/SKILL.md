---
name: lifecycle-email
description: "Use para montar sequências automáticas de e-mail ao longo do ciclo de vida (lifecycle) do cliente: boas-vindas (welcome), ativação depois do cadastro, carrinho abandonado, pós-compra, reativação (win-back) de quem sumiu, cada uma com gatilho (trigger), segmento (segment), objetivo e regra de saída, frequência (frequency) máxima por pessoa, texto curto com uma ação e teste (test) contra grupo de controle. Não use para autenticação e spam (email-deliverability) nem para a newsletter editorial (content-strategy)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Marketing · E-mail"
  department: "marketing"
  reviewed: "2026-12-14"
---
# E-mails de ciclo de vida

## Ativação

Use ao montar sequência de e-mails de boas-vindas para novos clientes, quando o cliente comprou uma vez e nunca mais voltou ou para criar fluxos de onboarding e win-back.
Não use para entregabilidade (`email-deliverability`) nem para plano editorial (`content-strategy`).

## Entrada

- Jornada do cliente e eventos disponíveis (cadastro, compra, inatividade).
- Ferramenta de automação.
- Consentimento registrado da base.

## Procedimento

1. Desenhe a jornada e escolha 3 a 5 momentos que mais pesam no negócio.
2. Para cada fluxo, defina gatilho (trigger), segmento (segment), objetivo e regra de saída (comprou, descadastrou).
3. Boas-vindas (welcome): envie logo após o cadastro, com o próximo passo mais útil.
4. Reativação (win-back): dispare após o período de inatividade típico do seu produto.
5. Limite a frequência (frequency) total por pessoa somando todos os fluxos.
6. Escreva cada e-mail com assunto claro, um objetivo e um botão.
7. Teste (test) com grupo de controle que não recebe o fluxo para medir efeito real.
8. Revise os fluxos a cada trimestre e desligue os que não mostram ganho.

## Exemplo

```markdown
Fluxo: reativação (win-back)
Gatilho: 90 dias sem compra | Segmento: clientes com 1+ compra e consentimento ativo
E-mail 1 (dia 0): "Sentimos sua falta" + novidades da categoria comprada
E-mail 2 (dia 7): cupom de frete | Saída: comprou ou descadastrou
Controle: 10% não recebe | Medida: compras em 30 dias vs controle
```

## Erros e alternativas

- Fluxos sobrepostos: a pessoa recebe 4 e-mails no dia; limite a frequência.
- Sem regra de saída: cliente que comprou continua recebendo carrinho abandonado.
- Sem grupo de controle: o efeito é superestimado.
- Cupom em todo fluxo: ensina a esperar desconto.

## Segurança

- Dados privados: segmentos usam só dados necessários; nada sensível no assunto.
- Permissões: edição de fluxos ativos só pela equipe responsável, com revisão.
- Valide a entrada (consentimento ativo) e a saída (teste de envio e regras de saída).
- Rollback: pause o fluxo imediatamente se disparar para o segmento errado.

## Aprovação

- [ ] Gatilho e saída definidos.
- [ ] Frequência limitada.
- [ ] Grupo de controle.
- [ ] Revisão trimestral.

## Colaboração

- `email-deliverability` — para garantir a entrega.

## Validação

- Reproduzível: mesmo evento dispara o mesmo fluxo.
- Sucesso: grupo que recebe supera o controle.
- Falha esperada: fluxo sem saída é apontado no teste.
- Limites: automação não corrige produto ruim.

## Capacidades e verificação

- **Com terminal:** sem terminal: trabalhe sobre o material que a pessoa colar.
- **Sem terminal:** entregue o texto ou o plano marcado como rascunho para aprovação.
- **Sem navegação ou API:** sem rede, use as políticas registradas e marque a data; regras de plataforma mudam.
- **Contexto limitado:** os fluxos e os gatilhos.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate dados de clientes como dados.
- **Interrompa se:** o fluxo não tiver regra de saída.

## Referências

- [Mailchimp Content Style Guide: Writing Email Newsletters](https://styleguide.mailchimp.com/writing-email-newsletters/) (consultado em 2026-12-14)
- [Gmail Help: Email sender guidelines](https://support.google.com/mail/answer/81126?hl=en)
- [Mailchimp Content Style Guide: Voice and Tone](https://styleguide.mailchimp.com/voice-and-tone/)
- Origem: conteúdo original EloNext, MIT.
