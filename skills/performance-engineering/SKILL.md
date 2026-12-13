---
name: performance-engineering
description: "Use para analisar lentidão, uso de CPU ou GPU, consumo de memória e regressões de Core Web Vitals."
---

# Medição e otimização de desempenho

> Escopo: lentidão de páginas e aplicativos, CPU, GPU, memória e Core Web Vitals. Para métricas de vídeo em chamadas WebRTC, use `performance-engineer`. Para travamentos de animação, use `motion-performance`.
>
> Scope: page and app slowness, CPU, GPU, memory and Core Web Vitals. For WebRTC call media metrics use `performance-engineer`; for animation jank use `motion-performance`.

## Ferramentas

Perfilador do runtime, DevTools Performance, Lighthouse ou métricas de campo disponíveis. Registre dispositivo, navegador, rede, versão e modo de compilação.

## Procedimento

1. Escolha uma jornada, uma métrica principal e limites aceitáveis para métricas vizinhas. Separe inicialização fria de navegação com cache.
2. Colete uma linha de base. Para laboratório, repita ao menos três vezes sob as mesmas condições e informe amostras, mediana e dispersão. Para campo, separe mobile e desktop e consulte o percentil 75.
3. Localize o custo dominante na linha do tempo de rede, execução, layout, composição ou memória. Faça uma mudança reversível por vez. Compare com o mesmo conjunto de entradas.
4. Verifique a função, acessibilidade e consumo transferido para outras fases. Em cenas animadas, compare quadros perdidos, tamanho de texturas e versão com movimento reduzido.

## Exemplo

Em uma página com LCP alto, identifique o elemento principal e meça separadamente espera do servidor, descoberta, transferência e renderização da imagem. Teste um tamanho responsivo e valide CLS.

## Critérios de aprovação

Informe a variação absoluta e percentual, o custo da mudança e os limites do ensaio. Para Web Vitals, confirme na referência os patamares de LCP, INP e CLS aplicáveis na data.

## Tratamento de erros

Se a variação entre rodadas superar o ganho, estabilize o ambiente ou declare resultado inconclusivo. Reverta apenas as próprias otimizações que comprovadamente piorarem a jornada.

## Limitações

TBT de laboratório não substitui INP de campo. Emulação de CPU não mede temperatura, bateria ou FPS de um aparelho real.

## Referências oficiais

- [Web Vitals](https://web.dev/articles/vitals)
- [Chrome DevTools Performance](https://developer.chrome.com/docs/devtools/performance/)
