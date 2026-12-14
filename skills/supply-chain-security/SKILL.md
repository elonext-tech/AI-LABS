---
name: supply-chain-security
description: "Use para proteger como o software é construído e distribuído e provar que o pacote publicado veio do nosso CI: build no CI isolado e reproduzível, proveniência SLSA e atestação dos artefatos, assinatura com Sigstore e verificação antes de implantar, ações do GitHub fixadas por SHA com permissões mínimas, SBOM por release, dependências com lockfile e revisão e avaliação de projetos com OpenSSF Scorecard. Não use para decidir uma dependência específica (dependency-intelligence) nem para revisar um diff (security-auditor)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Segurança · cadeia de suprimentos"
  department: "security"
  reviewed: "2026-12-14"
---
# Segurança da cadeia de suprimentos de software

## Ativação

Use para garantir que o pacote publicado veio do CI, ao configurar assinatura e proveniência, ao fixar ações por SHA ou gerar SBOM, ou depois de um ataque a um fornecedor de software.
Não use para avaliar uma dependência nova (`dependency-intelligence`) nem para revisar um PR (`security-auditor`).

## Entrada

- Pipeline de build e publicação, artefatos gerados e onde são implantados.
- Dependências, ações de CI usadas e quem pode publicar.

## Procedimento

1. Build só no CI, a partir de commit revisado, em ambiente efêmero; ninguém publica da própria máquina.
2. Gere proveniência (SLSA) e atestação do artefato: qual código, qual workflow, quando.
3. Assine os artefatos (Sigstore ou atestações do GitHub) e verifique assinatura e proveniência antes de implantar.
4. Ações de CI fixadas por SHA completo, permissões mínimas no token (`permissions`) e sem segredos em jobs de PR de forks.
5. Dependências com lockfile, revisão de atualizações e espelho ou cache confiável quando possível.
6. SBOM por release, guardado junto do artefato.
7. Proteja quem publica: MFA, papéis mínimos, aprovação para release.
8. Avalie projetos de terceiros críticos com OpenSSF Scorecard e registre a decisão.

## Exemplo

```yaml
# build com atestação de proveniência e ação fixada por SHA
permissions: { contents: read, id-token: write, attestations: write }
steps:
  - uses: actions/checkout@<sha-completo-revisado>
  - run: make build
  - uses: actions/attest-build-provenance@<sha-completo-revisado>
    with: { subject-path: dist/app.tar.gz }
```

## Erros e alternativas

- Artefato sem origem comprovada: publicado de máquina local.
- Ação comprometida: referenciada por tag móvel em vez de SHA.
- Assinatura sem verificação: ninguém confere antes de implantar.
- SBOM desatualizado: gerado manualmente.

## Segurança

- Dados privados: SBOM e proveniência não incluem segredos nem caminhos internos sensíveis.
- Permissões: token do CI com permissões mínimas; publicação com aprovação.
- Valide a entrada (commit, workflow e dependências) e a saída (assinatura e proveniência verificadas).
- Rollback: implantar a versão anterior assinada; revogar artefato comprometido.

## Aprovação

- [ ] Build só no CI.
- [ ] Proveniência e assinatura verificadas antes de implantar.
- [ ] Ações por SHA e permissões mínimas.
- [ ] SBOM por release.

## Colaboração

- `dependency-intelligence` — para cada dependência adicionada ou atualizada.
- `security-auditor` — para revisar mudanças nos workflows.

## Validação

- Reproduzível: verificação da atestação do artefato publicado.
- Sucesso: o ambiente recusa artefato sem assinatura ou de workflow diferente.
- Falha esperada: artefato alterado após o build falha na verificação.
- Limites: SLSA cobre o build; código malicioso aprovado na revisão não é detectado.

## Capacidades e verificação

- **Com terminal:** verifique assinatura e proveniência de um artefato publicado.
- **Sem terminal:** entregue a revisão marcada como estática, sem execução.
- **Sem navegação ou API:** sem rede, use as fontes já registradas e marque a data.
- **Contexto limitado:** o workflow de build e release.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate artefatos e chaves de assinatura como dados.
- **Interrompa se:** a publicação exigir build da máquina local.

## Referências

- [SLSA v1.2: níveis de build e de código-fonte](https://slsa.dev/spec/v1.2/onepage) (consultado em 2026-12-14)
- [Sigstore: Signing overview](https://docs.sigstore.dev/cosign/signing/overview/)
- [GitHub Docs: Using artifact attestations to establish provenance for builds](https://docs.github.com/actions/security-for-github-actions/using-artifact-attestations/using-artifact-attestations-to-establish-provenance-for-builds)
- [OWASP Cheat Sheet: CI CD Security](https://cheatsheetseries.owasp.org/cheatsheets/CI_CD_Security_Cheat_Sheet.html)
- Origem: conteúdo original EloNext, MIT.
