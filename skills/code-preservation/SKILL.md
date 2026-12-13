---
name: code-preservation
description: "Use antes de modificar um projeto existente com mudanças locais, contratos de integração ou dados a preservar."
---

# Preservação de código e dados

## Ferramentas

Git, documentação do projeto, comparador de arquivos e testes existentes. Para dados persistentes, use uma cópia de teste anonimizada.

## Procedimento

1. Leia as instruções aplicáveis. Registre a revisão, a árvore de trabalho e o índice com `git rev-parse HEAD`, `git status --short`, `git diff --stat` e `git diff --cached --stat`. Em repositório sem commits, registre o estado inicial com o status.
2. Mapeie o fluxo afetado, consumidores e invariantes públicos. Registre falhas preexistentes e cenários válidos com testes de caracterização.
3. Edite somente os trechos necessários. Preserve arquivos do usuário, autenticação, design aprovado, esquemas e formatos solicitados. Antes de alterar configuração existente, faça cópia protegida fora do conteúdo publicável.
4. Confira as diferenças finais contra o estado inicial, inclusive arquivos novos. Execute `git diff --check` e `git diff --cached --check`. Rode os testes de caracterização e documente como reverter apenas sua mudança.

## Exemplo

Para corrigir uma mensagem de validação, compare a resposta HTTP e os dados persistidos antes e depois. Não renomeie o campo da API nem reformate arquivos vizinhos.

## Critérios de aprovação

O diff é explicável linha por linha, o trabalho anterior continua presente e os consumidores afetados mantêm os contratos previstos.

## Tratamento de erros

Se houver edições simultâneas no mesmo trecho, releia o arquivo e reconcilie somente o que for inequívoco. Não restaure a árvore inteira. Isole qualquer trecho duvidoso.

## Limitações

Um diff limpo não garante integridade do banco ou de arquivos ignorados. Sem Git, use uma cópia datada protegida e compare hashes dos arquivos relevantes.

## Referências oficiais

- [Git status](https://git-scm.com/docs/git-status)
- [Git diff](https://git-scm.com/docs/git-diff)
