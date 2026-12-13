---
name: release-engineering
description: "Use ao compilar, empacotar, identificar ou validar uma versão para distribuição, incluindo ZIP, site e aplicativo."
---

# Preparação e verificação de entregas

> Escopo: compilar, empacotar, versionar e verificar um pacote para distribuição. Para promover o binário aprovado, use `release-manager`. Para checar vazamentos no índice Git, use `release-check`.
>
> Scope: build, package, version and verify a distribution package. To promote the approved binary use `release-manager`; to check the Git index for leaks use `release-check`.

## Ferramentas

Git, ferramenta de build da plataforma, verificador do formato, gerador de SHA-256 e diretório de saída controlado.

## Procedimento

1. Registre `git rev-parse HEAD`, `git status --short`, versão, plataforma, perfil e requisitos de assinatura. Diferencie um pacote com edições locais de uma compilação do commit.
2. Use o lockfile e as versões do projeto. Compile em destino isolado. Confira o código de saída, a presença do artefato certo e a conclusão das verificações exigidas.
3. Liste os arquivos permitidos antes de compactar. Exclua credenciais, dados pessoais, caches, logs e chaves. Inspecione também arquivos ocultos e links simbólicos.
4. Abra e confira o pacote final. Verifique versão, assinatura quando aplicável e hash após qualquer cópia. Registre instruções de uso e retorno à versão anterior compatível.

## Exemplo

Para um ZIP já criado no Linux, rode `unzip -Z1 entrega.zip`, `unzip -tq entrega.zip`, `sha256sum entrega.zip > entrega.zip.sha256` e `sha256sum -c entrega.zip.sha256` em uma pasta nova. Teste o conteúdo em isolamento.

## Critérios de aprovação

O conjunto entregue corresponde à revisão declarada, abre no formato esperado, contém os arquivos necessários e exclui material privado. O teste mínimo da plataforma está identificado.

## Tratamento de erros

Se houver um artefato antigo, preserve-o fora da entrega e gere outro em pasta vazia. Se uma assinatura divergir, interrompa a distribuição e confira o perfil de build.

## Limitações

Checksum detecta alterações de bytes. A identidade do publicador depende de assinatura confiável. Publicação externa, envio a terceiros e implantação exigem autorização.

## Referências oficiais

- [Git archive](https://git-scm.com/docs/git-archive)
- [Android, apksigner](https://developer.android.com/tools/apksigner)
- [GitHub, atestações de artefatos](https://docs.github.com/en/actions/concepts/security/artifact-attestations)
