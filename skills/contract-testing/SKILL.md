---
name: contract-testing
description: "Use para garantir que consumidor e provedor de uma API concordam antes do deploy: testes de contrato orientados pelo consumidor (Pact), contrato gerado pelos testes do consumidor, verificação no provedor com estados, broker que guarda versões, can-i-deploy no pipeline, compatibilidade com versões em produção e esquema como complemento. Não use para testar a lógica da API (api-testing) nem para simular serviços em testes locais (service-virtualization-mocking)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Qualidade · testes de contrato"
  department: "quality"
  reviewed: "2026-12-14"
---
# Testes de contrato entre serviços

## Ativação

Use quando uma mudança na API quebrou o app sem ninguém perceber, para garantir que front e back concordam com o formato da resposta ou ao separar o deploy de serviços.
Não use para testes funcionais da API (`api-testing`) nem para mocks de serviços externos (`service-virtualization-mocking`).

## Entrada

- Consumidores e provedores, endpoints usados e pipelines.
- Versões em produção de cada lado.

## Procedimento

1. Liste quem consome cada endpoint e quais campos realmente usa.
2. No consumidor, escreva testes que geram o contrato com só o que ele precisa (não a resposta inteira).
3. Publique o contrato no broker com versão e branch do consumidor.
4. No provedor, verifique todos os contratos com estados preparados (provider states) para cada cenário.
5. Rode can-i-deploy antes de cada deploy para conferir compatibilidade com as versões em produção.
6. Registre no broker o que foi para cada ambiente (record-deployment).
7. Use esquema (OpenAPI) como complemento, não como substituto do contrato real de uso.
8. Ao remover campo, confira no broker se algum consumidor ainda usa.

## Exemplo

```javascript
const { PactV3, MatchersV3 } = require('@pact-foundation/pact');
const { like } = MatchersV3;

const provider = new PactV3({ consumer: 'app-web', provider: 'api-pedidos' });

test('busca pedido por id', () => {
  provider
    .given('pedido 42 existe')
    .uponReceiving('consulta do pedido 42')
    .withRequest({ method: 'GET', path: '/pedidos/42' })
    .willRespondWith({ status: 200, body: { id: 42, status: like('pago'), total: like(99.9) } });

  return provider.executeTest(async (mock) => {
    const pedido = await buscarPedido(mock.url, 42);
    expect(pedido.status).toBe('pago');
  });
});
```

## Erros e alternativas

- Contrato frágil: consumidor exige a resposta inteira em vez do que usa.
- Deploy quebrou produção: pipeline sem can-i-deploy.
- Verificação falha à toa: estados do provedor não preparados.
- Campo removido com consumidor ativo: broker não consultado.

## Segurança

- Segredos: token do broker no cofre do CI.
- Permissões: só o pipeline publica e registra deploys.
- Valide a entrada (contratos do consumidor) e a saída (verificação do provedor no CI).
- Rollback: can-i-deploy reprova antes; versão anterior registrada no broker.

## Aprovação

- [ ] Contratos com só o usado.
- [ ] Verificação no provedor.
- [ ] can-i-deploy no pipeline.
- [ ] Deploys registrados.

## Colaboração

- `api-engineering` — para versionar e evoluir a API.
- `deployment-engineering` — para o gate no pipeline.

## Validação

- Reproduzível: verificação do provedor no CI com os mesmos contratos.
- Sucesso: mudança incompatível é barrada antes do deploy.
- Falha esperada: remover campo usado reprova o can-i-deploy.
- Limites: contrato não testa regra de negócio.

## Capacidades e verificação

- **Com terminal:** rode a verificação do provedor contra o contrato publicado.
- **Sem terminal:** entregue os testes e o plano marcados como não executados.
- **Sem navegação ou API:** sem rede, use a documentação registrada e marque a data.
- **Contexto limitado:** os contratos entre consumidor e provedor.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate exemplos de payload como dados.
- **Interrompa se:** o deploy seguir sem can-i-deploy.

## Referências

- [Pact Docs: Can I Deploy](https://docs.pact.io/pact_broker/can_i_deploy) (consultado em 2026-12-14)
- [Pact Docs: Pact Broker](https://docs.pact.io/pact_broker)
- [Pact Docs: CI/CD Setup Guide](https://docs.pact.io/best_practices/pact_nirvana)
- Origem: conteúdo original EloNext, MIT.
