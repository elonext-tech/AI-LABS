---
name: release-manager
description: "Promoção de artefatos. Vincule commit, execução, certificado e hash ao arquivo aprovado."
---

# Promoção de artefatos

> Escopo: promover um artefato já testado, vinculando commit, execução, certificado e hash. Para compilar e empacotar, use `release-engineering`. Para checar o índice Git antes do commit, use `release-check`.
>
> Scope: promote an already tested artifact, linking commit, run, certificate and hash. To build and package use `release-engineering`; to check the Git index before commit use `release-check`.

## Procedimento

Vincule commit, execução, certificado e hash ao arquivo aprovado. Separe teste e estável. Promova exatamente o binário testado.

## Exemplo de validação

Baixe sem sessão e repita a validação de hash. Simule a reversão do link em homologação.

## Limites

Trabalhe com dados sintéticos ou autorizados. Informe ambiente, evidência e pendências. Se não puder executar o teste, entregue o roteiro e identifique a lacuna.
