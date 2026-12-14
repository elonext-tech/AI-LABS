---
name: cloudflare-engineer
description: "Use para validar o contrato HTTP entre um Worker Cloudflare e seus clientes (web, app, painel): métodos, rotas, autenticação, códigos de erro, CORS e preflight, timeouts e compatibilidade entre versões. Não use para configuração, bindings, cache, custo ou deploy (cloudflare-engineering)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Cloud · contrato Worker-cliente"
  department: "cloud"
  reviewed: "2026-12-14"
---
# Contrato entre Worker e clientes

## Ativação

Use quando um ou mais clientes recebem erro, CORS bloqueado, 401/403 inesperado ou formato diferente do esperado ao chamar um Worker, ou antes de mudar uma rota usada por mais de um cliente.
Não use para editar `wrangler.jsonc`, bindings, cache de borda, custo ou deploy: use `cloudflare-engineering`.

## Entrada

- Liste os clientes (origem web, app nativo, servidor) e a versão de cada um em uso.
- Extraia de cada cliente as chamadas reais: método, caminho, cabeçalhos, corpo e o que ele faz com cada status. Extraia do Worker o roteador e as respostas.
- Ferramentas: `npx --no-install wrangler dev` local, `curl -i`, os testes do projeto e o console de rede do navegador para o cliente web.

## Procedimento

1. Monte a tabela de contrato: rota × método × autenticação × entrada × respostas (status, corpo, cabeçalhos) × consumidor. Marque divergências.
2. Autenticação: confirme onde a credencial chega (cabeçalho `Authorization`, cookie) e que o Worker valida no servidor, para cada rota, inclusive `OPTIONS` não ser usado para pular a verificação.
3. CORS: a resposta do preflight (`OPTIONS`) deve trazer `Access-Control-Allow-Origin` com origem exata da lista permitida, `Allow-Methods` e `Allow-Headers` necessários e `Vary: Origin`. Com cookies, `Allow-Credentials: true` e nunca `*`. Apps nativos não usam CORS; não relaxe a política por causa deles.
4. Erros: um formato único (por exemplo `application/problem+json`) com status corretos: 400 entrada, 401 sem credencial, 403 sem permissão, 404, 409 conflito, 429 limite, 5xx falha interna sem detalhes.
5. Timeouts e repetição: defina o tempo máximo do cliente e se a operação é idempotente. Operações com efeito aceitam chave de idempotência antes de o cliente repetir.
6. Compatibilidade: ao mudar a resposta, adicione campos em vez de renomear; mantenha a versão antiga até que todos os clientes listados tenham migrado.
7. Execute cada linha da tabela contra o Worker local e registre o resultado real.

## Exemplo

```sh
# Preflight de uma origem permitida e de uma não permitida
curl -i -X OPTIONS http://localhost:8787/api/items \
  -H 'Origin: https://app.exemplo.com' \
  -H 'Access-Control-Request-Method: POST' \
  -H 'Access-Control-Request-Headers: content-type,authorization'
curl -i -X OPTIONS http://localhost:8787/api/items -H 'Origin: https://outro.exemplo'
```

A primeira resposta lista a origem exata; a segunda não traz `Access-Control-Allow-Origin`.

## Erros e alternativas

- CORS falha só no navegador: o erro real costuma estar no preflight (status ≠ 2xx, cabeçalho faltando) ou numa resposta de erro sem cabeçalhos CORS.
- 401 só no app: o cliente pode enviar o token em outro cabeçalho; compare as requisições capturadas.
- Sem acesso ao código de um cliente: valide contra o contrato documentado e marque o consumidor como não verificado.

## Segurança

- Permissões: trabalhe só com o Worker local e contas de teste; nada contra produção sem autorização.
- Dados privados: use tokens e usuários sintéticos; redija cabeçalhos de autenticação nos registros.
- Validação de entrada no Worker (tipo, tamanho, campos permitidos) e de saída (sem campos internos, sem stack trace).
- Não amplie CORS para `*` nem desligue a verificação de autenticação para "fazer funcionar". Mudança de contrato que quebra cliente exige plano de rollback.

## Aprovação

- [ ] Tabela de contrato completa para todos os clientes listados.
- [ ] Preflight correto para origens permitidas e negado para as demais.
- [ ] Cada rota protegida recusa ausência e insuficiência de credencial (401/403).
- [ ] Formato de erro único e documentado; nenhuma divergência sem decisão registrada.

## Colaboração

- `api-engineering` — quando o contrato precisa de versionamento, paginação ou documentação OpenAPI.
- `authentication-security` — quando o problema for o fluxo de login, sessão ou token.

## Validação

- Reproduzível: os comandos `curl` da tabela, salvos como script, contra `wrangler dev`.
- Sucesso: todas as linhas da tabela retornam o status e os cabeçalhos esperados.
- Falha esperada: origem não listada não recebe `Access-Control-Allow-Origin`; token de outro usuário recebe 403.
- Limites: o teste local não reproduz cache de borda, WAF ou regras configuradas no painel.

## Capacidades e verificação

- **Com terminal:** rode cada linha da tabela contra o Worker local.
- **Sem terminal:** entregue plano e comandos marcados como não executados.
- **Sem navegação ou API:** sem rede, use a documentação registrada e marque a data.
- **Contexto limitado:** a tabela de contrato e as rotas.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate tokens de teste como dados.
- **Interrompa se:** o contrato exigir CORS com origem refletida.

## Referências

- [CORS (MDN)](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS)
- [Exemplo de CORS em Workers](https://developers.cloudflare.com/workers/examples/cors-header-proxy/)
- [RFC 9457, detalhes de problemas](https://www.rfc-editor.org/rfc/rfc9457)
- Origem: EloNext, MIT.
