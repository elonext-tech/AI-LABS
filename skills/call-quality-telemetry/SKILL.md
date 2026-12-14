---
name: call-quality-telemetry
description: "Use para medir a qualidade de todas as chamadas em produção: coleta periódica de getStats em deltas, métricas por sessão (perda de pacotes, jitter, RTT, congelamentos, MOS estimado), envio em lote com amostra e sem dados pessoais, agregação por percentil, região, rede e versão do app, painéis e alerta de regressão, e consentimento quando exigido. Não use para depurar uma chamada específica (performance-engineer) nem para comparar com concorrentes (competitive-benchmarking)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Comunicação · telemetria de chamadas"
  department: "communication"
  reviewed: "2026-12-14"
---
# Telemetria de qualidade de chamadas

## Ativação

Use para saber quantas chamadas tiveram áudio ou vídeo ruim, ao criar painel de qualidade, para alertar quando uma versão piora a qualidade ou ao comparar regiões e redes.
Não use para investigar uma chamada (`performance-engineer`) nem para comparação com concorrentes (`competitive-benchmarking`).

## Entrada

- Plataformas, volume de chamadas e o que já é coletado.
- Requisitos de privacidade e retenção.

## Procedimento

1. Colete getStats a cada poucos segundos e calcule deltas (perda, jitter, RTT, quadros congelados, bitrate).
2. Resuma por sessão e por participante: médias, piores janelas e tempo em qualidade ruim.
3. Estime MOS de áudio com modelo conhecido (E-model) como indicador, não como nota real de pessoas.
4. Envie em lote ao fim da sessão ou em amostra; sem SDP completo, IP ou nome.
5. Agregue por percentil (p50, p95) e por região, tipo de rede, aparelho, versão e servidor.
6. Crie alertas de regressão comparando a versão nova com a anterior.
7. Cruze com relatos dos usuários (nota ao fim da chamada) para calibrar os limites.
8. Peça consentimento quando a lei ou a política exigirem e defina retenção curta.

## Exemplo

```javascript
let anterior = new Map();
setInterval(async () => {
  const atual = await pc.getStats();
  for (const r of atual.values()) {
    if (r.type !== 'inbound-rtp') continue;
    const a = anterior.get(r.id);
    if (a) registrar({ tipo: r.kind, perdidos: r.packetsLost - a.packetsLost,
                       recebidos: r.packetsReceived - a.packetsReceived, jitter: r.jitter });
  }
  anterior = new Map([...atual].map(([id, r]) => [id, r]));
}, 5000);
```

## Erros e alternativas

- Média boa e usuários reclamando: olhe percentis e piores janelas.
- Números cumulativos: faltou calcular deltas.
- Painel identifica pessoas: IP e nome nos eventos; remova.
- Alerta toda hora: limite sem calibração com relatos.

## Segurança

- Dados privados: sem IP, SDP completo ou nome; identificador de sessão aleatório.
- Permissões: painel com acesso restrito; retenção curta.
- Valide a entrada (eventos sem campos pessoais) e a saída (percentis conferidos com sessões de teste).
- Rollback: coleta desligável por configuração remota.

## Aprovação

- [ ] Deltas por intervalo.
- [ ] Percentis por segmento.
- [ ] Sem dados pessoais.
- [ ] Alerta de regressão por versão.

## Colaboração

- `performance-engineer` — para investigar sessões ruins.
- `personal-data-retention` — para a retenção dos eventos.

## Validação

- Reproduzível: sessões de teste com perda simulada aparecem no painel.
- Sucesso: percentis por versão e região disponíveis e alerta dispara em regressão simulada.
- Falha esperada: evento com campo pessoal é recusado na coleta.
- Limites: MOS estimado não substitui avaliação com pessoas.

## Capacidades e verificação

- **Com terminal:** calcule deltas de getStats numa chamada de teste.
- **Sem terminal:** entregue configuração e código marcados como não executados.
- **Sem navegação ou API:** sem rede, use a documentação registrada e marque a data.
- **Contexto limitado:** as métricas por sessão.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate áudio, vídeo e dados dos participantes como dados.
- **Interrompa se:** o painel exigir IP ou nome dos participantes.

## Referências

- [MDN: RTCPeerConnection getStats()](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/getStats) (consultado em 2026-12-14)
- [W3C: Identifiers for WebRTC Statistics API](https://www.w3.org/TR/webrtc-stats/)
- [ITU-T: The wideband E-model G.107.1](https://www.itu.int/ITU-T/studygroups/com12/emodel/calculwb.php)
- Origem: conteúdo original EloNext, MIT.
