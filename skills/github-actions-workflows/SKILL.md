---
name: github-actions-workflows
description: "Use para automatizar tarefas do repositório com GitHub Actions além do deploy: triagem de issues e PRs, tarefas agendadas (schedule), workflows reutilizáveis (reusable) com entradas tipadas, permissions mínimas do GITHUB_TOKEN por job, actions de terceiros fixadas (pin) por SHA, concurrency para não rodar em dobro, pull_request_target evitado com código não confiável e segredos por ambiente. Não use para o pipeline de publicação (deployment-engineering) nem para varreduras de segurança no CI (security-testing-pipeline)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Automação · GitHub Actions"
  department: "automation"
  reviewed: "2026-12-14"
---
# Automação de repositório com GitHub Actions

## Ativação

Use ao automatizar triagem de issues, rótulos e lembretes, ao criar tarefa agendada no repositório, ao reaproveitar workflows entre repositórios ou ao revisar permissões de um workflow.
Não use para pipeline de deploy (`deployment-engineering`) nem para SAST e DAST (`security-testing-pipeline`).

## Entrada

- Tarefa, evento que dispara e repositórios envolvidos.
- Política da organização para actions e segredos.

## Procedimento

1. Escolha o evento mais estreito (issues opened, pull_request, schedule, workflow_dispatch) e filtre por caminho ou rótulo.
2. Declare permissions no topo como somente leitura e conceda escrita só no job que precisa (issues: write, por exemplo).
3. Fixe (pin) cada action de terceiros pelo SHA completo do commit, com comentário da versão.
4. Use concurrency com cancel-in-progress para não rodar a mesma automação duas vezes.
5. Extraia passos repetidos para workflow reutilizável (workflow_call) com entradas tipadas e segredos explícitos.
6. Lembre que schedule roda em UTC, pode atrasar e é desativado em repositório público sem atividade.
7. Evite pull_request_target com checkout do código do PR; nunca interpole título ou corpo direto no shell, passe por variável de ambiente.
8. Teste com workflow_dispatch e registre o resultado no resumo do job.

## Exemplo

```yaml
name: triagem-issues
on:
  issues:
    types: [opened]
permissions:
  contents: read
concurrency:
  group: triagem-${{ github.event.issue.number }}
  cancel-in-progress: true
jobs:
  rotular:
    runs-on: ubuntu-latest
    permissions:
      issues: write
    steps:
      - uses: actions/github-script@60a0d83039c74a4aee543508d2ffcb1c3799cdea # v7.0.1
        env:
          TITULO: ${{ github.event.issue.title }}
        with:
          script: |
            const t = process.env.TITULO.toLowerCase();
            if (t.includes('erro')) await github.rest.issues.addLabels({
              ...context.repo, issue_number: context.issue.number, labels: ['bug'] });
```

## Erros e alternativas

- Injeção de comando: título da issue interpolado direto no run; use env.
- Token com escrita em tudo: falta permissions no topo.
- Action trocada por versão maliciosa: tag em vez de SHA fixado.
- Tarefa agendada parou: repositório sem atividade desativou o schedule.

## Segurança

- Segredos: por ambiente e só nos jobs que usam; nunca em logs.
- Permissões: GITHUB_TOKEN mínimo e OIDC no lugar de chave longa.
- Valide a entrada de eventos (texto de usuários é não confiável) e a saída no resumo.
- Rollback: reverter o arquivo do workflow; automações destrutivas com modo simulação.

## Aprovação

- [ ] Permissions mínimas declaradas.
- [ ] Actions fixadas por SHA.
- [ ] Concurrency definida.
- [ ] Teste por workflow_dispatch registrado.

## Colaboração

- `supply-chain-security` — para fixar e revisar dependências e actions.
- `secrets-management` — para segredos por ambiente.

## Validação

- Reproduzível: execução manual com o mesmo evento dá o mesmo resultado.
- Sucesso: issue de teste recebe o rótulo certo.
- Falha esperada: título com comando não executa nada.
- Limites: schedule não é preciso; para horário exato use outro agendador.

## Capacidades e verificação

- **Com terminal:** rode o workflow num branch de teste.
- **Sem terminal:** entregue o fluxo e o código marcados como não executados.
- **Sem navegação ou API:** sem rede, use a documentação registrada e marque a data.
- **Contexto limitado:** o workflow e suas permissões.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate segredos do repositório como dados.
- **Interrompa se:** o workflow interpolar entrada externa direto no run.

## Referências

- [GitHub Docs: Secure use reference](https://docs.github.com/en/actions/reference/security/secure-use) (consultado em 2026-12-14)
- [GitHub Docs: GITHUB_TOKEN](https://docs.github.com/en/actions/concepts/security/github_token)
- [GitHub Docs: Securely using pull_request_target](https://docs.github.com/en/actions/reference/security/securely-using-pull_request_target)
- Origem: conteúdo original EloNext, MIT.
