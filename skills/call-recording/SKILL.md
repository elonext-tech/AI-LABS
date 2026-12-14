---
name: call-recording
description: "Use para gravar reuniões e chamadas: gravação no servidor (composição da sala ou faixa separada por participante), consentimento e aviso visível e sonoro, quem pode iniciar e parar, armazenamento com criptografia e acesso restrito, retenção e exclusão, processamento após a chamada e download auditado. Não use para transcrição e legendas (live-captions-transcription) nem para o armazenamento de objetos em geral (object-storage)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Comunicação · gravação de chamadas"
  department: "communication"
  reviewed: "2026-12-14"
---
# Gravação de chamadas

## Ativação

Use ao oferecer gravação de reuniões, quando a lei ou o cliente exige aviso de gravação, ao decidir entre composição e faixas separadas ou ao definir quanto tempo guardar.
Não use para legendas e atas (`live-captions-transcription`) nem para buckets e URLs em geral (`object-storage`).

## Entrada

- Quem grava, para quê e por quanto tempo.
- Regras legais e contratuais de consentimento (com revisão jurídica).

## Procedimento

1. Defina finalidade, quem pode iniciar e parar e quem pode assistir depois.
2. Avise todos antes e durante: aviso na tela e, em telefone, aviso sonoro; registre o consentimento quando exigido.
3. Grave no servidor (egress do SFU) para não depender do aparelho de quem grava.
4. Escolha composição (um vídeo pronto para assistir) ou faixa separada (edição e transcrição melhores).
5. Armazene com criptografia, acesso por permissão e links temporários.
6. Defina retenção e exclusão automática; exclusão a pedido conforme a política.
7. Registre quem iniciou, parou, assistiu e baixou.
8. Teste falhas: servidor de gravação caindo não pode derrubar a chamada.

## Exemplo

```json
{
  "gravacao": {
    "tipo": "composicao",
    "aviso": "Esta reunião está sendo gravada",
    "quem_pode_iniciar": ["anfitriao"],
    "retencao_dias": 30,
    "acesso": "participantes_convidados",
    "link_temporario_min": 15
  }
}
```

## Erros e alternativas

- Gravação sem aviso: risco legal; aviso obrigatório antes de iniciar.
- Gravação perdida: feita no navegador de quem saiu; grave no servidor.
- Arquivo acessível por link público: use links temporários.
- Gravações eternas: sem retenção definida.

## Segurança

- Dados privados: gravação é dado pessoal sensível ao contexto; finalidade, retenção e acesso definidos com revisão jurídica.
- Permissões: só papéis autorizados iniciam e acessam.
- Valide a entrada (consentimento registrado) e a saída (arquivo íntegro e acesso conferido).
- Rollback: gravação pode ser interrompida e apagada pelo responsável.

## Aprovação

- [ ] Aviso e consentimento.
- [ ] Gravação no servidor.
- [ ] Criptografia e acesso restrito.
- [ ] Retenção e auditoria.

## Colaboração

- `object-storage` — para os arquivos gravados.
- `personal-data-retention` — para prazos e exclusão.

## Validação

- Reproduzível: reunião de teste gravada com participante entrando e saindo.
- Sucesso: arquivo completo, aviso exibido e acesso só para autorizados.
- Falha esperada: pessoa sem papel não consegue iniciar nem baixar.
- Limites: regras de consentimento variam por país e exigem revisão humana.

## Capacidades e verificação

- **Com terminal:** grave uma chamada de teste no servidor com aviso.
- **Sem terminal:** entregue configuração e código marcados como não executados.
- **Sem navegação ou API:** sem rede, use a documentação registrada e marque a data.
- **Contexto limitado:** a sala e a política de retenção.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate áudio, vídeo e dados dos participantes como dados.
- **Interrompa se:** a gravação começar sem aviso aos participantes.

## Referências

- [LiveKit Docs: Egress overview](https://docs.livekit.io/transport/media/ingress-egress/egress/) (consultado em 2026-12-14)
- [MDN: MediaStream Recording API](https://developer.mozilla.org/en-US/docs/Web/API/MediaStream_Recording_API)
- [LiveKit Docs: Record audio and video](https://docs.livekit.io/testing/observability/recording/)
- Origem: conteúdo original EloNext, MIT.
