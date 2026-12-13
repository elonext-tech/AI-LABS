---
name: api-engineering
description: "Use para definir, consumir ou evoluir contratos de API, paginação, formatos de erro, compatibilidade e limites de requisição."
---

# Contratos de API

## Quando usar

Use para definir, consumir ou evoluir contratos de API, paginação, formatos de erro, compatibilidade e limites de requisição.

## Ferramentas

Especificação do protocolo existente, validador de esquema, cliente de teste e ambiente local. Em HTTP, consulte OpenAPI e as normas relevantes.

## Procedimento

1. Inventarie consumidores e operações. Compare o contrato documentado à resposta observada no ambiente de teste. Registre tipos, campos ausentes ou nulos, formatos, limites e autenticação exigida.
2. Escreva exemplos válidos e inválidos e testes de contrato antes da mudança. Para listas, defina ordenação estável, limite máximo e comportamento da última página.
3. Implemente validação nas fronteiras, autorização por recurso no servidor e erros consistentes sem expor detalhes internos. Mantenha o padrão de versionamento existente.
4. Verifique repetição segura, limites, códigos de resposta e tempos de espera. Para HTTP, inclua o tipo de conteúdo na validação e trate respostas vazias quando o contrato permitir.
5. Compare a versão nova com um consumidor anterior e execute testes do cliente contra o serviço local. Documente o caminho de transição para mudanças incompatíveis.

## Exemplo

Para uma operação que exclui um item sintético e retorna HTTP 204, confirme que o cliente conclui sem tentar interpretar JSON. Em HTTP 403, preserve o código mesmo se a resposta não tiver corpo.

## Aprovação

Os contratos aceitos e recusados estão cobertos, os campos obrigatórios permanecem compatíveis e a paginação de uma coleção estática não pula nem duplica itens.

## Tratamento de erros

Quando o teste divergir, capture método, rota parametrizada, status e tipo de conteúdo sem tokens. Identifique se a quebra vem do contrato, da implementação ou da interpretação do cliente.

## Limitações

Não imponha semântica HTTP a eventos ou RPC. Um teste de contrato local não confirma o comportamento do provedor em produção.

## Referências oficiais

- [Especificação OpenAPI](https://spec.openapis.org/oas/latest.html)
- [RFC 9110, semântica HTTP](https://www.rfc-editor.org/rfc/rfc9110)
- [RFC 9457, detalhes de problemas](https://www.rfc-editor.org/rfc/rfc9457)
