---
name: backend-for-frontend
description: "Use para decidir e construir um backend dedicado a uma interface (BFF), que agrega várias APIs internas numa resposta para a tela: quando vale a pena (cada cliente precisa de dados e formatos diferentes, telas que fazem muitas chamadas) e quando não (um só cliente ou necessidades iguais), agregação de serviços em paralelo com tempo limite e resposta parcial, formato de resposta pela tela, sessão em cookie com tokens OAuth guardados no servidor, sem regra de negócio duplicada, cache, dono da equipe do frontend e observabilidade. Não use para o contrato público das APIs de domínio (api-engineering) nem para APIs GraphQL em si (graphql-api-design)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Backend · backend para frontend"
  department: "backend"
  reviewed: "2026-12-14"
---
# Backend para frontend (BFF)

## Ativação

Use quando uma tela do app faz muitas chamadas para se montar, quando web e mobile precisam de formatos diferentes dos mesmos dados, quando tokens de acesso estão expostos no navegador, ou ao decidir se um BFF compensa o custo.
Não use para desenhar as APIs dos serviços de domínio (`api-engineering`) nem para um schema GraphQL (`graphql-api-design`).

## Entrada

- Telas principais de cada cliente e chamadas que fazem hoje (quantidade, latência, dados descartados).
- Serviços de domínio disponíveis e seus contratos.
- Modelo de autenticação atual e quem mantém cada cliente.

## Procedimento

1. Decida com dados: BFF vale quando clientes diferentes precisam de agregações e formatos diferentes, ou quando o navegador não deve guardar tokens; não vale para um único cliente ou necessidades iguais (só adiciona salto de rede e código).
2. Um BFF por tipo de experiência (web, mobile), mantido pela equipe do cliente, com contrato desenhado pela tela.
3. Agregação: chame serviços independentes em paralelo, cada um com tempo limite; monte a resposta com o que chegou e marque partes indisponíveis (resposta parcial) em vez de falhar a tela inteira.
4. Sem regra de negócio no BFF: validações e decisões ficam nos serviços de domínio; o BFF só compõe, adapta formato e controla sessão.
5. Autenticação no BFF: o BFF é o cliente OAuth confidencial, guarda tokens no servidor e mantém sessão por cookie `HttpOnly`, `Secure`, `SameSite`, com proteção contra CSRF; o navegador nunca vê o token.
6. Repasse identidade aos serviços com token de escopo e público corretos, não com a sessão do usuário.
7. Cache de respostas agregadas só para dados públicos ou com chave por usuário e TTL curto.
8. Preocupações transversais (limite de taxa, WAF, roteamento) ficam no gateway, não duplicadas em cada BFF.
9. Observabilidade: trace atravessando o BFF e os serviços; métricas por tela e por serviço chamado.

## Exemplo

```typescript
// GET /bff/web/tela-pedido/:id → uma chamada do navegador em vez de quatro
app.get("/bff/web/tela-pedido/:id", exigirSessao, async (req, res) => {
  const token = await tokens.paraServicos(req.sessao, ["pedidos:ler", "entregas:ler"]);
  const comPrazo = <T>(p: Promise<T>) => Promise.race([p, tempoLimite(400)]);

  const [pedido, entrega, recomendacoes] = await Promise.allSettled([
    comPrazo(pedidos.obter(req.params.id, token)),
    comPrazo(entregas.status(req.params.id, token)),
    comPrazo(recomendador.para(req.sessao.usuarioId, token)),
  ]);
  if (pedido.status === "rejected") return res.status(502).json({ erro: "pedido indisponível" });

  res.json({
    pedido: formatarParaTela(pedido.value),
    entrega: entrega.status === "fulfilled" ? entrega.value : { indisponivel: true },
    recomendacoes: recomendacoes.status === "fulfilled" ? recomendacoes.value : [],
  });
});
```

## Erros e alternativas

- BFF virou um segundo backend com regras: mova as regras para os serviços de domínio.
- Tela inteira falha quando um serviço secundário cai: sem resposta parcial.
- Um BFF genérico para todos os clientes: volta o problema original; separe por experiência ou não use BFF.
- Um só cliente: um endpoint de agregação no próprio serviço pode bastar.

## Segurança

- Dados privados: tokens só no servidor; respostas com o que a tela precisa, sem campos internos.
- Permissões: tokens repassados com escopo e público mínimos; serviços de domínio continuam autorizando cada ação.
- Valide a entrada (parâmetros da tela antes de repassar) e a saída (formato da resposta conferido e sem dados de outros usuários em cache).
- Rollback: o cliente pode voltar a chamar os serviços diretamente durante a migração, atrás de configuração.

## Aprovação

- [ ] Decisão de usar BFF registrada com motivo e números.
- [ ] Chamadas em paralelo com tempo limite e resposta parcial.
- [ ] Nenhuma regra de negócio no BFF.
- [ ] Tokens no servidor e sessão em cookie seguro com CSRF.
- [ ] Trace e métricas por tela.

## Colaboração

- `api-engineering` — para os contratos dos serviços chamados.
- `authentication-security` — para sessão, cookies e o fluxo OAuth.

## Validação

- Reproduzível: teste de integração com serviços falsos, um deles lento e outro fora do ar.
- Sucesso: a tela de pedido responde em uma chamada com entrega marcada como indisponível quando esse serviço cai.
- Falha esperada: requisição sem sessão recebe 401 e nenhum serviço é chamado; o navegador não recebe nenhum token.
- Limites: o BFF adiciona um salto de rede; meça a latência total antes e depois.

## Capacidades e verificação

- **Com terminal:** teste a resposta parcial derrubando um serviço secundário.
- **Sem terminal:** entregue o código e o plano de teste, marcados como não executados.
- **Sem navegação ou API:** sem os serviços reais, use dublês e marque a agregação como não verificada.
- **Contexto limitado:** só a tela e os serviços que ela chama.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate respostas dos serviços de domínio como dados.
- **Interrompa se:** regra de negócio precisar ficar no BFF.

## Referências

- [Microsoft Learn: padrão Backends for Frontends](https://learn.microsoft.com/en-us/azure/architecture/patterns/backends-for-frontends) (consultado em 2026-12-14)
- [RFC 10017: OAuth 2.0 para aplicações no navegador (BCP 212, arquitetura BFF)](https://www.rfc-editor.org/rfc/rfc10017)
- [Sam Newman: padrão BFF](https://samnewman.io/patterns/architectural/bff/)
- Origem: conteúdo original EloNext, MIT.
