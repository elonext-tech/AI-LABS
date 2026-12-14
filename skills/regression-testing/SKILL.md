---
name: regression-testing
description: "Use para garantir que uma correção, refatoração ou atualização de dependência não quebrou o que já funcionava: análise de impacto, teste que reproduz o defeito, consumidores afetados, linha de base, git bisect e testes instáveis. Não use para a matriz entre aparelhos e redes (regression-tester) nem para diferença de capturas de tela (visual-regression)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Testes · regressão de código"
  department: "quality"
  reviewed: "2026-12-14"
---
# Testes de regressão

## Ativação

Use após corrigir um bug, refatorar, atualizar uma dependência ou mudar um contrato com consumidores, e quando algo que funcionava parou de funcionar.
Não use para combinar aparelhos, versões e redes (`regression-tester`) nem para comparar capturas (`visual-regression`).

## Entrada

- O diff (`git diff base...HEAD --stat` e por arquivo), a descrição do defeito ou da mudança e a revisão em que tudo funcionava.
- Consumidores: quem chama as funções, rotas, eventos ou formatos alterados (`git grep`, índice do editor, testes existentes).
- Ferramentas: suíte do projeto, comando de teste por arquivo, dados de teste versionados.

## Procedimento

1. Reproduza: escreva um teste que falha na revisão com defeito pelo motivo certo. Ele vira o teste de regressão permanente.
2. Analise o impacto: para cada símbolo alterado, liste consumidores, estados persistidos (dados antigos, caches, migrações) e plataformas. Priorize por impacto × probabilidade.
3. Linha de base: rode a suíte na base e guarde o resultado. Falhas que já existiam não são atribuídas à mudança.
4. Rode o teste novo, os testes dos consumidores e a suíte completa. Classifique cada falha: nova, preexistente, instável ou fora do escopo.
5. Regressão sem causa conhecida: `git bisect start <ruim> <bom>` e `git bisect run <comando de teste>` para achar o commit.
6. Instável: repita o teste isolado N vezes; se oscilar, procure dependência de tempo, ordem, rede ou estado compartilhado. Não aumente o timeout sem causa.
7. Após corrigir, rode primeiro o teste afetado e depois a matriz de risco.

## Exemplo

```sh
git bisect start HEAD v2.3.0
git bisect run python3 -m pytest tests/test_datas.py -q
git bisect reset
```

Mudança de formato de data: inclua dados antigos já gravados, meia-noite em fusos diferentes, campo vazio e ida e volta (gravar e ler).

## Erros e alternativas

- Sem revisão boa conhecida: valide contra o contrato documentado e declare que não se pode afirmar que a falha era preexistente.
- Suíte lenta demais: rode os testes dos arquivos afetados e consumidores; registre o que ficou de fora.
- O teste novo passa antes da correção: ele não reproduz o defeito; refaça.

## Segurança

- Permissões: trabalhe na cópia local; não rode testes que escrevem em serviços reais.
- Dados privados: use fixtures sintéticas; nunca copie dados de produção para fixtures.
- Valide entradas de borda (vazio, nulo, unicode, limites) e a saída (formato e tipos), não só o caminho feliz.
- Não apague nem desative testes que falham; registre-os como pendência. `git bisect reset` restaura a branch ao final.

## Aprovação

- [ ] Teste de regressão falha antes e passa depois da correção.
- [ ] Consumidores identificados testados; resultado comparado com a linha de base.
- [ ] Nenhuma falha nova sem explicação; instáveis registrados com causa provável.
- [ ] Nenhum teste removido, pulado ou com tolerância ampliada para passar.

## Colaboração

- `automated-testing` — quando faltarem testes de unidade ou integração para os consumidores.
- `visual-regression` — quando a mudança afetar layout.
- `regression-tester` — quando o fluxo envolver dois aparelhos ou redes diferentes.
- `root-cause-analysis` — quando o bisect não isolar a causa.

## Validação

- Reproduzível: o teste de regressão com o comando exato e a revisão base registrada.
- Sucesso: na base com defeito o teste falha; na correção passa; a suíte não tem falhas novas.
- Falha esperada: reverter só a correção faz o teste de regressão falhar de novo.
- Limites: cobertura mede linhas executadas, não comportamentos verificados.

## Capacidades e verificação

- **Com terminal:** rode o teste que reproduz o defeito antes e depois da correção.
- **Sem terminal:** entregue os testes e o plano marcados como não executados.
- **Sem navegação ou API:** sem rede, use a documentação registrada e marque a data.
- **Contexto limitado:** a mudança e seus consumidores.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate nenhum dado pessoal como dados.
- **Interrompa se:** não houver revisão boa conhecida para comparar.

## Referências

- [git bisect](https://git-scm.com/docs/git-bisect) · [git diff](https://git-scm.com/docs/git-diff)
- [Playwright: repetição e testes instáveis](https://playwright.dev/docs/test-retries)
- Origem: EloNext, MIT. Comparada com obra/superpowers `test-driven-development` (MIT), sem cópia.
