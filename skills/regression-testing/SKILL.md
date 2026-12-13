---
name: regression-testing
description: "Use depois de corrigir falhas, alterar dependências ou refatorar fluxos com consumidores existentes."
---

# Validação contra regressões

> Escopo: regressão de código após correções, troca de dependências ou refatorações. Para a matriz entre aparelhos, versões e redes, use `regression-tester`. Para comparação de capturas, use `visual-regression`.
>
> Scope: code regression after fixes, dependency changes or refactors. For the device/version/network matrix use `regression-tester`; for screenshot comparison use `visual-regression`.

## Ferramentas

Comparador Git, suíte do projeto, dados de teste versionados, capturas e artefatos de referência identificados por revisão.

## Procedimento

1. Mapeie a alteração para contratos, consumidores, estados persistentes e combinações de plataformas. Priorize pelo impacto e probabilidade de regressão.
2. Registre a linha de base em ambiente comparável. Se a referência não estiver disponível, informe a lacuna e valide contra o contrato documentado.
3. Rode o caso original e os caminhos vizinhos. Na web, para mudanças de layout, teste 320, 375, 390, 768, 1024, 1440 e 1920 px. Confira foco, rolagem, erros, persistência e requisições.
4. Compare resultados por caso, ambiente e revisão. Separe falhas anteriores, novas, intermitentes, ignoradas e pendentes. Após corrigir, repita primeiro o caso afetado e depois sua matriz de risco.

## Exemplo

Ao mudar o formato de data, inclua usuários com dados antigos, meia-noite em fusos diferentes, campo vazio, salvamento e leitura após recarregar a interface.

## Critérios de aprovação

Os contratos preservados mantêm o comportamento acordado. Cada diferença visual ou funcional tem explicação verificada. Toda exclusão do escopo tem justificativa.

## Tratamento de erros

Se uma captura divergir, controle fontes, dados, escala e animações antes de atualizar a referência. Não amplie tolerâncias para ocultar falhas.

## Limitações

Sem a versão anterior, não conclua que uma falha era preexistente. Emulação não valida navegação em todos os aparelhos.

## Referências oficiais

- [Git diff](https://git-scm.com/docs/git-diff)
- [Playwright, emulação](https://playwright.dev/docs/emulation)
- [Playwright, comparação de imagens](https://playwright.dev/docs/test-snapshots)
