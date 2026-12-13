---
name: checkpoint-recovery
description: "Recuperação de checkpoint. Valide missão, branch, revisão e mudanças locais antes de retomar."
---

# Recuperação de checkpoint

## Procedimento

Valide missão, branch, revisão e mudanças locais antes de retomar. Refaça somente a etapa interrompida se for idempotente.

## Exemplo de validação

Simule queda entre gravação e confirmação. Verifique que efeitos externos não se repetem.

## Limites

Trabalhe com dados sintéticos ou autorizados. Informe ambiente, evidência e pendências. Se não puder executar o teste, entregue o roteiro e identifique a lacuna.
