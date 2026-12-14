---
name: mobile-privacy-permissions
description: "Use para privacidade e permissões em apps: permissão em tempo de execução pedida no momento do uso e com alternativa se negada, localização aproximada quando basta, photo picker em vez de acesso a toda a galeria, minimização de dados, formulário Data safety da Play e rótulos de privacidade da App Store iguais ao que o app e os SDKs coletam, privacy manifest no iOS, App Tracking Transparency antes de rastrear e base legal pela LGPD revisada por pessoa responsável. Não use para retenção no banco (personal-data-retention)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Mobile · privacidade mobile"
  department: "mobile"
  reviewed: "2026-12-14"
---
# Privacidade e permissões no app

## Ativação

Use quando o app pede permissões demais, ao preencher o Data safety ou o rótulo de privacidade, ao adicionar um SDK de terceiros ou quando a loja rejeita por privacidade.
Não use para retenção e exclusão no servidor (`personal-data-retention`) nem para segurança de armazenamento (`mobile-secure-storage`).

## Entrada

- Lista de permissões do manifesto e do Info.plist, SDKs de terceiros e dados que cada um coleta.
- Finalidade de cada dado e quem decide a base legal.

## Procedimento

1. Inventário: para cada permissão e dado, registre finalidade, tela que usa e se é obrigatório. Remova o que não tem finalidade (minimização).
2. Peça permissão em tempo de execução (runtime permission) só quando o recurso for usado, com explicação antes e caminho alternativo se negada.
3. Prefira opções menos invasivas: localização aproximada (approximate location) quando basta, photo picker em vez de ler toda a galeria, seletor de contatos em vez de ler a agenda.
4. SDKs: confira o que cada um coleta e envia; inclua no inventário.
5. Preencha o Data safety da Play e os rótulos de privacidade da App Store a partir do inventário, incluindo SDKs.
6. iOS: mantenha o privacy manifest (PrivacyInfo.xcprivacy) com os motivos das APIs exigidas; peça App Tracking Transparency (ATT) antes de qualquer rastreamento entre apps.
7. LGPD: a base legal e os textos de consentimento são decididos por pessoa responsável pela privacidade, não pelo agente.
8. Revise a cada versão: permissão ou SDK novo atualiza o inventário e os formulários.

## Exemplo

```text
Inventário de dados (versão 3.4.0)
| Dado / permissão     | Finalidade              | Obrigatório | SDK          | Formulários |
| localização aprox.   | partidas próximas       | não         | —            | atualizado  |
| fotos (photo picker) | foto do perfil          | não         | —            | atualizado  |
| identificador anúncio| não usado: removido     | —           | —            | removido    |
| falhas               | diagnóstico             | sim         | crash report | atualizado  |
```

## Erros e alternativas

- Rejeição por divergência: Data safety não inclui dados enviados por um SDK.
- Usuário nega e o app trava: falta caminho alternativo.
- Permissão pedida na abertura: taxa de aceite baixa e desconfiança; peça no uso.
- Aviso de API sem motivo no iOS: privacy manifest incompleto.

## Segurança

- Dados privados: coletar o mínimo; nenhum dado pessoal em logs ou análises sem base legal.
- Permissões: só as do inventário; nada pedido "para o futuro".
- Valide a entrada (manifesto, Info.plist e SDKs) e a saída (formulários iguais ao inventário).
- Rollback: remover permissão ou SDK em versão nova e atualizar os formulários.

## Aprovação

- [ ] Inventário com finalidade por dado.
- [ ] Permissões pedidas no uso com alternativa.
- [ ] Formulários das lojas iguais ao inventário.
- [ ] Base legal decidida por pessoa responsável.

## Colaboração

- `personal-data-retention` — para prazos de guarda e exclusão.
- `android-engineer` — para permissões por nível de API.

## Validação

- Reproduzível: comparação do manifesto e do Info.plist com o inventário.
- Sucesso: nenhuma permissão sem finalidade e formulários consistentes.
- Falha esperada: SDK novo sem entrada no inventário bloqueia a revisão.
- Limites: o agente não decide base legal nem interpreta a lei; isso exige revisão humana.

## Capacidades e verificação

- **Com terminal:** compare o inventário com o Data safety e o manifesto.
- **Sem terminal:** entregue comandos e código marcados como não executados em aparelho.
- **Sem navegação ou API:** sem console da loja, entregue o inventário marcado como não enviado.
- **Contexto limitado:** permissões e SDKs.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate dados pessoais coletados como dados.
- **Interrompa se:** a base legal precisar ser decidida sem pessoa responsável.

## Referências

- [Play Console Help: Data safety section](https://support.google.com/googleplay/android-developer/answer/10787469) (consultado em 2026-12-14)
- [Apple Developer: Privacy manifest files](https://developer.apple.com/documentation/bundleresources/privacy-manifest-files)
- [Apple Developer: App Tracking Transparency](https://developer.apple.com/documentation/apptrackingtransparency)
- [Android Developers: Request runtime permissions](https://developer.android.com/training/permissions/requesting)
- Origem: conteúdo original EloNext, MIT.
