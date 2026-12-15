---
name: deployment-engineering
description: "Use para publicar sites, apps e serviços com segurança: pipeline de CI/CD, ambientes de staging e produção com aprovação, variáveis e segredos por ambiente, build único promovido, migrações compatíveis, smoke tests após o deploy, cache e invalidação, monitoramento e rollback para a versão anterior (GitHub Pages, Firebase Hosting, Cloudflare, servidores). Não use para gerar o pacote (release-engineering)."
license: MIT
metadata:
  version: "7.0.1"
  specialty: "Cloud · implantação"
  department: "cloud"
  reviewed: "2026-12-14"
---
# Implantação e rollback

## Ativação

Use ao configurar ou executar um deploy, criar staging, automatizar publicação ou quando um deploy quebrou produção.
Não use para versionar e empacotar (`release-engineering`) nem para rollout gradual de apps em loja (`release-manager`).

## Entrada

- `git status --short` limpo e `git rev-parse HEAD`; destino, regras de proteção e quem aprova.
- Plataforma (GitHub Pages, Firebase Hosting, Cloudflare Pages/Workers, VPS, Kubernetes) e como ela guarda versões.
- Variáveis e segredos por ambiente; migrações pendentes; versão atual em produção.

## Procedimento

1. Pipeline: instalação congelada (`npm ci` ou equivalente), testes, build, artefato com SHA-256 ligado ao commit.
2. Um build, vários ambientes: o mesmo artefato vai para staging e depois para produção; configuração por variáveis, não por rebuild.
3. Segredos no cofre do CI ou da plataforma, por ambiente, com escopo mínimo; ambientes protegidos com aprovação manual para produção.
4. Migrações: expandir antes do deploy, contrair depois que a versão nova estabilizar.
5. Smoke tests após publicar: rota principal 200, versão servida = commit, uma operação funcional, sem erros novos no monitoramento.
6. Cache: arquivos com hash no nome e cache longo; HTML com cache curto ou revalidação; invalide a CDN quando necessário; atualize o service worker com cuidado.
7. Rollback: saiba antes como voltar (versão anterior da plataforma, redeploy do artefato anterior) e quanto tempo leva; ensaie em staging.
8. Registre: commit, artefato, ambiente, horário, quem aprovou e resultado dos smoke tests.

## Exemplo

```yaml
jobs:
  deploy:
    environment: production   # exige aprovação configurada no repositório
    permissions: { contents: read, id-token: write }
    steps:
      - uses: actions/download-artifact@<sha-fixado>
        with:
          name: site-${{ github.sha }}
      - run: sha256sum -c SHA256SUMS
      - run: ./scripts/publicar.sh && curl -fsS https://exemplo.com/version | grep "${{ github.sha }}"
```

## Erros e alternativas

- Funciona no staging e não em produção: variável ou segredo diferente; compare a configuração, não o código.
- Usuários veem versão antiga: cache do HTML ou do service worker.
- GitHub Pages mostra arquivos crus (CSS ausente, variáveis de template `{{ }}` visíveis): a fonte "Deploy from a branch" publica o branch como está; site com build precisa da fonte GitHub Actions (upload-pages-artifact e deploy-pages).
- Deploy verde e site quebrado: confira o endereço público depois de publicar (HTML e recursos com status 200, sem marcadores de template, console limpo), não só o build local.
- Rollback impossível por migração: publique uma correção compatível em vez de voltar.

## Segurança

- Permissões: deploy em produção só com autorização; tokens com escopo mínimo e OIDC quando disponível.
- Dados privados: segredos nunca em logs ou no artefato; staging sem dados reais de clientes.
- Valide a entrada (hash do artefato, commit aprovado) e a saída (versão servida e smoke tests).
- Rollback e migrações destrutivas com plano escrito, backup e responsável.

## Aprovação

- [ ] Mesmo artefato em staging e produção, com hash conferido.
- [ ] Aprovação registrada para produção.
- [ ] Smoke tests passaram; versão servida = commit.
- [ ] Rollback conhecido e ensaiado.

## Colaboração

- `release-engineering` — para gerar o artefato.
- `github-maintainer` — para proteger branches e ambientes.

## Validação

- Reproduzível: o pipeline com smoke tests em staging.
- Sucesso: `/version` retorna o commit publicado e a rota principal responde 200.
- Falha esperada: um artefato com hash diferente é recusado antes de publicar.
- Limites: smoke tests não cobrem todos os fluxos; monitore após o deploy.

## Capacidades e verificação

- **Com terminal:** publique em staging e rode os smoke tests.
- **Sem terminal:** entregue plano e comandos marcados como não executados.
- **Sem navegação ou API:** sem rede, use a documentação registrada e marque a data.
- **Contexto limitado:** o pipeline e os ambientes.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate segredos por ambiente como dados.
- **Interrompa se:** o rollback não for conhecido antes do deploy.

## Referências

- [Ambientes de implantação (GitHub)](https://docs.github.com/en/actions/how-tos/deploy/configure-and-manage-deployments/manage-environments)
- [Fonte de publicação do GitHub Pages](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site)
- [OpenID Connect no Actions (GitHub)](https://docs.github.com/en/actions/concepts/security/openid-connect)
- [Firebase Hosting: reverter versões](https://firebase.google.com/docs/hosting/manage-hosting-resources)
- Origem: EloNext, MIT.
