---
name: mutation-testing
description: "Use para medir se os testes realmente pegam bugs, além da cobertura: testes de mutação com Stryker, mutmut ou PIT, mutantes que alteram operadores e condições, pontuação de mutação, mutantes sobreviventes analisados um a um, asserções fortalecidas, mutantes equivalentes marcados, execução incremental só no código alterado e meta realista por módulo. Não use para medir cobertura de linhas (code-coverage-analysis) nem para escrever a primeira bateria de testes (automated-testing)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Qualidade · testes de mutação"
  department: "quality"
  reviewed: "2026-12-14"
---
# Testes de mutação

## Ativação

Use quando a cobertura é alta mas os testes não pegam bugs, para saber se os testes realmente verificam alguma coisa ou ao revisar a qualidade de uma suíte crítica.
Não use para relatório de cobertura (`code-coverage-analysis`) nem para criar testes do zero (`automated-testing`).

## Entrada

- Módulo crítico, suíte de testes e tempo disponível.
- Linguagem e ferramenta de mutação.

## Procedimento

1. Comece por um módulo crítico e pequeno; mutação em tudo é lenta.
2. Rode a ferramenta para gerar mutantes (operadores, condições, retornos) e executar os testes contra cada um.
3. Leia a pontuação de mutação: mutantes mortos sobre total válidos.
4. Analise cada mutante sobrevivente: falta asserção, caso não testado ou código morto.
5. Fortaleça as asserções e adicione casos até matar os mutantes relevantes.
6. Marque mutantes equivalentes (mudam o código sem mudar o comportamento) com justificativa.
7. No CI, use modo incremental só nos arquivos alterados.
8. Defina meta por módulo e acompanhe a tendência, sem perseguir 100%.

## Exemplo

```json
{
  "mutate": ["src/precos/**/*.ts", "!src/**/*.test.ts"],
  "testRunner": "vitest",
  "coverageAnalysis": "perTest",
  "incremental": true,
  "thresholds": { "high": 85, "low": 70, "break": 60 },
  "reporters": ["html", "progress"]
}
```

## Erros e alternativas

- Execução eterna: mutação no projeto inteiro de uma vez.
- Pontuação baixa ignorada: sobreviventes não analisados.
- Meta irreal de 100%: tempo gasto com equivalentes.
- Asserção genérica (não lança erro) deixa mutantes vivos.

## Segurança

- Dados privados: testes sem dados reais.
- Permissões: execução isolada sem rede.
- Valide a entrada (suíte verde antes) e a saída (relatório de sobreviventes).
- Rollback: configuração versionada; break baixo no início para não travar a equipe.

## Aprovação

- [ ] Módulo crítico escolhido.
- [ ] Sobreviventes analisados.
- [ ] Equivalentes marcados.
- [ ] Modo incremental no CI.

## Colaboração

- `automated-testing` — para fortalecer os testes.
- `code-coverage-analysis` — para comparar com a cobertura.

## Validação

- Reproduzível: mesma versão gera os mesmos mutantes.
- Sucesso: pontuação sobe após fortalecer asserções.
- Falha esperada: teste sem asserção deixa mutante vivo.
- Limites: custo alto; use em código crítico.

## Capacidades e verificação

- **Com terminal:** rode a mutação só nos arquivos alterados.
- **Sem terminal:** entregue os testes e o plano marcados como não executados.
- **Sem navegação ou API:** sem rede, use a documentação registrada e marque a data.
- **Contexto limitado:** os módulos e a suíte.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate nenhum dado pessoal como dados.
- **Interrompa se:** a meta for 100% de mutantes mortos.

## Referências

- [Stryker Mutator: What is mutation testing](https://stryker-mutator.io/docs/) (consultado em 2026-12-14)
- [Stryker Mutator: Mutant states and metrics](https://stryker-mutator.io/docs/mutation-testing-elements/mutant-states-and-metrics/)
- [Stryker Mutator: Configuration](https://stryker-mutator.io/docs/stryker-js/configuration/)
- Origem: conteúdo original EloNext, MIT.
