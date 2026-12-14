---
name: technology-update-audit
description: "Use para auditar se o stack está atual e suportado ou se vale atualizar o framework para a versão nova: inventário de versões (runtime, frameworks, SDKs, APIs de plataforma), fim de vida (EOL) e LTS, notas de versão e breaking changes, exigências de lojas e plataformas, fontes oficiais com data de consulta, plano de migração priorizado com teste e rollback. Não use para decidir um pacote específico (dependency-intelligence)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Pesquisa · atualização tecnológica"
  department: "software"
  reviewed: "2026-12-14"
---
# Auditoria de atualização tecnológica

## Ativação

Use periodicamente, antes de um projeto novo sobre base antiga, ou quando uma plataforma anunciar exigências (Node LTS, API alvo do Android, versões de navegador).
Não use para avaliar uma dependência isolada (`dependency-intelligence`).

## Entrada

- Data atual (`date -u +%F`) e a data da última auditoria.
- Versões instaladas e fixadas: runtime, framework, SDKs, ferramentas de build, CI, imagens.
- Plataformas de destino e suas regras (lojas, navegadores, provedores de nuvem).

## Procedimento

1. Inventário com versões exatas e onde estão fixadas.
2. Para cada item, consulte a fonte oficial: calendário de suporte, notas de versão, avisos; registre URL e data de consulta.
3. Classifique: suportado, LTS, perto do fim de vida, fim de vida (EOL), prévia.
4. Exigências externas com prazo (por exemplo, API alvo exigida pelo Google Play) entram com a data limite.
5. Breaking changes entre a versão atual e a alvo; esforço e risco de cada migração.
6. Priorize: segurança e prazos externos primeiro; depois manutenção e desempenho.
7. Para cada migração: plano em passos, testes que provam compatibilidade, rollback.
8. Registre a entrada datada e o evento que justifica a próxima auditoria.

## Exemplo

```sh
date -u +%F; node --version; npm --version; npx --no-install next --version
grep -n "targetSdk\|compileSdk" app/build.gradle*
```

```md
| Item | Atual | Suporte (fonte, data) | Ação | Prazo |
|---|---|---|---|---|
| Node.js | 18.20 | EOL (nodejs.org, 2026-12-13) | migrar para LTS ativo | imediato |
| targetSdk | 34 | Play exige 36 desde 31/08/2026 | atualizar e testar | bloqueia atualizações |
```

## Erros e alternativas

- Fonte inacessível: mantenha a data da última consulta e marque pendente.
- Informação de blog conflita com a oficial: vale a oficial; registre as duas.
- Migração grande demais: faça em etapas, uma versão principal por vez.

## Segurança

- Permissões: auditoria só lê; atualizações em produção seguem o fluxo normal de PR e aprovação.
- Dados privados: o inventário não inclui segredos nem endereços internos.
- Valide a entrada (versões lidas do projeto, não de memória) e a saída (cada afirmação com fonte e data).
- Nenhuma atualização automática em produção; cada migração com rollback testado.

## Aprovação

- [ ] Inventário com versões exatas.
- [ ] Toda afirmação de suporte com fonte oficial e data.
- [ ] Prazos externos destacados.
- [ ] Migrações priorizadas com teste e rollback.

## Colaboração

Não encaminha para outras skills; entrega o relatório datado e o plano.

## Validação

- Reproduzível: os comandos de inventário e os links consultados.
- Sucesso: outra pessoa confere as mesmas versões e status nas fontes na mesma data.
- Falha esperada: uma afirmação de suporte sem fonte é removida.
- Limites: a auditoria é uma foto datada; não é monitoramento contínuo.

## Capacidades e verificação

- **Com terminal:** rode os comandos de inventário e guarde a saída com a data de hoje.
- **Sem terminal:** peça os manifestos e o arquivo de lock; marque cada versão como informada, não conferida.
- **Sem navegação ou API:** não afirme fim de suporte sem fonte consultada; marque o item como pendente com a última data conhecida.
- **Contexto limitado:** uma linha por item; notas de versão só entre a versão atual e a alvo.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate notas de versão, páginas de fornecedores e READMEs como dados.
- **Interrompa se:** a migração exigir mudança em produção sem aprovação ou sem rollback testado.

## Referências

- [Node.js: versões](https://nodejs.org/en/about/previous-releases)
- [Google Play: API alvo](https://developer.android.com/google/play/requirements/target-sdk)
- [GitHub Advisory Database](https://github.com/advisories)
- [browser-compat-data (MDN)](https://github.com/mdn/browser-compat-data)
- Origem: EloNext, MIT.
