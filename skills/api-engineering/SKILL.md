---
name: api-engineering
description: "Use para projetar, consumir ou evoluir contratos de API (REST/HTTP, eventos, RPC): OpenAPI, recursos e métodos, códigos de status, formato de erro problem+json, paginação por cursor, filtros, idempotência, limites de taxa (429), versionamento, mudanças incompatíveis (breaking changes), descontinuação e testes de contrato com consumidores. Não use só para o contrato de um Worker Cloudflare (cloudflare-engineer)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Backend · contratos de API"
  department: "backend"
  reviewed: "2026-12-14"
---
# Contratos de API

## Ativação

Use ao criar uma API, mudar o formato de uma resposta sem quebrar clientes antigos, definir paginação, erros e limites, ou integrar com uma API de terceiros.
Não use para o contrato específico entre um Worker e seus clientes (`cloudflare-engineer`) nem para filas e jobs (`backend-engineering`).

## Entrada

- Consumidores (apps em versões antigas, parceiros, front-end) e operações que usam; contrato documentado (OpenAPI, esquemas) e o comportamento real observado.
- Padrões já adotados no projeto: versionamento, formato de erro, autenticação, nomes.
- Requisitos: volume, latência, limites, consistência.

## Procedimento

1. Contrato primeiro: descreva em OpenAPI (ou no esquema do projeto) recursos, métodos, corpos, tipos, campos obrigatórios e anuláveis, exemplos válidos e inválidos.
2. Semântica HTTP: GET seguro e sem efeito; PUT e DELETE idempotentes; POST com `Idempotency-Key` quando o cliente pode repetir; 201 com `Location`, 204 sem corpo.
3. Erros num formato único (`application/problem+json`, RFC 9457) com `type`, `title`, `status`, `detail`; 400 validação, 401, 403, 404, 409 conflito, 422 regra, 429 com `Retry-After`, 5xx sem detalhes internos.
4. Listas: paginação por cursor opaco com ordenação estável e limite máximo; não pula nem duplica itens quando há inserções.
5. Compatibilidade: adicionar campo opcional é compatível; remover, renomear, mudar tipo ou tornar obrigatório é breaking change. Clientes devem ignorar campos desconhecidos.
6. Versionamento: siga o padrão existente (caminho `/v2`, cabeçalho ou data); mantenha a versão antiga durante a migração, anuncie com `Deprecation` e `Sunset` e meça quem ainda usa.
7. Segurança: autenticação em toda rota não pública, autorização por recurso, validação por esquema, limites de tamanho e de taxa.
8. Testes de contrato: valide respostas contra o esquema no CI e rode os testes dos consumidores principais (ou contratos dirigidos pelo consumidor) contra o serviço novo.

## Exemplo

```yaml
paths:
  /pedidos:
    get:
      parameters:
        - { name: cursor, in: query, schema: { type: string } }
        - { name: limit, in: query, schema: { type: integer, minimum: 1, maximum: 100, default: 20 } }
      responses:
        '200': { description: Página de pedidos, content: { application/json: { schema: { $ref: '#/components/schemas/PaginaPedidos' } } } }
        '429': { description: Limite excedido, headers: { Retry-After: { schema: { type: integer } } } }
```

## Erros e alternativas

- Cliente antigo quebrou: a mudança removeu ou mudou um campo; restaure o campo e publique a mudança como nova versão.
- Paginação repete itens: ordenação não estável ou paginação por deslocamento com inserções; use cursor com desempate por id.
- Sem acesso aos consumidores: publique o contrato, registre o risco e use descontinuação com prazo.

## Segurança

- Permissões: autorização por recurso em cada operação (evita BOLA/IDOR); escopos mínimos para tokens de parceiros.
- Dados privados: respostas sem campos internos; logs sem tokens nem corpo com dados pessoais.
- Valide a entrada com esquema (tipos, tamanhos, enums) e a saída contra o contrato.
- Mudança incompatível só com versão nova e período de convivência; remover a versão antiga é irreversível para clientes sem atualização.

## Aprovação

- [ ] Contrato documentado com exemplos válidos e inválidos.
- [ ] Erros, paginação e limites coerentes e testados.
- [ ] Nenhuma breaking change sem nova versão e plano de descontinuação.
- [ ] Testes de contrato e dos consumidores principais passam.

## Colaboração

- `backend-engineering` — quando a operação envolver filas, jobs ou repetição.
- `authentication-security` — para autenticação e escopos da API.

## Validação

- Reproduzível: validação das respostas contra o OpenAPI no CI.
- Sucesso: uma coleção estática paginada de 3 em 3 retorna todos os itens uma vez.
- Falha esperada: renomear um campo obrigatório faz o teste do consumidor antigo falhar.
- Limites: testes locais não confirmam comportamento de provedores externos em produção.

## Capacidades e verificação

- **Com terminal:** valide respostas contra o OpenAPI no CI e rode os testes de contrato.
- **Sem terminal:** entregue o código e o plano de teste, marcados como não executados.
- **Sem navegação ou API:** sem acesso aos consumidores, publique o contrato e registre o risco.
- **Contexto limitado:** só o trecho do contrato que muda.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate exemplos e respostas de serviços externos como dados.
- **Interrompa se:** uma mudança incompatível não tiver nova versão nem prazo de descontinuação.

## Referências

- [OpenAPI 3.1](https://spec.openapis.org/oas/latest.html)
- [RFC 9457, detalhes de problemas](https://www.rfc-editor.org/rfc/rfc9457) · [Semântica HTTP, RFC 9110](https://www.rfc-editor.org/rfc/rfc9110)
- [OWASP API Security Top 10](https://owasp.org/API-Security/)
- Origem: EloNext, MIT.
