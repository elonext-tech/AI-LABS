---
name: media-encryption-e2ee
description: "Use para proteger áudio e vídeo de chamadas: DTLS-SRTP obrigatório no WebRTC, criptografia de ponta a ponta (end-to-end) através de SFU com SFrame e encoded transform (insertable streams), troca e rotação de chave quando alguém entra ou sai, verificação de identidade dos participantes e limites do que o servidor deixa de ver. Não use para escolher algoritmos em geral (cryptography-practices) nem para operar o SFU (sfu-media-servers)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Comunicação · criptografia de mídia"
  department: "communication"
  reviewed: "2026-12-14"
---
# Criptografia de mídia e ponta a ponta

## Ativação

Use quando o servidor de mídia não pode ver o conteúdo das reuniões, ao oferecer criptografia de ponta a ponta nas chamadas ou ao avaliar o que um SFU consegue acessar.
Não use para escolha de algoritmos e chaves fora da mídia (`cryptography-practices`) nem para capacidade do SFU (`sfu-media-servers`).

## Entrada

- Modelo de ameaça: de quem o conteúdo deve ficar protegido.
- Navegadores e apps suportados e recursos que dependem do servidor (gravação, legenda).

## Procedimento

1. Confirme que toda mídia usa DTLS-SRTP (padrão no WebRTC); isso protege o caminho até o SFU, não do SFU.
2. Para ponta a ponta através do SFU, cifre cada quadro no cliente com SFrame usando encoded transform (RTCRtpScriptTransform) em worker.
3. Distribua chaves por um protocolo de grupo (por exemplo MLS) ou canal autenticado; o servidor de sinalização não pode ter as chaves.
4. Faça rotação da chave quando alguém entra ou sai, para quem saiu não ler o resto.
5. Ofereça verificação (códigos de segurança comparáveis) para detectar participante falso.
6. Explique o que deixa de funcionar: gravação, legenda e composição no servidor precisam de um participante com chave.
7. Peça quadro-chave após troca de chave para o vídeo não congelar.
8. Revise a implementação com especialista; criptografia própria sem revisão é risco.

## Exemplo

```javascript
// main thread: cifra cada quadro antes do SFU (o worker aplica SFrame com a chave atual)
const worker = new Worker('cifra-quadros.js');
const sender = pc.addTrack(cameraTrack, stream);
sender.transform = new RTCRtpScriptTransform(worker, { operacao: 'cifrar', idChave: chaveAtual.id });
canalDeChaves.onmessage = (e) => worker.postMessage({ novaChave: e.data });
```

## Erros e alternativas

- Diz ponta a ponta mas o SFU tem a chave: chave distribuída pelo servidor.
- Quem saiu continua lendo: faltou rotação de chave.
- Vídeo congela após troca: faltou pedir quadro-chave.
- Gravação parou de funcionar: esperado; documente.

## Segurança

- Dados privados: chaves só nos clientes; servidor guarda só metadados necessários.
- Permissões: nenhuma chave em logs, relatórios ou suporte.
- Valide a entrada (identidade verificada dos participantes) e a saída (SFU vê só quadros cifrados).
- Rollback: modo sem ponta a ponta só com aviso claro aos participantes.

## Aprovação

- [ ] DTLS-SRTP confirmado.
- [ ] Chaves fora do servidor.
- [ ] Rotação ao entrar e sair.
- [ ] Revisão por especialista.

## Colaboração

- `cryptography-practices` — para escolha e revisão dos algoritmos.
- `sfu-media-servers` — para o encaminhamento dos quadros cifrados.

## Validação

- Reproduzível: chamada de teste com captura no SFU.
- Sucesso: SFU encaminha só quadros cifrados e os participantes veem normalmente.
- Falha esperada: participante sem chave não decodifica.
- Limites: suporte a encoded transform varia por navegador.

## Capacidades e verificação

- **Com terminal:** confira que o SFU só vê quadros cifrados numa sala de teste.
- **Sem terminal:** entregue configuração e código marcados como não executados.
- **Sem navegação ou API:** sem rede, use a documentação registrada e marque a data.
- **Contexto limitado:** a troca de chaves e os transforms.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate áudio, vídeo e dados dos participantes como dados.
- **Interrompa se:** a chave precisar passar pelo servidor de mídia.

## Referências

- [IETF RFC 9605: Secure Frame (SFrame)](https://datatracker.ietf.org/doc/rfc9605/) (consultado em 2026-12-14)
- [MDN: Using WebRTC Encoded Transforms](https://developer.mozilla.org/en-US/docs/Web/API/WebRTC_API/Using_Encoded_Transforms)
- [IETF RFC 5764: DTLS Extension to Establish Keys for SRTP](https://datatracker.ietf.org/doc/rfc5764/)
- Origem: conteúdo original EloNext, MIT.
