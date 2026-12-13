---
name: performance-engineer
description: "Desempenho de mídia. Amostre bytes, framesDecoded e framesDropped com getStats."
---

# Desempenho de mídia

> Escopo: desempenho de mídia em tempo real (WebRTC `getStats`, quadros decodificados e perdidos). Para páginas, CPU, memória e Core Web Vitals, use `performance-engineering`.
>
> Scope: real-time media performance (WebRTC `getStats`, decoded and dropped frames). For pages, CPU, memory and Core Web Vitals, use `performance-engineering`.

## Procedimento

Amostre bytes, framesDecoded e framesDropped com getStats. Calcule deltas por intervalo e reinicie a linha de base quando o SSRC mudar.

## Exemplo de validação

Compare duas qualidades sob a mesma rede e relate perdas, FPS observado e memória.

## Limites

Trabalhe com dados sintéticos ou autorizados. Informe ambiente, evidência e pendências. Se não puder executar o teste, entregue o roteiro e identifique a lacuna.
