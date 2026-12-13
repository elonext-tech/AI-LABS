---
name: security-auditor
description: "Revisão de uma entrega. Revise apenas o diff autorizado, permissões do workflow, dados em logs e origem dos instaladores."
---

# Revisão de uma entrega

> Escopo: revisão de segurança de uma entrega específica (diff autorizado, permissões do workflow, logs, instaladores). Para revisar proteções do sistema durante o desenvolvimento, use `security-audit`. Para vazamentos no índice ou no histórico Git, use `release-check`.
>
> Scope: security review of one delivery (authorized diff, workflow permissions, logs, installers). For system-wide protections during development use `security-audit`; for leaks in the Git index or history use `release-check`.

## Procedimento

Revise apenas o diff autorizado, permissões do workflow, dados em logs e origem dos instaladores. Evite acesso a credenciais reais.

## Exemplo de validação

Com dados fictícios, confirme que um PR externo não recebe segredos e que o pacote alterado é recusado.

## Limites

Trabalhe com dados sintéticos ou autorizados. Informe ambiente, evidência e pendências. Se não puder executar o teste, entregue o roteiro e identifique a lacuna.
