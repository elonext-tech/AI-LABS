# Manutenção do repositório · Repository maintenance

Configurações do GitHub que o mantenedor aplica manualmente. Elas não estão no código e exigem acesso de administrador. Estado conferido em 2026-12-13.

GitHub settings the maintainer applies by hand. They require admin access. State checked on 2026-12-13.

| Recurso / Feature | Estado / State | Onde / Where |
|---|---|---|
| Secret scanning | Ativo / enabled | [Settings › Advanced Security](https://github.com/elonext-tech/AI-LABS/settings/security_analysis) |
| Push protection | Ativo / enabled | mesma tela / same page |
| Private vulnerability reporting | Desativado / disabled | mesma tela / same page |
| Dependabot alerts e security updates | Desativado / disabled | mesma tela / same page |
| Dependabot version updates (Actions) | Ativo via `.github/dependabot.yml` | repositório / repository |
| CodeQL (Python e JavaScript) | Ativo via `.github/workflows/codeql.yml` | repositório / repository |
| CODEOWNERS | `* @elonext-tech` | `.github/CODEOWNERS` |
| Permissões dos workflows | `contents: read` por padrão; escrita só no job de proposta da descoberta | workflows |
| Proteção do `main` | Ausente / none | [Settings › Branches](https://github.com/elonext-tech/AI-LABS/settings/branches) |

## Proteção do `main` / Branch protection

Recomendado para um mantenedor único: exigir PR sem aprovação mínima (não é possível aprovar o próprio PR), exigir as verificações abaixo, bloquear force push e exclusão, e **não** aplicar a regra a administradores, para não bloquear o próprio mantenedor.

Recommended for a single maintainer: require a PR with zero approvals, require the checks below, block force pushes and deletion, and do not enforce on admins.

Com o GitHub CLI autenticado como administrador / With an admin-authenticated GitHub CLI:

```sh
cat > protection.json <<'JSON'
{"required_status_checks":{"strict":false,"contexts":["validate","verify",
 "portability (ubuntu-latest)","portability (windows-latest)","portability (macos-latest)",
 "analyze (python)","analyze (javascript-typescript)"]},
 "enforce_admins":false,
 "required_pull_request_reviews":{"required_approving_review_count":0},
 "restrictions":null,"allow_force_pushes":false,"allow_deletions":false}
JSON
gh api -X PUT repos/elonext-tech/AI-LABS/branches/main/protection --input protection.json
gh api -X PUT repos/elonext-tech/AI-LABS/private-vulnerability-reporting
gh api -X PUT repos/elonext-tech/AI-LABS/vulnerability-alerts
gh api -X PUT repos/elonext-tech/AI-LABS/automated-security-fixes
```

Para desfazer a proteção / To undo: `gh api -X DELETE repos/elonext-tech/AI-LABS/branches/main/protection`.

O job agendado de descoberta abre PRs em rascunho e não envia ao `main`, então continua funcionando com a proteção. The scheduled discovery job opens draft PRs only.

## Verificação da publicação / Publication check

Depois de cada merge no `main`, aguarde "pages build and deployment" e rode manualmente o workflow "Validate library". Ele baixa o site publicado e compara byte a byte `index.html`, os arquivos de `portal/`, `catalog.json` e as referências com o commit.

After each merge, wait for Pages and run "Validate library" manually; it compares the published files with the commit byte by byte.

## Antes de publicar / Before publishing

```sh
python3 -m unittest discover -s tests
python3 scripts/check.py
python3 .github/verify.py
python3 scripts/guard.py --history
python3 -m orchestration.benchmark
python3 -m tests.runtime_integrations --mcp-only   # requer / requires the MCP SDK
```

Se alterar um arquivo catalogado, rode `python3 scripts/refresh.py` e `python3 scripts/market.py` (gera `index.html` e `portal/bm25.json`). If a cataloged file changes, run both scripts.

## Identidade do repositório / Repository identity

O ambiente do agente não pode alterar as configurações do repositório. Proposta de descrição e tópicos para o mantenedor aplicar, se aprovar:

The agent environment cannot change repository settings. Proposed description and topics for the maintainer to apply if approved:

```sh
gh repo edit elonext-tech/AI-LABS \
  --description "EloNext AI-LABS: 400 skills, 60 agents and a local orchestrator for AI-assisted engineering across 20 departments, with audits and tests." \
  --add-topic agent-skills --add-topic ai-agents --add-topic mcp --add-topic multi-agent \
  --add-topic orchestration --add-topic llm --add-topic developer-tools
```

Na fase 8.0, `python3 -m orchestration.lab run` substitui a lista acima para as suítes locais e registra o resultado em `docs/lab/results.json`. In phase 8.0, the lab command runs the local suites and records results.
