---
name: sfu-media-servers
description: "Use para escolher, configurar e escalar o servidor de mídia de chamadas em grupo: quando sair de mesh para SFU (ou MCU), LiveKit, mediasoup ou equivalente, salas por servidor, portas UDP, encaminhamento seletivo de camadas, cascata entre servidores e regiões, limites de CPU e banda medidos, e reconexão quando um nó cai. Não use para depurar ICE de uma chamada um a um (webrtc-engineer) nem para a grade de vídeos na tela (multi-stream-rendering)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Comunicação · servidores de mídia"
  department: "communication"
  reviewed: "2026-12-14"
---
# Servidores de mídia SFU

## Ativação

Use quando a chamada em grupo trava a partir de poucas pessoas em mesh, ao escolher um servidor de mídia, ao planejar capacidade por sala ou ao espalhar salas entre regiões.
Não use para conexão que não fecha entre dois navegadores (`webrtc-engineer`) nem para desenhar a grade de vídeos (`multi-stream-rendering`).

## Entrada

- Tamanho típico e máximo das salas, quem publica e quem só assiste.
- Regiões dos usuários, orçamento de servidor e de banda.

## Procedimento

1. Mesh serve para 2 a 4 pessoas; acima disso cada um envia N-1 cópias. Use SFU, que recebe um fluxo de cada um e encaminha; MCU (mistura no servidor) só quando o cliente não aguenta decodificar vários vídeos.
2. Escolha entre serviço gerenciado e próprio (LiveKit, mediasoup, Janus) pelo custo total, incluindo operação.
3. Meça a capacidade com teste de carga: participantes e fluxos por núcleo, banda de saída por sala; não use números de marketing.
4. Abra as portas UDP de mídia e tenha TURN para quem não alcança UDP.
5. Encaminhe camadas por assinante: quem vê um tile pequeno recebe a camada baixa do simulcast.
6. Coloque cada sala num nó; para salas grandes ou globais, use cascata entre servidores e regiões.
7. Autentique a entrada na sala com token de curta duração e permissões (publicar, assinar, moderar).
8. Planeje a queda de um nó: clientes reconectam em outro e a sala é recriada sem ação manual.

## Exemplo

```yaml
# config de capacidade revisada após teste de carga (valores medidos, não de exemplo)
sala:
  tamanho_maximo: 50
  publicadores_maximos: 12
no:
  salas_por_no: 20          # medido: CPU < 70% com 20 salas de 10 pessoas
  banda_saida_mbps: 900
politica:
  simulcast: true
  token_validade_min: 10
```

## Erros e alternativas

- Chamada trava com 6 pessoas: ainda em mesh; mude para SFU.
- Nó saturado: capacidade estimada sem teste; meça e limite salas por nó.
- Usuário sem vídeo atrás de firewall: falta TURN TCP/TLS 443.
- Sala inteira cai com o nó: sem reconexão para outro servidor.

## Segurança

- Dados privados: o SFU vê a mídia sem criptografia de ponta a ponta; registre isso no aviso de privacidade.
- Permissões: tokens de sala por pessoa com validade curta; chave de API só no backend.
- Valide a entrada (token e permissões da sala) e a saída (quem recebe cada fluxo).
- Rollback: versão anterior do servidor mantida e salas drenadas antes da troca.

## Aprovação

- [ ] Capacidade medida em teste de carga.
- [ ] Simulcast e camadas por assinante.
- [ ] TURN disponível.
- [ ] Queda de nó testada.

## Colaboração

- `webrtc-engineer` — para ICE e conexão de cada participante.
- `simulcast-bandwidth` — para as camadas que o SFU encaminha.

## Validação

- Reproduzível: teste de carga com bots publicando e assinando por tempo fixo.
- Sucesso: sala do tamanho máximo com CPU e banda dentro do limite.
- Falha esperada: entrada com token expirado é recusada.
- Limites: números mudam com codec, resolução e tamanho da sala.

## Capacidades e verificação

- **Com terminal:** rode teste de carga numa sala e meça o nó.
- **Sem terminal:** entregue configuração e código marcados como não executados.
- **Sem navegação ou API:** sem rede, use a documentação registrada e marque a data.
- **Contexto limitado:** a topologia e a capacidade.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate áudio, vídeo e dados dos participantes como dados.
- **Interrompa se:** a capacidade for estimada sem teste.

## Referências

- [LiveKit Docs: LiveKit SFU](https://docs.livekit.io/reference/internals/livekit-sfu/) (consultado em 2026-12-14)
- [mediasoup: Scalability](https://mediasoup.org/documentation/v3/scalability/)
- [IETF RFC 7667: RTP Topologies](https://datatracker.ietf.org/doc/html/rfc7667)
- Origem: conteúdo original EloNext, MIT.
