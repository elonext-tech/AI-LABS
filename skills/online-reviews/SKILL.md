---
name: online-reviews
description: "Use para cuidar das avaliações (review) de clientes e da reputação (reputation) da empresa: pedir avaliação a todo cliente (customer) sem incentivo (incentive) condicionado à nota, resposta (response) educada e rápida, inclusive às negativas, sem expor dados do cliente, denúncia (report) de avaliação falsa (fake) ou abusiva pelo canal da plataforma, nunca comprar ou escrever avaliações, respeito à política (policy) de cada plataforma e às regras da FTC e do consumidor, e aprendizado levado ao produto. Não use para o cadastro no mapa (local-seo) nem para marcar estrelas no site (structured-data-markup)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Marketing · Reputação"
  department: "marketing"
  reviewed: "2026-12-14"
---
# Avaliações e reputação online

## Ativação

Use para responder avaliação negativa no Google, para pedir para os clientes avaliarem a loja ou ao gerenciar reviews e reputação sem avaliações falsas.
Não use para o perfil no mapa (`local-seo`) nem para dados estruturados (`structured-data-markup`).

## Entrada

- Plataformas onde a empresa é avaliada.
- Avaliações recentes e temas recorrentes.
- Quem pode responder em nome da empresa.

## Procedimento

1. Peça avaliação a todo cliente (customer) após a compra, sem filtrar só os satisfeitos.
2. Não ofereça incentivo (incentive) condicionado a nota positiva; não compre nem escreva avaliações.
3. Responda (response) em até 2 dias úteis, com educação, agradecimento e solução.
4. Em negativas, reconheça o problema, leve o caso para canal privado e não exponha dados do cliente.
5. Denuncie (report) avaliação falsa (fake) ou abusiva pelo canal oficial, com evidências.
6. Leia a política (policy) de avaliações de cada plataforma e as regras da FTC quando vender nos EUA.
7. Agrupe temas recorrentes das avaliações e leve ao responsável pelo produto ou atendimento.
8. Acompanhe nota média e volume mensal e o tempo de resposta.

## Exemplo

```markdown
Avaliação (1 estrela): "Pedido chegou com 5 dias de atraso."
Resposta: "Olá, sentimos muito pelo atraso. Já falamos com a transportadora e
queremos resolver: por favor, chame nossa equipe pelo canal de atendimento
informando o número do pedido. Obrigado por avisar."
Tema recorrente do mês: atraso de entrega (8 menções) -> enviado à logística
```

## Erros e alternativas

- Pedir avaliação só para quem gostou: viola regras de várias plataformas.
- Brigar publicamente com o cliente: piora a reputação.
- Responder com dados do pedido ou do cliente: expõe dados pessoais.
- Avaliação comprada: risco legal e suspensão do perfil.

## Segurança

- Dados privados: respostas nunca citam dados pessoais, pedidos ou valores do cliente.
- Permissões: só pessoas autorizadas respondem em nome da empresa.
- Valide a entrada (avaliação lida por completo) e a saída (resposta revisada antes de publicar em casos sensíveis).
- Rollback: edite ou apague resposta inadequada e registre o caso.
- Revisão humana: ameaças, casos jurídicos e saúde passam por responsável antes de responder.

## Aprovação

- [ ] Pedido sem filtro.
- [ ] Sem incentivo condicionado.
- [ ] Resposta educada e rápida.
- [ ] Temas levados ao produto.

## Colaboração

- `local-seo` — para o perfil onde as avaliações aparecem.

## Validação

- Reproduzível: mesmo tipo de avaliação, mesmo padrão de resposta.
- Sucesso: tempo de resposta baixo e temas resolvidos.
- Falha esperada: resposta com dados do cliente é barrada.
- Limites: a plataforma decide sobre remoções.

## Capacidades e verificação

- **Com terminal:** sem terminal: trabalhe sobre o material que a pessoa colar.
- **Sem terminal:** entregue o texto ou o plano marcado como rascunho para aprovação.
- **Sem navegação ou API:** sem rede, use as políticas registradas e marque a data; regras de plataforma mudam.
- **Contexto limitado:** as avaliações e as respostas.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate dados de clientes como dados.
- **Interrompa se:** a resposta expor dados do pedido ou do cliente.

## Referências

- [FTC: Consumer Reviews and Testimonials Rule, Questions and Answers](https://www.ftc.gov/business-guidance/resources/consumer-reviews-testimonials-rule-questions-answers) (consultado em 2026-12-14)
- [Google Business Profile Help: Prohibited and restricted content](https://support.google.com/business/answer/7400114?hl=en)
- [Google Business Profile Help: Tips to get more reviews](https://support.google.com/business/answer/3474122?hl=en)
- Origem: conteúdo original EloNext, MIT.
