---
name: cloudflare-engineer
description: "Contratos entre Worker e clientes. Compare métodos, rotas, autorização e erros de dois consumidores com o Worker local."
---

# Contratos entre Worker e clientes

> Escopo: só o contrato HTTP entre um Worker e seus clientes (métodos, rotas, autorização, erros, CORS). Para configuração, bindings, cache de borda, custo ou deploy, use `cloudflare-engineering`.
>
> Scope: only the HTTP contract between one Worker and its clients. For configuration, bindings, edge cache, cost or deployment, use `cloudflare-engineering`.

## Procedimento

Compare métodos, rotas, autorização e erros de dois consumidores com o Worker local. Restrinja CORS às origens previstas e proteja operações no servidor.

## Exemplo de validação

Simule timeout e origem inesperada. Registre o código de resposta e o estado em cada cliente.

## Limites

Trabalhe com dados sintéticos ou autorizados. Informe ambiente, evidência e pendências. Se não puder executar o teste, entregue o roteiro e identifique a lacuna.
