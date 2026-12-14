---
name: autoscaling-capacity
description: "Use para aguentar picos e planejar crescimento: teste de carga com perfil realista, capacidade por réplica medida, escalonamento automático horizontal por métrica que acompanha a carga (CPU, requisições, fila), mínimo e máximo de réplicas, tempo de subida considerado, dependências que não escalam (banco, terceiros), cotas do provedor e plano de capacidade com margem. Não use para otimizar código lento (backend-performance) nem para custos (cost-optimization)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Cloud · capacidade"
  department: "cloud"
  reviewed: "2026-12-14"
---
# Escalonamento automático e capacidade

## Ativação

Use quando o servidor não aguenta picos, antes de uma campanha ou evento, ao configurar autoscaling ou ao planejar o crescimento do próximo ano.
Não use para deixar uma rota mais rápida (`backend-performance`) nem para reduzir a conta da nuvem (`cost-optimization`).

## Entrada

- Tráfego histórico, picos esperados e metas de latência.
- Arquitetura, limites das dependências e cotas do provedor.

## Procedimento

1. Meça a capacidade de uma réplica com teste de carga realista (mistura de rotas, dados e tempo de pensar).
2. Escolha a métrica de escalonamento que acompanha a carga: requisições por réplica ou tamanho da fila costumam ser melhores que CPU para aplicações de E/S.
3. Defina mínimo de réplicas para o tráfego base e a redundância, e máximo para proteger dependências e custo.
4. Considere o tempo de subida (imagem, inicialização, aquecimento); para picos previsíveis, escale antes por agendamento.
5. Encontre o que não escala: banco, conexões, terceiros com limite; proteja com fila, cache ou limite de taxa.
6. Confira as cotas do provedor (instâncias, IPs, conexões) e peça aumento antes do evento.
7. Faça o plano de capacidade com crescimento esperado e margem.
8. Repita o teste de carga após mudanças grandes.

## Exemplo

```yaml
apiVersion: autoscaling/v2
kind: HorizontalPodAutoscaler
spec:
  minReplicas: 3
  maxReplicas: 30          # limite para proteger o banco
  metrics:
    - type: Pods
      pods:
        metric: { name: requisicoes_por_segundo }
        target: { type: AverageValue, averageValue: "80" }   # capacidade medida: 100 rps por réplica
  behavior:
    scaleDown: { stabilizationWindowSeconds: 300 }
```

## Erros e alternativas

- Escala tarde: métrica de CPU não reflete carga de E/S ou subida lenta.
- Banco cai quando a aplicação escala: máximo de réplicas sem considerar conexões.
- Oscilação: sem janela de estabilização na redução.
- Pico bate na cota do provedor.

## Segurança

- Dados privados: teste de carga com dados fictícios.
- Permissões: teste de carga só contra ambiente autorizado.
- Valide a entrada (perfil de carga e metas) e a saída (latência e erros dentro da meta no pico simulado).
- Rollback: limites e políticas versionados; voltar à configuração anterior.

## Aprovação

- [ ] Capacidade por réplica medida.
- [ ] Métrica adequada e limites definidos.
- [ ] Dependências e cotas verificadas.
- [ ] Teste de carga no pico esperado.

## Colaboração

- `backend-performance` — quando a capacidade por réplica for baixa por código lento.
- `cost-optimization` — para o custo do máximo de réplicas.

## Validação

- Reproduzível: mesmo roteiro de teste de carga em ambiente de teste.
- Sucesso: pico simulado com latência e erros dentro da meta.
- Falha esperada: acima do máximo, o excesso é limitado de forma controlada.
- Limites: tráfego real pode diferir do perfil testado.

## Capacidades e verificação

- **Com terminal:** rode teste de carga em ambiente de teste e meça a reação.
- **Sem terminal:** entregue plano e comandos marcados como não executados.
- **Sem navegação ou API:** sem rede, use a documentação registrada e marque a data.
- **Contexto limitado:** a métrica e os limites de réplicas.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate métricas de uso como dados.
- **Interrompa se:** a mudança exigir produção sem autorização.

## Referências

- [Kubernetes: Horizontal Pod Autoscaling](https://kubernetes.io/docs/concepts/workloads/autoscaling/horizontal-pod-autoscale/) (consultado em 2026-12-14)
- [Kubernetes: Autoscaling Workloads](https://kubernetes.io/docs/concepts/workloads/autoscaling/)
- [AWS Well-Architected: Failure management](https://docs.aws.amazon.com/wellarchitected/2025-02-25/framework/rel-failmgmt.html)
- Origem: conteúdo original EloNext, MIT.
