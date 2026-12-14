---
name: app-store-release
description: "Use para publicar apps na Play Store e na App Store: faixas de teste da Play Console (interno, fechado, aberto) e TestFlight, lançamento gradual com porcentagem e pausa, versionCode e número do build crescentes, notas da versão, diretrizes de revisão da Apple e políticas da Play, resposta a rejeição e monitoramento depois de publicar. Não use para assinatura (android-signing) nem para a promoção genérica de artefatos (release-manager)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Mobile · lojas de apps"
  department: "mobile"
  reviewed: "2026-12-14"
---
# Publicação nas lojas de apps

## Ativação

Use quando o app vai para a loja pela primeira vez, numa atualização com risco, quando o app foi rejeitado pela revisão ou quando é preciso interromper um lançamento.
Não use para compilar e assinar (`android-signing`, `release-engineering`) nem para o pipeline geral (`release-manager`).

## Entrada

- Build assinado, versão, notas e público-alvo.
- Contas da Play Console e do App Store Connect com papéis definidos.

## Procedimento

1. Aumente versionCode (Android) e o número do build (iOS) a cada envio; a loja recusa números repetidos.
2. Teste primeiro na faixa interna da Play Console e no TestFlight com pessoas reais, depois em faixa fechada ou aberta.
3. Confira as políticas antes de enviar: diretrizes de revisão da Apple, políticas da Play, Data safety e privacidade (`mobile-privacy-permissions`), conta de teste para o revisor.
4. Publique com lançamento gradual (staged rollout): por exemplo 5%, 20%, 50% e 100%, com critérios de avanço definidos antes.
5. Monitore falhas, ANR e avaliações a cada etapa; pause o lançamento se os critérios piorarem.
6. Escreva notas da versão claras para o usuário, sem detalhes internos.
7. Rejeição: leia o item citado, corrija ou responda com evidência; nunca reenvie sem mudança.
8. Registre versão, faixa, porcentagem e decisões.

## Exemplo

```text
Plano de lançamento 3.4.0 (versionCode 340)
1. Faixa interna + TestFlight: 2 dias, 0 falhas novas
2. Produção 5%: 24 h, taxa sem falhas >= 99,5%, sem aumento de ANR
3. Produção 20% -> 50% -> 100%: mesmos critérios a cada etapa
Pausa imediata se: falha nova no top 3, ANR acima do limite ou avaliação média cair
```

## Erros e alternativas

- Envio recusado: versionCode ou build repetido.
- Rejeição por privacidade: Data safety ou rótulo da App Store diferente do que o app coleta.
- Revisor não entra: faltou conta de teste.
- Falha descoberta em 5%: pause o lançamento e publique correção com versão nova.

## Segurança

- Dados privados: conta de teste sem dados reais; notas sem informação interna.
- Permissões: só quem tem papel de publicação envia; chaves de API das lojas em cofre.
- Valide a entrada (build, versão e formulários) e a saída (faixa, porcentagem e métricas acompanhadas).
- Rollback: pausar o lançamento gradual; na loja não se volta versão, publica-se correção com número maior.

## Aprovação

- [ ] Versão e build crescentes.
- [ ] Teste interno e TestFlight concluídos.
- [ ] Políticas e formulários conferidos.
- [ ] Lançamento gradual com critérios de pausa.

## Colaboração

- `android-signing` — para chave de upload e Play App Signing.
- `mobile-privacy-permissions` — para Data safety e rótulos de privacidade.

## Validação

- Reproduzível: plano de lançamento com critérios por etapa registrado antes de publicar.
- Sucesso: versão chega a 100% sem violar critérios.
- Falha esperada: métrica acima do limite leva à pausa registrada.
- Limites: prazos de revisão variam e não são controláveis.

## Capacidades e verificação

- **Com terminal:** confira versão, faixa e porcentagem antes de enviar.
- **Sem terminal:** entregue comandos e código marcados como não executados em aparelho.
- **Sem navegação ou API:** sem acesso às lojas, prepare o checklist marcado como não enviado.
- **Contexto limitado:** a versão e as notas.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate dados de contas de teste como dados.
- **Interrompa se:** o envio exigir reenviar sem mudança após rejeição.

## Referências

- [Play Console Help: Release app updates with staged rollouts](https://support.google.com/googleplay/android-developer/answer/6346149) (consultado em 2026-12-14)
- [Apple: App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/)
- [Apple Developer: TestFlight](https://developer.apple.com/testflight/)
- [Play Console Help: Prepare and roll out a release](https://support.google.com/googleplay/android-developer/answer/9859348)
- Origem: conteúdo original EloNext, MIT.
