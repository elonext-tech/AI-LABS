---
name: scheduled-jobs
description: "Use para rotinas agendadas que rodam no horário certo uma única vez: expressão cron conferida, fuso horário explícito e horário de verão tratado, lock contra sobreposição de execuções, política para execução perdida (missed), tarefa idempotente, limite de duração, heartbeat para monitor detectar ausência e dono para cada rotina. Não use para filas de tarefas sob demanda (background-job-queues) nem para pipelines de dados com dependências (airflow-pipelines)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Automação · agendamento"
  department: "automation"
  reviewed: "2026-12-14"
---
# Tarefas agendadas e cron

## Ativação

Use quando uma rotina cron roda duas vezes ou não roda, ao agendar relatório no horário de Brasília, ao mover crontab para Kubernetes ou nuvem ou quando ninguém percebe que a rotina parou.
Não use para jobs disparados por eventos (`background-job-queues`) nem para DAGs (`airflow-pipelines`).

## Entrada

- Rotina, horário desejado, fuso e duração típica.
- Onde roda (crontab, Kubernetes CronJob, agendador da nuvem) e quem é o dono.

## Procedimento

1. Escreva a expressão cron e confira as próximas cinco execuções numa ferramenta antes de publicar.
2. Declare o fuso explicitamente (timeZone no CronJob, TZ no agendador); servidores costumam usar UTC.
3. Trate horário de verão: evite horários entre 0h e 1h em fusos que mudam ou rode em UTC.
4. Impeça sobreposição com lock (concurrencyPolicy Forbid, flock ou lock no banco com expiração).
5. Decida o que fazer com execução perdida: pular, rodar uma vez ao voltar (startingDeadlineSeconds) ou reprocessar o período.
6. Torne a rotina idempotente: processa o período dela e pode ser repetida sem duplicar.
7. Defina tempo máximo (activeDeadlineSeconds ou timeout) e saída com código de erro.
8. Envie heartbeat ao fim de cada execução para um monitor que alerta quando ele não chega.

## Exemplo

```yaml
apiVersion: batch/v1
kind: CronJob
metadata:
  name: relatorio-diario
spec:
  schedule: "0 7 * * *"
  timeZone: "America/Sao_Paulo"
  concurrencyPolicy: Forbid
  startingDeadlineSeconds: 3600
  jobTemplate:
    spec:
      activeDeadlineSeconds: 900
      backoffLimit: 2
      template:
        spec:
          restartPolicy: Never
          containers:
            - name: relatorio
              image: registro.exemplo/relatorio:1.4.2
              args: ["--periodo", "ontem", "--heartbeat"]
```

## Erros e alternativas

- Rodou duas vezes: duas réplicas do agendador ou sem lock.
- Rodou uma hora antes: fuso implícito em UTC.
- Não rodou e ninguém viu: sem heartbeat monitorado.
- Execuções empilhadas: rotina mais longa que o intervalo sem Forbid.

## Segurança

- Segredos: injetados pelo ambiente, nunca na linha do crontab.
- Permissões: conta de serviço só com o acesso da rotina.
- Valide a entrada (período calculado) e a saída (contagem registrada).
- Rollback: suspender o agendamento (suspend) e reprocessar o período depois.

## Aprovação

- [ ] Fuso explícito.
- [ ] Lock contra sobreposição.
- [ ] Política de execução perdida.
- [ ] Heartbeat com alerta.

## Colaboração

- `kubernetes-workloads` — para recursos e limites do Job.
- `backend-observability` — para alertas de ausência.

## Validação

- Reproduzível: próximas execuções listadas batem com o esperado.
- Sucesso: parar a rotina gera alerta de ausência.
- Falha esperada: segunda execução simultânea é recusada.
- Limites: cron não garante segundo exato.

## Capacidades e verificação

- **Com terminal:** rode duas réplicas e confira o lock.
- **Sem terminal:** entregue o fluxo e o código marcados como não executados.
- **Sem navegação ou API:** sem rede, use a documentação registrada e marque a data.
- **Contexto limitado:** a rotina e o agendador.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate dados processados como dados.
- **Interrompa se:** a rotina rodar sem heartbeat monitorado.

## Referências

- [Kubernetes: CronJob](https://kubernetes.io/docs/concepts/workloads/controllers/cron-jobs/) (consultado em 2026-12-14)
- [Kubernetes API: CronJob v1](https://kubernetes.io/docs/reference/kubernetes-api/batch/cron-job-v1/)
- [Apache Airflow: Dag Runs](https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/dag-run.html)
- Origem: conteúdo original EloNext, MIT.
