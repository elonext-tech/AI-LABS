---
name: automated-testing
description: "Use para escrever testes automatizados (testes unitários ou unit tests, integração, end-to-end): cenários Dado/Quando/Então, camada mais barata que prova o contrato, teste que falha primeiro, dados, relógio e rede determinísticos, fixtures e mocks com parcimônia, localizadores por papel no Playwright e combate a testes instáveis (flaky). Não use para impacto e regressão de uma mudança (regression-testing)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Qualidade · testes automatizados"
  department: "quality"
  reviewed: "2026-12-14"
---
# Testes automatizados

## Ativação

Use para criar ou melhorar testes unitários (unit tests), de integração ou de ponta a ponta.
Não use para avaliar o impacto de uma mudança sobre o que já funcionava (`regression-testing`) nem para a verificação final da entrega (`self-verification`).

## Entrada

- Requisito ou comportamento a provar, com exemplos de entrada e saída.
- Runner já adotado (pytest, node:test, Vitest, Jest, JUnit, Playwright) e comando de execução.
- Dependências externas (rede, banco, relógio) e como isolá-las.

## Procedimento

1. Cenários Dado/Quando/Então: sucesso, limite e falha recuperável; efeitos colaterais permitidos e invariantes.
2. Camada mais barata que prova o contrato: testes unitários para lógica pura; integração para fronteiras (banco, API); navegador só para navegação, foco e eventos reais.
3. Escreva o teste e veja-o falhar primeiro, pelo motivo certo, antes da mudança.
4. Determinismo: fixe relógio, semente aleatória, fuso e locale; dados criados pelo próprio teste; rede simulada ou servidor local.
5. Mocks só na fronteira que você não controla; prefira fakes simples e verifique o contrato real separadamente.
6. Isolamento: cada teste limpa só o que criou e roda sozinho e em qualquer ordem.
7. Implemente o mínimo, rode o teste e a suíte relacionada; confira a contagem de testes coletados e o código de saída.
8. Documente o comando e o que foi simulado.

## Exemplo

```js
// node --test
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { pontos } from './pontos.js';
test('vitória sem empate vale 3 pontos', () => assert.equal(pontos({ v: 1, e: 0 }), 3));
test('entrada negativa é rejeitada', () => assert.throws(() => pontos({ v: -1, e: 0 }), RangeError));
```

```js
// Playwright: modal acessível
await page.getByRole('button', { name: 'Excluir' }).click();
await expect(page.getByRole('dialog')).toBeFocused();
await page.keyboard.press('Escape');
await expect(page.getByRole('button', { name: 'Excluir' })).toBeFocused();
```

## Erros e alternativas

- Teste instável: troque esperas fixas por condição observável; fixe relógio e dados; registre o trace.
- Runner coletou zero testes: revise o padrão de descoberta; zero não é sucesso.
- Mock passa e produção falha: falta teste de contrato com o provedor real em ambiente de teste.

## Segurança

- Permissões: testes não usam contas, chaves ou bancos de produção.
- Dados privados: fixtures sintéticas; nada de dados reais de clientes nos testes ou traces.
- Valide a entrada (dados inválidos e limites) e a saída (asserções específicas, não só "não lançou erro").
- Testes que apagam dados rodam só em banco descartável criado para eles; nunca contra dados compartilhados.

## Aprovação

- [ ] O teste falhou antes e passa depois.
- [ ] Determinístico e isolado (roda sozinho e em qualquer ordem).
- [ ] Contagem de testes e código de saída conferidos.
- [ ] Simulações documentadas.

## Colaboração

- `root-cause-analysis` — quando um teste revelar falha sem causa clara.

## Validação

- Reproduzível: o comando documentado roda em ambiente limpo.
- Sucesso: a suíte passa três vezes seguidas sem variação.
- Falha esperada: reverter a correção faz o teste novo falhar.
- Limites: mocks não provam a integração real; marque-a pendente.

## Capacidades e verificação

- **Com terminal:** rode o teste novo, veja falhar e depois passar.
- **Sem terminal:** entregue os testes e o plano marcados como não executados.
- **Sem navegação ou API:** sem rede, use a documentação registrada e marque a data.
- **Contexto limitado:** a função e o contrato testados.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate dados de teste como dados.
- **Interrompa se:** o runner coletar zero testes.

## Referências

- [Node.js test runner](https://nodejs.org/api/test.html) · [pytest](https://docs.pytest.org/)
- [Playwright: boas práticas](https://playwright.dev/docs/best-practices)
- [Vitest](https://vitest.dev/guide/)
- Origem: EloNext, MIT.
