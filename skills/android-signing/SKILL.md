---
name: android-signing
description: "Assinatura Android. Use apksigner verify --print-certs no APK final."
---

# Assinatura Android

## Procedimento

Use apksigner verify --print-certs no APK final. Compare o SHA-256 com o certificado aprovado e o pacote com o instalado. Preserve a chave fora do Git.

## Exemplo de validação

Compare dois builds assinados e bloqueie a atualização de teste com um certificado divergente.

## Limites

Trabalhe com dados sintéticos ou autorizados. Informe ambiente, evidência e pendências. Se não puder executar o teste, entregue o roteiro e identifique a lacuna.
