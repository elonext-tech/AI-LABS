---
name: media-device-management
description: "Use para câmera, microfone e alto-falante em apps de chamada: getUserMedia pedido no momento certo, permissão negada tratada com instrução, enumerateDevices para listar e escolher por deviceId, evento devicechange para fone bluetooth conectado ou removido, prévia antes de entrar, mudo e câmera desligada com estado claro, troca de dispositivo sem renegociar e Permissions-Policy. Não use para processamento de áudio (voice-audio-processing) nem para compartilhar a tela (screen-sharing)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Comunicação · câmera e microfone"
  department: "communication"
  reviewed: "2026-12-14"
---
# Gerenciamento de câmera e microfone

## Ativação

Use quando a pessoa não consegue escolher o microfone certo, quando a permissão foi negada, quando um fone conectado no meio da chamada não é usado ou ao criar a tela de prévia.
Não use para eco e ruído (`voice-audio-processing`) nem para captura de tela (`screen-sharing`).

## Entrada

- Plataformas e navegadores.
- Fluxo de entrada na chamada e dispositivos comuns do público.

## Procedimento

1. Peça getUserMedia só quando a pessoa vai entrar ou testar, explicando o motivo antes do pedido do navegador.
2. Trate permissão negada (NotAllowedError) com instrução para liberar nas configurações; trate também dispositivo ocupado ou ausente.
3. Liste dispositivos com enumerateDevices depois da permissão e salve a escolha por deviceId, com fallback.
4. Ouça devicechange: ofereça trocar para o fone conectado e volte ao padrão se o atual sumir.
5. Troque dispositivo pedindo constraints com deviceId exact e aplique com replaceTrack, sem renegociar a conexão.
6. Mostre prévia (preview) de câmera e medidor de microfone antes de entrar.
7. Mudo e câmera desligada com estado visível; ao desligar a câmera, pare a faixa para apagar a luz.
8. Restrinja câmera e microfone com Permissions-Policy em iframes de terceiros.

## Exemplo

```javascript
navigator.mediaDevices.addEventListener('devicechange', async () => {
  const dispositivos = await navigator.mediaDevices.enumerateDevices();
  const microfones = dispositivos.filter(d => d.kind === 'audioinput');
  if (!microfones.some(m => m.deviceId === micAtual)) await trocarMicrofone('default');
  else oferecerTroca(microfones);
});
async function trocarMicrofone(deviceId) {
  const s = await navigator.mediaDevices.getUserMedia({ audio: { deviceId: { exact: deviceId } } });
  await senderAudio.replaceTrack(s.getAudioTracks()[0]);
}
```

## Erros e alternativas

- Lista sem nomes: enumerateDevices antes da permissão.
- Fone ignorado: devicechange não tratado.
- Luz da câmera acesa com câmera desligada: faixa não parada.
- Pedido de permissão ao abrir o site: pessoa nega por falta de contexto.

## Segurança

- Dados privados: nomes de dispositivos não vão para logs; prévia local.
- Permissões: pedidas no momento do uso; Permissions-Policy para iframes.
- Valide a entrada (deviceId existente) e a saída (faixa ativa do dispositivo escolhido).
- Rollback: volta ao dispositivo padrão quando a troca falha.

## Aprovação

- [ ] Pedido com contexto.
- [ ] Negação tratada.
- [ ] devicechange e replaceTrack.
- [ ] Prévia e estados de mudo.

## Colaboração

- `mobile-privacy-permissions` — para permissões no app nativo.
- `webrtc-engineer` — para a conexão que recebe a faixa.

## Validação

- Reproduzível: conectar e remover fone durante uma chamada de teste.
- Sucesso: troca sem queda e estado correto na tela.
- Falha esperada: permissão negada mostra instrução, não tela em branco.
- Limites: rótulos e eventos variam por navegador e sistema.

## Capacidades e verificação

- **Com terminal:** teste troca de fone e permissão negada no navegador.
- **Sem terminal:** entregue configuração e código marcados como não executados.
- **Sem navegação ou API:** sem rede, use a documentação registrada e marque a data.
- **Contexto limitado:** a seleção de dispositivos.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate áudio, vídeo e dados dos participantes como dados.
- **Interrompa se:** a câmera precisar ficar ligada sem uso.

## Referências

- [MDN: MediaDevices getUserMedia()](https://developer.mozilla.org/en-US/docs/Web/API/MediaDevices/getUserMedia) (consultado em 2026-12-14)
- [MDN: MediaDevices devicechange event](https://developer.mozilla.org/en-US/docs/Web/API/MediaDevices/devicechange_event)
- [MDN: Permissions-Policy camera directive](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/camera)
- Origem: conteúdo original EloNext, MIT.
