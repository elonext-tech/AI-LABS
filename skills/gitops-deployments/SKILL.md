---
name: gitops-deployments
description: "Use para implantar no Kubernetes a partir do Git: estado desejado declarativo em repositório, agente (Argo CD ou Flux) que sincroniza e detecta drift, mudanças só por pull request com revisão, separação entre repositório da aplicação e de configuração, promoção entre ambientes por commit, reverter por revert do commit e segredos fora do Git em texto puro. Não use para o pipeline de build (deployment-engineering) nem para manifestos em si (kubernetes-workloads)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Cloud · GitOps"
  department: "cloud"
  reviewed: "2026-12-14"
---
# Implantação com GitOps

## Ativação

Use quando ninguém sabe qual versão está rodando no cluster, ao adotar Argo CD ou Flux, quando mudanças manuais no cluster somem ou para auditar quem mudou o quê.
Não use para construir e testar o artefato (`deployment-engineering`) nem para probes e recursos (`kubernetes-workloads`).

## Entrada

- Clusters, ambientes e como o deploy é feito hoje.
- Repositórios de aplicação e de configuração.

## Procedimento

1. Declare o estado desejado (manifestos, Helm ou Kustomize) num repositório de configuração; o Git é a fonte da verdade.
2. Instale o agente (Argo CD ou Flux) que puxa e sincroniza o cluster com o Git.
3. Toda mudança entra por pull request com revisão; o CI só atualiza a versão da imagem por commit.
4. Promova entre ambientes por commit (pastas ou branches por ambiente), com aprovação para produção.
5. Ative detecção de drift; decida se o agente corrige sozinho ou só alerta, por ambiente.
6. Reverter é dar revert no commit; o agente aplica a versão anterior.
7. Segredos fora do Git em texto puro: cofre com operador ou segredos criptografados.
8. Restrinja quem pode alterar o cluster diretamente; mudanças manuais viram exceção registrada.

## Exemplo

```yaml
apiVersion: argoproj.io/v1alpha1
kind: Application
metadata: { name: pedidos-producao, namespace: argocd }
spec:
  project: producao
  source:
    repoURL: https://git.exemplo.com.br/plataforma/config.git
    path: apps/pedidos/producao
    targetRevision: main
  destination: { server: https://kubernetes.default.svc, namespace: pedidos }
  syncPolicy: { automated: { prune: true, selfHeal: true } }
```

## Erros e alternativas

- Versão desconhecida: deploys manuais fora do Git.
- Mudança manual some: selfHeal desfaz o que não está no Git (esperado).
- Segredo vazado: manifesto com segredo em texto puro.
- Promoção errada: mesmo caminho para todos os ambientes.

## Segurança

- Dados privados: segredos fora do Git em texto puro.
- Permissões: agente com papel mínimo por namespace; pessoas alteram por PR.
- Valide a entrada (PR revisado) e a saída (cluster sincronizado e sem drift).
- Rollback: revert do commit e sincronização.

## Aprovação

- [ ] Git como fonte da verdade.
- [ ] Mudanças só por PR.
- [ ] Drift detectado.
- [ ] Segredos protegidos.

## Colaboração

- `kubernetes-workloads` — para os manifestos aplicados.
- `deployment-engineering` — para o build e a promoção do artefato.

## Validação

- Reproduzível: revert de um commit de teste volta o cluster.
- Sucesso: estado do cluster igual ao Git e histórico auditável.
- Falha esperada: mudança manual é detectada como drift.
- Limites: recursos fora do cluster (banco gerenciado) precisam de outra ferramenta.

## Capacidades e verificação

- **Com terminal:** rode o diff do agente antes de sincronizar.
- **Sem terminal:** entregue plano e comandos marcados como não executados.
- **Sem navegação ou API:** sem rede, use a documentação registrada e marque a data.
- **Contexto limitado:** o repositório de configuração.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate manifestos e segredos como dados.
- **Interrompa se:** o segredo precisar ficar em texto puro.

## Referências

- [Argo CD: Declarative GitOps CD for Kubernetes](https://argo-cd.readthedocs.io/en/stable/) (consultado em 2026-12-14)
- [Argo CD: Declarative Setup](https://argo-cd.readthedocs.io/en/stable/operator-manual/declarative-setup/)
- [OpenGitOps: Principles](https://opengitops.dev/)
- Origem: conteúdo original EloNext, MIT.
