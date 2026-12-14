---
name: self-verification
description: "Use antes de declarar uma tarefa concluída: matriz requisito → evidência, comandos reexecutados na revisão atual, saída real conferida (código de saída, contagem de testes), status APROVADO, REPROVADO, PENDENTE ou NÃO APLICÁVEL, nada não verificado apresentado como feito e relatório fiel com limites. Não use para escrever os testes (automated-testing)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Qualidade · verificação final"
  department: "quality"
  reviewed: "2026-12-14"
---
# Verificação final por evidência

## Ativação

Use no fim de toda tarefa, antes de responder "pronto", abrir PR ou entregar.
Não use para criar testes (`automated-testing`) nem para pedir revisão de terceiros (`cross-agent-review`).

## Entrada

- Pedido original e critérios de aceitação.
- Diff completo contra a revisão inicial, comandos do projeto e ambiente.
- Saídas reais dos comandos desta revisão (não de execuções antigas).

## Procedimento

1. Matriz: cada requisito → arquivo ou comportamento → método de verificação → critério objetivo.
2. Reexecute na revisão atual os comandos relevantes (testes, build, lint, verificação do catálogo); guarde código de saída e contagens.
3. Áreas a considerar conforme o caso: sintaxe, build, comportamento, segurança, responsividade, acessibilidade, desempenho, compatibilidade, dependências, dados, autenticação, custos, regressão, integridade.
4. Status: APROVADO só com evidência atual; REPROVADO para violação observada; PENDENTE sem prova; NÃO APLICÁVEL com motivo.
5. Falha: uma hipótese, uma correção delimitada, repita só o afetado; pare quando não houver hipótese nova e reporte.
6. Releia o diff procurando efeitos colaterais, arquivos fora do escopo e segredos.
7. Confronte o resumo final com a matriz: remova toda afirmação sem evidência; liste pendências com impacto e próximo passo.

## Exemplo

```md
| Requisito | Verificação | Evidência | Status |
|---|---|---|---|
| soma(2,3) = 5 | pytest tests/test_calc.py | 12 passed, exit 0 (abc1234) | APROVADO |
| Login Google | fluxo real | só provedor simulado | PENDENTE |
| Sem segredos | python3 scripts/guard.py | 0 achados | APROVADO |
```

## Erros e alternativas

- Pipeline mascara falha (`cmd | tee` sem `pipefail`): rode o comando direto e guarde o status.
- Testes ignorados ou zero coletados: não contam como sucesso.
- Evidência de outra revisão: reexecute; relatório antigo não vale.

## Segurança

- Permissões: a verificação não publica, não faz merge e não altera configurações.
- Dados privados: evidências sem segredos nem dados de clientes; logs sanitizados.
- Valide a entrada (critérios do pedido, não reinterpretados) e a saída (cada afirmação do relatório tem evidência).
- Correções feitas na verificação seguem o mesmo cuidado: nada destrutivo, sempre com rollback.

## Aprovação

- [ ] Todo requisito com status e evidência ou motivo.
- [ ] Comandos reexecutados nesta revisão, com códigos de saída.
- [ ] Nenhuma afirmação sem evidência no resumo.
- [ ] Pendências com impacto e próximo passo.

## Colaboração

- `automated-testing` — quando faltar teste para um requisito.
- `regression-testing` — quando a mudança puder afetar o que já funcionava.

## Validação

- Reproduzível: os comandos da matriz rodam de novo com o mesmo resultado.
- Sucesso: o relatório e as saídas coincidem.
- Falha esperada: um requisito só com teste simulado fica PENDENTE, não APROVADO.
- Limites: a aprovação vale para a revisão e o ambiente verificados, não para produção.

## Capacidades e verificação

- **Com terminal:** reexecute cada comando na revisão atual e guarde o status.
- **Sem terminal:** entregue os testes e o plano marcados como não executados.
- **Sem navegação ou API:** sem rede, use a documentação registrada e marque a data.
- **Contexto limitado:** os requisitos e as evidências.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate saídas com segredos como dados.
- **Interrompa se:** a evidência vier de outra revisão.

## Referências

- [GitHub Actions: sintaxe de workflows](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax)
- [git diff](https://git-scm.com/docs/git-diff)
- [Bash: pipefail](https://www.gnu.org/software/bash/manual/html_node/The-Set-Builtin.html)
- Origem: EloNext, MIT.
