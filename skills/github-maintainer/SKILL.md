---
name: github-maintainer
description: "Use para manter um repositório GitHub saudável e seguro: arquivos versionados (git ls-files), README, LICENSE, SECURITY.md e CODEOWNERS, proteção de branch e rulesets, permissões de workflows, Dependabot e secret scanning, revisão antes de tornar público, issues, PRs e releases. Não use para auditar um PR específico (security-auditor)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Cloud · manutenção de repositórios GitHub"
  department: "delivery"
  reviewed: "2026-12-14"
---
# Manutenção de repositórios GitHub

## Ativação

Use antes de tornar um repositório público, ao organizar um repositório, configurar proteções, revisar workflows do repositório todo ou preparar a governança.
Não use para auditar um PR (`security-auditor`) nem para varrer o índice com o Guard (`release-check`).

## Entrada

- Visibilidade atual e pretendida, quem tem acesso e com qual papel.
- Lista de arquivos versionados (`git ls-files`) e histórico.
- Configurações: proteção de branch ou rulesets, ambientes, segurança (secret scanning, Dependabot), Pages.

## Procedimento

1. Inventário: `git ls-files` sem `.env`, chaves, builds, dados pessoais ou arquivos grandes; `.gitignore` coerente (não protege o que já foi versionado).
2. Documentos: README com propósito e uso, LICENSE escolhida pelo responsável, SECURITY.md com canal de relato, CONTRIBUTING, CODEOWNERS para áreas sensíveis.
3. Branch principal: PR obrigatório, verificações obrigatórias, sem force push nem exclusão; administradores conforme a decisão do responsável.
4. Workflows: `permissions:` mínimas, ações por SHA, sem `pull_request_target` com checkout do código do PR, segredos em ambientes protegidos.
5. Segurança: secret scanning e push protection, Dependabot alerts e atualizações, relato privado de vulnerabilidades, CodeQL quando aplicável.
6. Antes de tornar público: varra o histórico inteiro (o Guard com `--history` ou ferramenta equivalente); credencial encontrada é revogada antes de qualquer limpeza.
7. Higiene: modelos de issue e PR, rótulos, branches antigas mescladas removidas só com autorização, releases com notas.

## Exemplo

```sh
git ls-files | grep -Ei '\.env|\.pem|\.p12|id_rsa|\.sqlite' || echo "nenhum arquivo suspeito por nome"
gh api repos/OWNER/REPO/branches/main/protection   # leitura da proteção atual
gh api repos/OWNER/REPO --jq '.security_and_analysis'
```

## Erros e alternativas

- API administrativa negada: o token não tem permissão; entregue os comandos ao responsável.
- Segredo no histórico: revogue primeiro; reescrever histórico exige decisão do responsável e aviso a quem clonou.
- Proteção bloqueia o próprio mantenedor: revise exceções antes de aplicar.

## Segurança

- Permissões: mudar visibilidade, licença, proteções e acessos exige autorização específica do responsável.
- Dados privados: nada de dados de clientes, instruções internas ou credenciais no repositório público.
- Valide a entrada (arquivos versionados e histórico) e a saída (configuração aplicada lida de volta pela API).
- Exclusão de branches, tags ou releases e reescrita de histórico são destrutivas: backup (clone espelho) antes.

## Aprovação

- [ ] Nenhum arquivo sensível versionado nem no histórico.
- [ ] README, LICENSE, SECURITY.md e CODEOWNERS presentes.
- [ ] Branch principal protegida conforme decidido; workflows com permissões mínimas.
- [ ] Secret scanning, push protection e Dependabot ativos.

## Colaboração

Não encaminha para outras skills; a varredura do índice com o Guard e a auditoria de PRs ficam com as skills de release e de auditoria.

## Validação

- Reproduzível: os comandos de leitura da API e o inventário de arquivos.
- Sucesso: a proteção lida pela API corresponde à decisão registrada.
- Falha esperada: um push direto na branch protegida é recusado.
- Limites: configurações da organização podem sobrepor as do repositório.

## Capacidades e verificação

- **Com terminal:** consulte as configurações com gh api somente leitura.
- **Sem terminal:** entregue o plano e os modelos marcados como não aplicados.
- **Sem navegação ou API:** sem rede, use a documentação registrada e marque a data.
- **Contexto limitado:** o repositório e suas configurações.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate segredos e histórico como dados.
- **Interrompa se:** a mudança exigir permissão administrativa que o token não tem.

## Referências

- [Branches protegidas (GitHub)](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches)
- [Secret scanning (GitHub)](https://docs.github.com/en/code-security/secret-scanning/introduction/about-secret-scanning)
- [Fortalecimento do GitHub Actions](https://docs.github.com/en/actions/reference/security/secure-use)
- Origem: EloNext, MIT.
