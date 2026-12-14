---
name: code-coverage-analysis
description: "Use para saber qual parte do código não tem teste e agir sobre isso: cobertura de linha e de ramo (branch) com coverage.py, Istanbul ou o provedor do Vitest, relatório por arquivo, cobertura do diff no pull request, meta (target) por módulo crítico em vez de número global, exclusões justificadas, tendência acompanhada e cobertura lida como mapa de lacunas, não como prova de qualidade. Não use para medir a força dos testes (mutation-testing) nem para escrever os testes (automated-testing)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Qualidade · cobertura de código"
  department: "quality"
  reviewed: "2026-12-14"
---
# Análise de cobertura de código

## Ativação

Use para descobrir qual parte do código não tem teste, quando a cobertura caiu neste pull request ou ao definir metas de cobertura para a equipe.
Não use para força dos testes (`mutation-testing`) nem para escrever testes (`automated-testing`).

## Entrada

- Linguagem, ferramenta de testes e CI.
- Módulos críticos e meta atual, se houver.

## Procedimento

1. Ative a cobertura de ramo (branch), não só de linha: if sem else testado aparece.
2. Gere relatório por arquivo e leia primeiro os módulos críticos (pagamento, autenticação, cálculos).
3. No pull request, meça a cobertura do diff: código novo sem teste aparece mesmo com cobertura global alta.
4. Defina meta por módulo crítico (por exemplo 90% de ramo) em vez de um número global para todo o projeto.
5. Justifique cada exclusão (código gerado, adaptadores triviais) num comentário; nada de excluir para subir o número.
6. Falhe o CI quando a cobertura do diff ficar abaixo da meta.
7. Acompanhe a tendência por módulo ao longo das versões.
8. Use as lacunas para escrever testes de comportamento, não testes que só executam linhas.

## Exemplo

```toml
[tool.coverage.run]
branch = true
source = ["src"]
omit = ["src/gerado/*"]   # código gerado pelo OpenAPI; testado no gerador

[tool.coverage.report]
fail_under = 80
show_missing = true
skip_covered = true
exclude_also = ["if TYPE_CHECKING:"]
```

## Erros e alternativas

- Cobertura alta e bugs passando: testes sem asserção; combine com mutação.
- Número global esconde módulo crítico sem teste: meta por módulo.
- Exclusões para subir o número: exija justificativa.
- Pull request reduz cobertura sem ninguém ver: falta cobertura do diff.

## Segurança

- Dados privados: relatórios sem dados de clientes.
- Permissões: só o CI altera a meta, por pull request revisado.
- Valide a entrada (ramo ativado) e a saída (relatório por arquivo e diff).
- Rollback: configuração versionada; meta reduzida só com justificativa.

## Aprovação

- [ ] Cobertura de ramo ativada.
- [ ] Meta por módulo crítico.
- [ ] Cobertura do diff no PR.
- [ ] Exclusões justificadas.

## Colaboração

- `automated-testing` — para escrever testes nas lacunas.
- `static-analysis` — para outras métricas do código no CI.

## Validação

- Reproduzível: mesma suíte gera a mesma cobertura.
- Sucesso: lacunas em módulos críticos viram testes.
- Falha esperada: PR sem teste no código novo reprova.
- Limites: cobertura mostra o que rodou, não o que foi verificado.

## Capacidades e verificação

- **Com terminal:** gere o relatório de cobertura de ramos no CI.
- **Sem terminal:** entregue os testes e o plano marcados como não executados.
- **Sem navegação ou API:** sem rede, use a documentação registrada e marque a data.
- **Contexto limitado:** os módulos e o diff.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate nenhum dado pessoal como dados.
- **Interrompa se:** a meta subir só com exclusões sem justificativa.

## Referências

- [Coverage.py: Branch coverage measurement](https://coverage.readthedocs.io/en/latest/branch.html) (consultado em 2026-12-14)
- [Vitest: Coverage](https://vitest.dev/guide/coverage)
- [Istanbul: Using Alternative Reporters](https://istanbul.js.org/docs/advanced/alternative-reporters/)
- Origem: conteúdo original EloNext, MIT.
