---
name: load-testing
description: "Use para saber quantos usuários simultâneos o sistema aguenta antes de cair com muita gente acessando ao mesmo tempo: cenário de carga realista a partir do tráfego real, usuários virtuais com rampa (ramp) de subida, limiares (thresholds) de p95 e taxa de erro que reprovam o teste, testes de carga, estresse, pico e resistência, ambiente parecido com produção, gargalo localizado com métricas do servidor e comparação com a linha de base. Não use para Core Web Vitals no navegador (performance-engineering) nem para injetar falhas (chaos-engineering)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Qualidade · testes de carga"
  department: "quality"
  reviewed: "2026-12-14"
---
# Testes de carga e estresse

## Ativação

Use quando o site cai com muita gente ao mesmo tempo, antes de campanhas e lançamentos, para descobrir quantos usuários simultâneos o sistema aguenta ou ao comparar versões.
Não use para velocidade de páginas (`performance-engineering`) nem para queda de dependências (`chaos-engineering`).

## Entrada

- Jornadas críticas, tráfego atual e esperado.
- Ambiente de teste, metas de latência e erro.

## Procedimento

1. Escolha 2 ou 3 jornadas críticas a partir dos dados reais de tráfego (login, busca, compra).
2. Defina metas como limiares (thresholds): p95 de latência e taxa de erro que fazem o teste falhar.
3. Rode primeiro um teste de fumaça com poucos usuários virtuais para validar o script.
4. Suba a carga em rampa (ramp) até o esperado e mantenha; depois faça estresse acima do esperado até achar o limite.
5. Inclua pico súbito e resistência (horas) quando o risco existir.
6. Use ambiente parecido com produção e dados de teste; nunca rode carga contra produção sem autorização.
7. Correlacione com métricas do servidor (CPU, banco, filas) para localizar o gargalo.
8. Guarde o resultado como linha de base e compare a cada versão.

## Exemplo

```javascript
import http from 'k6/http';
import { check, sleep } from 'k6';

export const options = {
  stages: [
    { duration: '2m', target: 200 },   // rampa
    { duration: '10m', target: 200 },  // carga esperada
    { duration: '2m', target: 0 },
  ],
  thresholds: {
    http_req_duration: ['p(95)<500'],
    http_req_failed: ['rate<0.01'],
  },
};

export default function () {
  const r = http.get('https://teste.exemplo/api/produtos?busca=tenis');
  check(r, { 'status 200': (res) => res.status === 200 });
  sleep(1);
}
```

## Erros e alternativas

- Resultado otimista: cenário sem pausas ou com cache sempre quente.
- Gerador de carga virou o gargalo: CPU do gerador no limite.
- Teste passa e produção cai: ambiente muito menor ou dados irreais.
- Ninguém sabe se melhorou: sem linha de base.

## Segurança

- Permissões: só em ambientes autorizados; carga em produção exige aprovação e janela.
- Dados privados: usuários e dados de teste, nunca contas reais.
- Valide a entrada (script com teste de fumaça) e a saída (limiares e métricas do servidor).
- Rollback: botão de parada e limite de duração no teste.

## Aprovação

- [ ] Jornadas e metas definidas.
- [ ] Limiares que reprovam.
- [ ] Gargalo identificado.
- [ ] Linha de base guardada.

## Colaboração

- `backend-performance` — para corrigir o gargalo encontrado.
- `autoscaling-capacity` — para ajustar capacidade.

## Validação

- Reproduzível: mesmo script e ambiente dão resultados próximos.
- Sucesso: limiares atendidos na carga esperada.
- Falha esperada: estresse mostra o ponto de quebra e o gargalo.
- Limites: ambiente de teste nunca é idêntico à produção.

## Capacidades e verificação

- **Com terminal:** rode o teste de carga em ambiente parecido com produção.
- **Sem terminal:** entregue os testes e o plano marcados como não executados.
- **Sem navegação ou API:** sem rede, use a documentação registrada e marque a data.
- **Contexto limitado:** o cenário e os limiares.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate dados de carga sintéticos como dados.
- **Interrompa se:** o teste precisar rodar contra produção sem autorização.

## Referências

- [Grafana k6: Scenarios](https://grafana.com/docs/k6/latest/using-k6/scenarios/) (consultado em 2026-12-14)
- [Grafana k6: Options reference](https://grafana.com/docs/k6/latest/using-k6/k6-options/reference/)
- [Grafana k6: Test for performance](https://grafana.com/docs/k6/latest/examples/get-started-with-k6/test-for-performance/)
- Origem: conteúdo original EloNext, MIT.
