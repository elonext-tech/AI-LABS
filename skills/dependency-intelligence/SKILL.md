---
name: dependency-intelligence
description: "Use para decidir adicionar, atualizar ou remover uma dependência: necessidade real, origem e nome exato (typosquatting), licença da versão, manutenção e changelog, avisos de segurança (CVE, GHSA, OSV, npm audit, pip-audit), dependências transitivas, scripts de instalação, lockfile, SBOM e teste isolado. Não use para auditar versões e fim de suporte do stack inteiro (technology-update-audit)."
license: MIT
metadata:
  version: "5.0.0"
  specialty: "Pesquisa · dependências"
  department: "security"
  reviewed: "2026-12-13"
---
# Avaliação de dependências

## Ativação

Use antes de adicionar um pacote, ao atualizar uma versão, quando surgir um aviso de segurança ou para enxugar dependências.
Não use para revisar versões e suporte de todo o stack (`technology-update-audit`).

## Entrada

- Manifesto e lockfile (package.json e package-lock.json, requirements e hashes, build.gradle, go.mod).
- Necessidade que o pacote resolveria e alternativas (plataforma, código próprio).
- Gerenciador e registro já usados pelo projeto.

## Procedimento

1. Necessidade: a plataforma ou uma dependência existente já resolve? Algumas linhas próprias bastam?
2. Identidade: nome exato no registro oficial, repositório do mantenedor ligado ao pacote, cuidado com nomes parecidos.
3. Licença da versão escolhida (SPDX) compatível com o projeto.
4. Saúde: data da última versão estável, mantenedores, issues de segurança, changelog e mudanças incompatíveis.
5. Avisos: `npm audit`, `pip-audit` ou `osv-scanner` e GitHub Advisory Database para a versão exata e as transitivas.
6. Superfície: scripts de ciclo de vida executados na instalação, binários nativos, permissões, tamanho no bundle.
7. Teste isolado: instalação reproduzível pelo lockfile (`npm ci`) numa pasta descartável, build e testes dos consumidores.
8. Decida manter, atualizar, substituir ou evitar; registre origem, licença, riscos, resultado dos testes e rollback (lockfile anterior).

## Exemplo

```sh
npm view pacote version license repository.url engines dist.integrity
npm explain pacote          # quem depende dele
npm ci --ignore-scripts && npm test   # em pasta descartável
osv-scanner --lockfile=package-lock.json
```

## Erros e alternativas

- Hash ou integridade diverge: pare e verifique a origem; não force.
- Conflito de peer dependencies: escolha versões compatíveis; não use `--force`.
- Aviso sem correção: avalie se o código vulnerável é alcançável e mitigue; registre.

## Segurança

- Permissões: nada é instalado globalmente nem executado sem revisão; scripts de instalação desativados no teste.
- Dados privados: não envie a árvore privada a serviços externos sem autorização.
- Valide a entrada (nome, origem, integridade) e a saída (build e testes passando com o lockfile novo).
- Rollback: guarde o lockfile anterior; atualizações automáticas em massa não são aplicadas sem revisão.

## Aprovação

- [ ] Necessidade justificada e alternativas consideradas.
- [ ] Origem, licença e integridade confirmadas.
- [ ] Avisos verificados para a versão exata e transitivas.
- [ ] Teste isolado passou; diff do lockfile revisado.

## Colaboração

- `technology-update-audit` — quando a mudança envolver versão de runtime ou plataforma.

## Validação

- Reproduzível: `npm ci` (ou equivalente) em pasta limpa com o lockfile proposto.
- Sucesso: build e testes passam e o scanner não aponta aviso alcançável sem mitigação.
- Falha esperada: um pacote com nome parecido e repositório diferente é recusado.
- Limites: ausência de avisos conhecidos não garante segurança.

## Referências

- [npm audit](https://docs.npmjs.com/cli/commands/npm-audit/) · [npm explain](https://docs.npmjs.com/cli/commands/npm-explain/)
- [OSV-Scanner](https://google.github.io/osv-scanner/) · [pip-audit](https://pypi.org/project/pip-audit/)
- [GitHub Advisory Database](https://github.com/advisories) · [SPDX](https://spdx.org/licenses/)
- Origem: EloNext, MIT.
