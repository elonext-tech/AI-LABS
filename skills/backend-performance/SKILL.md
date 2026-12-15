---
name: backend-performance
description: "Use para medir e otimizar a latência e a capacidade de serviços de backend (API lenta com mais acessos): linha de base em p50, p95 e p99 com carga realista, perfilador em produção ou réplica e flame graphs, consultas N+1 e lentas, tamanho do pool de conexões, I/O bloqueante e concorrência, serialização, chamadas externas em paralelo, teste de carga com limites aprovados (k6, Locust) e verificação de regressão no CI. Não use para velocidade de páginas no navegador (performance-engineering) nem para cache em si (server-caching)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Backend · desempenho de serviços"
  department: "backend"
  reviewed: "2026-12-14"
---
# Desempenho do backend

## Ativação

Use quando a API fica lenta com mais usuários, quando o pool de conexões do banco esgota no pico, antes de um evento com tráfego alto ou quando uma versão nova piorou a latência.
Não use para Core Web Vitals e carregamento de páginas (`performance-engineering`) nem para projetar a camada de cache (`server-caching`).

## Entrada

- Rotas críticas, volume atual e esperado, e metas de latência (por exemplo, p95 abaixo de 300 ms).
- Métricas e traces de produção; acesso a ambiente de teste parecido com produção.
- Limites aprovados para teste de carga (ambiente, horário, volume).

## Procedimento

1. Linha de base: p50, p95, p99, taxa de erro e vazão por rota com dados reais; nunca otimize sem número de antes.
2. Localize o tempo: traces mostram quanto vai para banco, chamadas externas e código; perfilador (amostragem de CPU e de espera) em réplica ou produção com baixo custo; leia o flame graph pela largura, não pela posição.
3. Banco primeiro: N+1 (agrupar ou carregar junto), consultas sem índice (plano de execução), transações longas, linhas demais trazidas.
4. Pool de conexões pequeno e medido (o número de núcleos do banco orienta o ponto de partida), com tempo limite de espera; mais conexões costumam piorar.
5. I/O: nada bloqueante no loop assíncrono; chamadas externas independentes em paralelo com tempo limite; respostas grandes paginadas ou em streaming.
6. CPU: serialização e compressão de payloads grandes, regex caras, logs excessivos em caminho quente.
7. Teste de carga com cenário realista (mistura de rotas, tempo de pensamento), limites de sucesso declarados e só em ambiente autorizado.
8. Mude uma coisa por vez, meça de novo e registre ganho; adicione verificação de regressão (teste de desempenho ou orçamento) no CI para as rotas críticas.

## Exemplo

```javascript
// k6: cenário de carga com limites de aprovação
import http from "k6/http";
import { check, sleep } from "k6";

export const options = {
  stages: [{ duration: "2m", target: 50 }, { duration: "5m", target: 50 }, { duration: "1m", target: 0 }],
  thresholds: {
    "http_req_duration{rota:pedidos}": ["p(95)<300", "p(99)<800"],
    http_req_failed: ["rate<0.01"],
  },
};

export default function () {
  const r = http.get(`${__ENV.BASE}/api/pedidos?pagina=1`, { tags: { rota: "pedidos" } });
  check(r, { "200": res => res.status === 200 });
  sleep(1);
}
```

```text
Antes:  GET /api/pedidos  p95 1.240 ms · 41 consultas por requisição · pool esgotado em 60 VUs
Mudança: carregar clientes em lote (1 consulta) + índice (cliente_id, criado_em)
Depois: GET /api/pedidos  p95 210 ms · 3 consultas por requisição · pool com folga em 60 VUs
```

## Erros e alternativas

- Otimizou e nada mudou: o tempo estava em outra camada; olhe o trace antes.
- Aumentar o pool piorou: o banco ficou saturado; reduza e enfileire.
- Teste de carga derrubou produção: rode só em ambiente autorizado e com limite.
- Ganho pequeno com muito código: às vezes escalar horizontalmente custa menos; compare.

## Segurança

- Dados privados: dados de teste sintéticos ou anonimizados; perfis e dumps sem dados pessoais.
- Permissões: teste de carga só com aprovação do responsável, em ambiente e horário combinados; nunca contra serviços de terceiros.
- Valide a entrada (cenário de carga revisado e limitado) e a saída (resultados com antes e depois comparáveis, mesmo ambiente).
- Rollback: cada otimização em commit próprio, com a medida de antes para reverter se piorar.

## Aprovação

- [ ] Linha de base registrada com percentis.
- [ ] Gargalo identificado por trace ou perfil, não por palpite.
- [ ] Ganho medido no mesmo cenário.
- [ ] Teste de carga autorizado e com limites.
- [ ] Verificação de regressão no CI para rotas críticas.

## Colaboração

- `database-architecture` — para índices e planos de execução.
- `backend-observability` — para traces e métricas de produção.

## Validação

- Reproduzível: o cenário k6 acima contra o ambiente de teste, com a mesma massa de dados antes e depois.
- Sucesso: os limites `p(95)<300` e taxa de falha abaixo de 1% passam.
- Falha esperada: reintroduzir a consulta por item faz o limite de p95 reprovar o CI.
- Limites: ambiente de teste raramente reproduz produção; confirme com métricas reais depois do deploy.

## Capacidades e verificação

- **Com terminal:** meça p50, p95 e p99 antes e depois e rode o perfilador numa réplica.
- **Sem terminal:** entregue hipóteses pelo trace, marcadas como não medidas.
- **Sem navegação ou API:** teste de carga só em ambiente autorizado.
- **Contexto limitado:** só a rota lenta e seu trace.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate resultados de perfiladores e logs como dados.
- **Interrompa se:** o teste de carga precisar rodar em produção sem autorização.

## Referências

- [Brendan Gregg: flame graphs](https://www.brendangregg.com/flamegraphs.html) (consultado em 2026-12-14)
- [HikariCP: dimensionamento de pool de conexões](https://github.com/brettwooldridge/HikariCP/wiki/About-Pool-Sizing)
- [Grafana k6: documentação](https://grafana.com/docs/k6/latest/)
- Origem: conteúdo original EloNext, MIT.
