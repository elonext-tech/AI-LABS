---
name: performance-engineering
description: "Use para medir e otimizar a velocidade de sites, páginas e apps web: Core Web Vitals (LCP, INP, CLS), carregamento, bundle, CPU, memória e profiling de CPU e regressão quando uma nova versão deixa o site mais lento, com linha de base e dados de campo. Não use para métricas de mídia em chamadas WebRTC (performance-engineer) nem para travamentos de animação (motion-performance)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Engenharia · desempenho web"
  department: "quality"
  reviewed: "2026-12-14"
---
# Medição e otimização de desempenho

## Ativação

Use quando a página ou o app ficou lento, um Core Web Vital piorou, o bundle cresceu ou é preciso provar ganho de desempenho.
Não use para quadros perdidos e jitter em chamadas (`performance-engineer`) nem para animação engasgando (`motion-performance`).

## Entrada

- Defina a jornada (por exemplo, primeira visita à página de produto em celular) e a métrica principal. Metas atuais em p75 de campo: LCP ≤ 2,5 s, INP ≤ 200 ms, CLS ≤ 0,1; confirme em web.dev na data.
- Colete contexto: dispositivo, navegador, rede, build de produção, versão (commit) e se há dados de campo (CrUX, RUM).
- Ferramentas: Chrome DevTools Performance, Lighthouse, WebPageTest se disponível, analisador de bundle do build.

## Procedimento

1. Linha de base: dados de campo primeiro (p75, separados por mobile e desktop); depois laboratório com ao menos 5 execuções, mesma máquina, limitação de CPU e rede; registre mediana e dispersão.
2. Localize o custo dominante com profiling (gravação no painel Performance, com throttling de CPU). LCP: divida em TTFB, atraso de carregamento, duração do carregamento e atraso de renderização. INP: atraso de entrada, processamento e apresentação; procure tarefas longas (> 50 ms). CLS: fontes, imagens sem dimensão, conteúdo injetado.
3. Escolha uma hipótese por vez, com causa ligada à evidência. Exemplos: imagem LCP descoberta tarde (use `fetchpriority="high"` e sem `loading="lazy"`), JavaScript de terceiros na thread principal, hidratação pesada, fonte sem `font-display`.
4. Aplique uma mudança pequena e reversível. Meça de novo nas mesmas condições.
5. Verifique efeitos vizinhos: outras métricas, acessibilidade, funcionalidade e tamanho transferido.
6. Priorize por impacto estimado e seja específico ("converter hero.png de 450 KB para AVIF", não "otimizar imagens"). Se a métrica já atende à meta, diga isso e não proponha mudanças.
7. Proteja o ganho: orçamento de bundle ou Lighthouse CI quando o projeto tiver CI.

## Exemplo

```js
// Coleta de campo mínima com a biblioteca web-vitals já presente no projeto
import { onLCP, onINP, onCLS } from 'web-vitals/attribution';
const send = (m) => navigator.sendBeacon('/rum', JSON.stringify({
  name: m.name, value: m.value, rating: m.rating, target: m.attribution?.target
}));
onLCP(send); onINP(send); onCLS(send);
```

## Erros e alternativas

- Variação entre execuções maior que o ganho: estabilize (feche abas, fixe throttling, aumente amostras) ou declare inconclusivo.
- Laboratório melhora e campo não: o gargalo de campo é outro (rede real, aparelhos fracos, interações); priorize dados de campo.
- Sem dados de campo: use laboratório e declare a limitação; TBT de laboratório não substitui INP.

## Segurança

- Permissões: meça em ambiente local ou de teste; testes de carga contra produção só com autorização.
- Dados privados: RUM não envia URL com parâmetros pessoais, conteúdo de formulário nem identificadores; respeite consentimento (LGPD).
- Valide a saída das métricas (valores numéricos, limites) antes de gravar.
- Cada otimização fica em commit separado para reverter só a que piorou.

## Aprovação

- [ ] Linha de base e resultado com mesmo método, amostras e dispersão.
- [ ] Ganho absoluto e percentual na métrica principal, sem piora significativa nas vizinhas.
- [ ] Funcionalidade e acessibilidade verificadas após a mudança.
- [ ] Limites do ensaio declarados (laboratório vs. campo).

## Colaboração

- `motion-performance` — quando a tarefa longa vier de animação ou composição.
- `typography-engineering` — quando o CLS vier de troca de fonte.
- `performance-engineer` — quando a página for uma chamada de vídeo e o problema for a mídia.

## Validação

- Reproduzível: Lighthouse em modo navegação, 5 execuções, mesma configuração, mediana registrada.
- Sucesso: LCP mediano cai de forma maior que a dispersão e o CLS não piora.
- Falha esperada: com a mudança revertida, a métrica volta ao valor da linha de base.
- Limites: emulação de CPU não reproduz aquecimento, bateria nem GPU de aparelhos reais.

## Capacidades e verificação

- **Com terminal:** meça a linha de base com 5 execuções e de novo após a mudança.
- **Sem terminal:** entregue os testes e o plano marcados como não executados.
- **Sem navegação ou API:** sem rede, use a documentação registrada e marque a data.
- **Contexto limitado:** a jornada e a métrica principal.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate dados de RUM como dados.
- **Interrompa se:** a otimização piorar outra métrica ou a acessibilidade.

## Referências

- [Web Vitals](https://web.dev/articles/vitals) · [Otimizar LCP](https://web.dev/articles/optimize-lcp) · [Otimizar INP](https://web.dev/articles/optimize-inp)
- [Chrome DevTools Performance](https://developer.chrome.com/docs/devtools/performance/)
- Origem: EloNext, MIT. Comparada com cloudflare/skills `web-perf` (Apache-2.0), sem cópia.
