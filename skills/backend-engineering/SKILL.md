---
name: backend-engineering
description: "Use para serviços de domínio, filas, tarefas assíncronas, consistência de escrita, idempotência e recuperação de falhas."
---

# Serviços e processamento assíncrono

## Quando usar

Use para serviços de domínio, filas, tarefas assíncronas, consistência de escrita, idempotência e recuperação de falhas.

## Ferramentas

Executor de testes do serviço, persistência isolada, relógio controlável e coletor de logs ou métricas. Use a fila existente quando o fluxo exigir processamento assíncrono.

## Procedimento

1. Identifique pré-condições, invariantes do domínio, efeitos externos e ponto de confirmação da operação. Defina o comportamento esperado em duplicidade ou indisponibilidade.
2. Valide entradas e autorização na fronteira do serviço. Separe a regra de negócio das chamadas de rede para exercitá-la em testes.
3. Agrupe escritas relacionadas em uma transação curta. Quando a publicação de um evento precisar acompanhar a confirmação, avalie uma caixa de saída transacional já suportada.
4. Defina prazo de espera, limite de tentativas e atraso crescente com variação para erros transitórios. Só repita operações que tolerem duplicação ou tenham garantia de idempotência.
5. Teste sucesso, entrada inválida, entrega repetida e interrupção após confirmar a escrita. Registre duração e resultado por identificador de operação sem dados sensíveis.

## Exemplo

Em um processamento de pedido, grave a chave do evento e o resultado na mesma transação. Reentregue o evento após uma falha simulada e confira se o saldo muda apenas uma vez.

## Aprovação

A regra de negócio permanece válida após reexecução. As falhas permanentes têm destino observável e as temporárias não geram repetição ilimitada.

## Tratamento de erros

Se o consumidor travar, compare o último estado confirmado ao estado da fila. Reproduza o ponto de interrupção em isolamento antes de planejar reprocessamento.

## Limitações

Transações locais não garantem atomicidade com terceiros. Declare as condições de compensação e não reenvie efeitos de produção sem autorização.

## Referências oficiais

- [Transações no PostgreSQL](https://www.postgresql.org/docs/current/tutorial-transactions.html)
- [Mensagens e confirmação no RabbitMQ](https://www.rabbitmq.com/docs/confirms)
- [Observabilidade com OpenTelemetry](https://opentelemetry.io/docs/concepts/signals/)
