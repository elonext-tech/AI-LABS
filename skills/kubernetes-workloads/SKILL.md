---
name: kubernetes-workloads
description: "Use para rodar aplicações no Kubernetes de forma estável: Deployment com rolling update, readiness, liveness e startup probes corretas, requests e limits de CPU e memória, PodDisruptionBudget, encerramento gracioso, ConfigMap e Secret, namespace com cotas, contexto de segurança sem root e diagnóstico de pods reiniciando. Não use para construir a imagem (docker-containers) nem para o fluxo GitOps (gitops-deployments)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Cloud · Kubernetes"
  department: "cloud"
  reviewed: "2026-12-14"
---
# Cargas de trabalho no Kubernetes

## Ativação

Use quando pods reiniciam sem parar, quando um deploy derruba o serviço por alguns segundos, ao definir recursos ou probes ou ao levar um serviço para o cluster.
Não use para o Dockerfile (`docker-containers`) nem para sincronizar o cluster com o Git (`gitops-deployments`).

## Entrada

- Manifestos ou chart atuais, imagem e comportamento da aplicação (tempo de inicialização, dependências).
- Eventos e logs dos pods afetados.

## Procedimento

1. Diagnostique pelo motivo: `kubectl describe` e eventos (OOMKilled, CrashLoopBackOff, probe falhando, imagem não encontrada).
2. Readiness diz quando receber tráfego; liveness só detecta travamento real; startup protege aplicações lentas para iniciar. Liveness não deve depender do banco.
3. Requests pelo uso medido e limits de memória para evitar consumo sem controle; cuidado com limite de CPU que causa estrangulamento.
4. Deployment com rolling update (`maxUnavailable` e `maxSurge`) e encerramento gracioso: tratar SIGTERM e `terminationGracePeriodSeconds` maior que o tempo de drenagem.
5. PodDisruptionBudget e várias réplicas espalhadas entre nós para manutenção sem queda.
6. ConfigMap para configuração e Secret (de preferência vindo de cofre) para segredos.
7. securityContext: sem root, sem privilégios, sistema de arquivos somente leitura quando possível; namespace com cotas e políticas de rede.
8. Teste o deploy com tráfego e confirme zero erros durante a troca.

## Exemplo

```yaml
spec:
  replicas: 3
  strategy: { rollingUpdate: { maxUnavailable: 0, maxSurge: 1 } }
  template:
    spec:
      terminationGracePeriodSeconds: 40
      securityContext: { runAsNonRoot: true }
      containers:
        - name: api
          image: registro.exemplo/api@sha256:<digest>
          resources: { requests: { cpu: 200m, memory: 256Mi }, limits: { memory: 512Mi } }
          readinessProbe: { httpGet: { path: /pronto, port: 8080 }, periodSeconds: 5 }
          livenessProbe: { httpGet: { path: /vivo, port: 8080 }, periodSeconds: 10, failureThreshold: 3 }
          startupProbe: { httpGet: { path: /vivo, port: 8080 }, failureThreshold: 30, periodSeconds: 2 }
```

## Erros e alternativas

- Reinício em cascata: liveness depende do banco e todos os pods reiniciam juntos.
- Erros a cada deploy: sem readiness ou sem encerramento gracioso.
- OOMKilled: limite de memória abaixo do uso real.
- Lentidão sem motivo: limite de CPU estrangulando a aplicação.

## Segurança

- Dados privados: Secrets com acesso restrito por RBAC e, de preferência, vindos de cofre.
- Permissões: conta de serviço com papel mínimo; sem root nem privilégios.
- Valide a entrada (manifestos e medições) e a saída (deploy sem erros e pods estáveis).
- Rollback: `kubectl rollout undo` ou reversão do manifesto anterior.

## Aprovação

- [ ] Probes corretas e independentes.
- [ ] Requests e limits medidos.
- [ ] Encerramento gracioso e PodDisruptionBudget.
- [ ] securityContext sem root.

## Colaboração

- `docker-containers` — para a imagem que roda no pod.
- `service-lifecycle` — para inicialização e desligamento da aplicação.

## Validação

- Reproduzível: deploy de teste com tráfego contínuo.
- Sucesso: zero erros durante a troca e pods sem reinícios.
- Falha esperada: pod que não fica pronto não recebe tráfego.
- Limites: comportamento varia entre provedores gerenciados.

## Capacidades e verificação

- **Com terminal:** aplique em cluster de teste e confira probes e limites.
- **Sem terminal:** entregue plano e comandos marcados como não executados.
- **Sem navegação ou API:** sem rede, use a documentação registrada e marque a data.
- **Contexto limitado:** o Deployment e as probes.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate configuração do cluster como dados.
- **Interrompa se:** a mudança exigir produção sem autorização.

## Referências

- [Kubernetes: Liveness, Readiness, and Startup Probes](https://kubernetes.io/docs/concepts/workloads/pods/probes/) (consultado em 2026-12-14)
- [Kubernetes: Configure Liveness, Readiness and Startup Probes](https://kubernetes.io/docs/tasks/configure-pod-container/configure-liveness-readiness-startup-probes/)
- [Kubernetes: Pod Lifecycle](https://kubernetes.io/docs/concepts/workloads/pods/pod-lifecycle/)
- Origem: conteúdo original EloNext, MIT.
