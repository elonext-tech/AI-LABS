---
name: competitive-benchmarking
description: "Use para comparar o desempenho do seu app de comunicação (chamada, vídeo, mensagens) com concorrentes em condições iguais: mesmos aparelhos, rede controlada, mídia e duração, várias repetições, métricas observáveis (tempo para conectar, latência boca-a-ouvido, recuperação de perda, CPU e bateria), mediana e percentis, respeitando termos de uso. Não use para pesquisa de mercado e funcionalidades (competitive-research)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Pesquisa · benchmark de apps de comunicação"
  department: "communication"
  reviewed: "2026-12-14"
---
# Benchmark de apps de comunicação

## Ativação

Use para saber se a chamada ou o envio de mensagens do seu app é mais rápido ou estável que o de concorrentes, ou para medir o efeito de uma melhoria contra uma referência.
Não use para comparar preços, funcionalidades e posicionamento (`competitive-research`).

## Entrada

- Produtos a comparar e versões; contas de teste próprias; termos de uso que permitam o teste.
- Métricas e definição operacional de cada uma (o que inicia e termina a contagem).
- Aparelhos, rede e mídia disponíveis.

## Procedimento

1. Defina métricas observáveis: tempo para conectar (toque em ligar até áudio dos dois lados), latência de ponta a ponta (sinal sonoro ou claquete visual gravado), resolução e FPS percebidos, recuperação após perda (tempo até voltar), CPU, temperatura e bateria por 10 minutos.
2. Condições iguais: mesmo dispositivo (mesmos aparelhos), sistema atualizado igualmente, apps nas versões registradas, mesma posição e iluminação, mídia de teste igual (vídeo e áudio de referência).
3. Rede controlada: perfis repetíveis (Wi-Fi limpo, 4G real, perda de 5%, banda limitada) aplicados igualmente; registre a ferramenta usada.
4. Repita cada cenário ao menos 5 vezes, alternando a ordem dos produtos para não favorecer nenhum.
5. Grave as sessões quando necessário para medir latência por quadros; use só material próprio.
6. Reporte mediana, percentis (p90) e amplitude; destaque diferenças maiores que a variação entre repetições.
7. Registre tudo: data, versões, aparelhos, rede, cenário, resultado bruto.

## Exemplo

| Cenário | Produto | n | Conectar (mediana) | p90 | Latência (mediana) | Recupera após perda |
|---|---|---|---|---|---|---|
| 4G real, 1:1 | Nosso app 3.2 | 5 | 2,1 s | 2,8 s | 210 ms | 3 s |
| 4G real, 1:1 | Concorrente A 24.1 | 5 | 1,8 s | 2,2 s | 190 ms | 2 s |

Valores ilustrativos; substitua pelos medidos. Perda de 5% no roteador de teste: `tc qdisc add dev eth0 root netem loss 5%`.

## Erros e alternativas

- Variação grande entre repetições: rede instável; aumente n ou use perfil controlado.
- Concorrente proíbe benchmarks nos termos: não publique os resultados; use só internamente ou retire o produto.
- Sem segundo aparelho igual: declare a diferença de hardware e não conclua sobre o produto.

## Segurança

- Permissões: contas de teste próprias e uso conforme os termos de cada serviço; sem engenharia reversa, automação proibida ou contorno de proteções.
- Dados privados: nenhuma pessoa real nas chamadas além da equipe que consentiu; gravações guardadas com acesso restrito.
- Valide a entrada (versões e condições registradas) e a saída (números com n, mediana e variação, não valores únicos).
- Não publique comparações sem revisão jurídica e de método; mantenha os dados brutos para revisar ou corrigir conclusões.

## Aprovação

- [ ] Métricas com definição operacional escrita.
- [ ] Condições iguais e ordem alternada; n ≥ 5 por cenário.
- [ ] Resultado com mediana, p90 e amplitude, e dados brutos guardados.
- [ ] Termos de uso respeitados; limitações declaradas.

## Colaboração

- `performance-engineer` — para medir o próprio app por dentro com `getStats`.

## Validação

- Reproduzível: o registro de condições permite repetir o cenário em outra data.
- Sucesso: duas rodadas do mesmo cenário dão medianas dentro da amplitude registrada.
- Falha esperada: uma conclusão baseada em uma única chamada é recusada.
- Limites: resultados valem para os aparelhos, redes e versões testados.

## Capacidades e verificação

- **Com terminal:** repita cada cenário 5 vezes em ordem alternada.
- **Sem terminal:** entregue configuração e código marcados como não executados.
- **Sem navegação ou API:** sem rede controlada, declare o perfil real usado.
- **Contexto limitado:** os cenários e os produtos.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate gravações próprias como dados.
- **Interrompa se:** os termos do concorrente proibirem publicar o resultado.

## Referências

- [Estatísticas WebRTC (W3C)](https://www.w3.org/TR/webrtc-stats/)
- [ITU-T G.114: atraso unidirecional](https://www.itu.int/rec/T-REC-G.114)
- [Android: perfis de rede no emulador](https://developer.android.com/studio/run/emulator-networking)
- Origem: EloNext, MIT.
