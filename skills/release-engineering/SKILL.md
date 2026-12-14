---
name: release-engineering
description: "Use para compilar, versionar, empacotar e verificar uma entrega (ZIP, site estático, pacote de biblioteca, APK/AAB) a partir de um commit exato: SemVer, changelog, tag, build reproduzível, checksums SHA-256, assinatura e proveniência. Não use para promover o artefato aprovado (release-manager) nem para varrer o índice Git (release-check)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Entrega · build e empacotamento"
  department: "delivery"
  reviewed: "2026-12-14"
---
# Build, versão e empacotamento

## Ativação

Use quando for preciso gerar a versão a ser distribuída, definir o número de versão, montar o pacote e provar que ele corresponde ao commit.
Não use para publicar ou promover um artefato já aprovado (`release-manager`) nem para checar segredos no índice (`release-check`).

## Entrada

- Commit de origem (`git rev-parse HEAD`), estado limpo (`git status --short` vazio) e a versão anterior publicada.
- Tipo de mudança desde a última versão (quebra, funcionalidade, correção) para SemVer.
- Plataforma de destino, ferramenta de build fixada no lockfile e requisitos de assinatura.

## Procedimento

1. Número de versão: MAJOR para quebra de contrato, MINOR para funcionalidade compatível, PATCH para correção. Registre no CHANGELOG (seções Adicionado, Alterado, Corrigido, Removido).
2. Build a partir do commit, em pasta vazia, com dependências travadas (`npm ci`, pip com `--require-hashes` quando o projeto já usa, `./gradlew --offline` se possível). Nunca empacote a pasta de trabalho com edições locais.
3. Reprodutibilidade: fixe data de build (`SOURCE_DATE_EPOCH`), ordem de arquivos e versões; compare o hash de dois builds do mesmo commit. Diferença = fonte de não determinismo a documentar.
4. Lista de inclusão explícita antes de compactar. Exclua credenciais, `.env`, chaves, caches, logs, dados pessoais, arquivos ocultos e links simbólicos que saiam da pasta.
5. Verifique o pacote final: abra, liste, teste a integridade, confira versão embutida e assinatura quando houver.
6. Gere `SHA256SUMS` e, quando a plataforma permitir, atestação de proveniência (por exemplo, atestações de artefato do GitHub) e SBOM.
7. Tag anotada no commit (`git tag -a vX.Y.Z`) só depois das verificações; empurrar a tag é publicação e exige autorização.

## Exemplo

```sh
git status --short && git rev-parse HEAD
git archive --format=zip --prefix=app-1.4.0/ -o app-1.4.0.zip HEAD
unzip -Z1 app-1.4.0.zip | head && unzip -tq app-1.4.0.zip
sha256sum app-1.4.0.zip > SHA256SUMS && sha256sum -c SHA256SUMS
```

`git archive` empacota apenas arquivos versionados no commit, sem edições locais.

## Erros e alternativas

- Hashes diferentes entre dois builds: procure datas, caminhos absolutos, ordem de arquivos e dependências flutuantes.
- Pasta de trabalho suja: faça commit, stash ou um clone limpo; não empacote a cópia local.
- Sem chave de assinatura disponível: gere o pacote não assinado, marque como não publicável e registre a pendência.

## Segurança

- Permissões: build local ou em CI sem segredos de produção; chaves de assinatura só no ambiente autorizado.
- Dados privados: lista de inclusão explícita; inspecione arquivos ocultos antes de compactar.
- Valide a entrada (commit e lockfile corretos) e a saída (conteúdo, versão, hash, assinatura).
- Não sobrescreva pacotes publicados; uma versão publicada é imutável. Guarde o pacote anterior para rollback.

## Aprovação

- [ ] Pacote gerado do commit declarado, em pasta limpa, com dependências travadas.
- [ ] Versão SemVer coerente com o CHANGELOG.
- [ ] Conteúdo listado, sem material privado; integridade e hash verificados.
- [ ] Assinatura e proveniência quando a plataforma exigir; pendências registradas.

## Colaboração

- `release-check` — antes do commit da versão, para varrer o índice.
- `security-auditor` — quando a versão inclui mudanças em workflows ou dependências.
- `android-signing` — quando o pacote for APK ou AAB.

## Validação

- Reproduzível: os comandos do exemplo em um clone limpo.
- Sucesso: `sha256sum -c` retorna OK e a lista não contém arquivos fora do escopo.
- Falha esperada: alterar um byte do ZIP faz `sha256sum -c` falhar.
- Limites: checksum prova integridade, não autoria; autoria depende de assinatura confiável.

## Capacidades e verificação

- **Com terminal:** gere o pacote duas vezes e compare os hashes.
- **Sem terminal:** entregue os comandos de build marcados como não executados.
- **Sem navegação ou API:** sem rede, use a documentação registrada e marque a data.
- **Contexto limitado:** o commit e o processo de build.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate chaves de assinatura como dados.
- **Interrompa se:** não houver chave de assinatura autorizada.

## Referências

- [Versionamento semântico](https://semver.org/lang/pt-BR/) · [Keep a Changelog](https://keepachangelog.com/pt-BR/1.1.0/)
- [git archive](https://git-scm.com/docs/git-archive) · [Builds reproduzíveis](https://reproducible-builds.org/docs/source-date-epoch/)
- [Atestações de artefatos (GitHub)](https://docs.github.com/en/actions/concepts/security/artifact-attestations) · [SLSA](https://slsa.dev/)
- Origem: EloNext, MIT.
