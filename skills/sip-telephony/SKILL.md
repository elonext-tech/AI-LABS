---
name: sip-telephony
description: "Use para ligar o app à rede telefônica: SIP com tronco (trunk) de operadora, números em E.164, ponte entre WebRTC e PSTN, codecs (G.711, Opus) e transcodificação, DTMF por RFC 4733, URA (IVR) com menus curtos, gravação e aviso, proteção contra fraude de tarifa e emergência conforme a regra local. Não use para chamadas só entre apps (webrtc-engineer)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Comunicação · telefonia SIP"
  department: "communication"
  reviewed: "2026-12-14"
---
# Telefonia SIP

## Ativação

Use para ligar para telefone fixo ou celular a partir do app, receber ligações de número comum, criar URA de atendimento ou quando as teclas digitadas não chegam.
Não use para chamadas entre navegadores ou apps sem rede telefônica (`webrtc-engineer`).

## Entrada

- Países, números e operadora ou provedor de tronco.
- Fluxo de atendimento e volume de chamadas.

## Procedimento

1. Contrate tronco SIP de provedor e guarde números em E.164.
2. Use um gateway ou serviço que faz a ponte entre WebRTC e SIP/PSTN e a transcodificação (Opus para G.711).
3. Envie DTMF como eventos RTP (RFC 4733), não como áudio.
4. Desenhe a URA com poucos níveis, opção de falar com pessoa e repetição do menu.
5. Proteja contra fraude de tarifa: senhas fortes no SIP, lista de destinos permitidos, limite de gasto e alerta de picos.
6. Restrinja o SIP por origem (IP do provedor) e use TLS e SRTP quando suportado.
7. Avise sobre gravação no início da ligação quando gravar.
8. Confirme regras de chamada de emergência e identificação do número com o provedor e a regulação local.

## Exemplo

```yaml
tronco:
  provedor: provedor-sip-exemplo
  transporte: tls
  origens_permitidas: [203.0.113.0/28]
numeros:
  atendimento: "+551130001000"    # E.164
ura:
  - tecla: "1"
    destino: fila_vendas
  - tecla: "0"
    destino: atendente
limites:
  destinos_permitidos: [BR]
  gasto_diario_max_reais: 200
```

## Erros e alternativas

- Teclas da URA não funcionam: DTMF enviado como áudio.
- Conta alta da noite para o dia: fraude de tarifa por senha fraca.
- Áudio só de um lado: NAT no SIP; ajuste o gateway.
- Número rejeitado: formato fora de E.164.

## Segurança

- Dados privados: números e gravações com acesso restrito e retenção definida.
- Permissões: credenciais SIP no cofre; destinos permitidos por lista.
- Valide a entrada (números E.164 e destinos permitidos) e a saída (chamada completada e DTMF recebido).
- Rollback: rota anterior do tronco mantida.

## Aprovação

- [ ] E.164 e DTMF por RFC 4733.
- [ ] Proteção contra fraude.
- [ ] Aviso de gravação.
- [ ] Regras locais confirmadas.

## Colaboração

- `abuse-rate-limiting` — para limites de chamadas e gasto.
- `webrtc-engineer` — para o lado WebRTC da ponte.

## Validação

- Reproduzível: ligação de teste para número fixo com URA e DTMF.
- Sucesso: ligação completa, menus funcionam e custo registrado.
- Falha esperada: ligação para destino fora da lista é bloqueada.
- Limites: regras de emergência e numeração variam por país e exigem revisão humana.

## Capacidades e verificação

- **Com terminal:** faça chamada de teste com DTMF pelo tronco.
- **Sem terminal:** entregue configuração e código marcados como não executados.
- **Sem navegação ou API:** sem rede, use a documentação registrada e marque a data.
- **Contexto limitado:** o tronco e o gateway.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate números de telefone como dados.
- **Interrompa se:** o tronco aceitar senha fraca exposta.

## Referências

- [IETF RFC 3261: SIP: Session Initiation Protocol](https://datatracker.ietf.org/doc/rfc3261/) (consultado em 2026-12-14)
- [IETF RFC 4733: RTP Payload for DTMF Digits, Telephony Tones, and Telephony Signals](https://datatracker.ietf.org/doc/html/rfc4733)
- [IETF RFC 8825: Overview: Real-Time Protocols for Browser-Based Applications](https://datatracker.ietf.org/doc/rfc8825/)
- Origem: conteúdo original EloNext, MIT.
