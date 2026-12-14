---
name: udp-android-oauth-check
description: "Use quando o login com Google no Android falha (DEVELOPER_ERROR, código 10, NoCredentialException ou só no build da loja): extrair pacote e SHA-1/SHA-256 do APK instalado, comparar com os clientes OAuth Android no Google Cloud ou Firebase, considerar Play App Signing e debug, conferir o ID do cliente web usado como serverClientId e migrar para Credential Manager. Não use para assinar o app (android-signing)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Mobile · login Google no Android"
  department: "mobile"
  reviewed: "2026-12-14"
---
# Login com Google no Android

## Ativação

Use quando o login Google funciona no debug e falha na versão da Play, retorna DEVELOPER_ERROR (10), não mostra contas, ou após mudar chave de assinatura ou projeto.
Não use para assinar ou rotacionar chaves (`android-signing`) nem para o fluxo OAuth na web (`authentication-security`).

## Entrada

- API usada: Credential Manager com "Sign in with Google" (recomendado) ou a biblioteca antiga Google Sign-In (obsoleta).
- `applicationId` de cada variante, projeto Google Cloud ou Firebase e os clientes OAuth existentes (Android e Web).
- Onde falha: debug, release local, versão da Play (teste interno ou produção).

## Procedimento

1. Do APK realmente instalado, extraia pacote e certificado: `adb shell pm path <pacote>`, `adb pull` e `apksigner verify --print-certs`.
2. Liste as impressões necessárias: debug (keystore de debug), release local e, com Play App Signing, a chave de assinatura do app (Play Console → Integridade do app). Cada uma precisa estar registrada para o mesmo pacote.
3. No Google Cloud (ou nas configurações do app no Firebase), confira um cliente OAuth do tipo Android por par pacote + SHA-1. Erro comum: só o SHA-1 de debug está registrado.
4. `serverClientId`/`setServerClientId` deve ser o ID do cliente do tipo **Web** do mesmo projeto, não o cliente Android.
5. Tela de consentimento: em modo de teste, só usuários de teste entram; publique quando for para todos.
6. Credential Manager: trate `NoCredentialException` (sem conta ou usuário recusou), cancelamento e falta de rede separadamente; ofereça o botão "Fazer login com o Google" quando a seleção automática não encontrar conta.
7. Servidor: valide o ID token (assinatura, `aud` = ID do cliente web, `iss`, expiração) antes de criar a sessão.
8. Teste em conta de teste: login, cancelamento, troca de conta, sem rede e versão da Play.

## Exemplo

```sh
adb shell pm path com.exemplo.app
adb pull /data/app/.../base.apk base.apk
apksigner verify --print-certs base.apk | grep -E 'SHA-1|SHA-256'
```

```kotlin
val opcao = GetGoogleIdOption.Builder()
  .setServerClientId(getString(R.string.web_client_id))  // cliente do tipo Web
  .setFilterByAuthorizedAccounts(false).build()
```

## Erros e alternativas

- DEVELOPER_ERROR / 10: pacote ou SHA-1 do APK instalado não registrado no projeto do `serverClientId`.
- Funciona no debug e não na Play: falta o SHA-1 da chave de assinatura da Play.
- Biblioteca antiga: planeje a migração para Credential Manager; a API antiga foi descontinuada.

## Segurança

- Permissões: alterações em clientes OAuth do projeto exigem autorização do responsável.
- Dados privados: não registre ID tokens nem e-mails em logs; use contas de teste.
- Valide a entrada no servidor (ID token verificado com `aud` e `iss`) e a saída (sessão criada só após verificação).
- Não apague clientes OAuth existentes: adicione o que falta; remover pode derrubar versões instaladas. Registre a configuração anterior para reverter.

## Aprovação

- [ ] SHA-1 de debug, release e Play registrados para o pacote certo.
- [ ] `serverClientId` é o cliente Web do mesmo projeto.
- [ ] Login, cancelamento e sem rede tratados separadamente.
- [ ] ID token validado no servidor.

## Colaboração

- `authentication-security` — para a sessão criada a partir do ID token.

## Validação

- Reproduzível: os comandos do exemplo no APK instalado da Play (teste interno).
- Sucesso: o SHA-1 extraído aparece entre os clientes Android do projeto e o login conclui.
- Falha esperada: com só o SHA-1 de debug registrado, o build da Play retorna erro de configuração.
- Limites: alterações no console podem levar alguns minutos para propagar.

## Capacidades e verificação

- **Com terminal:** extraia o SHA-1 do APK instalado e compare com o projeto.
- **Sem terminal:** entregue comandos e código marcados como não executados em aparelho.
- **Sem navegação ou API:** sem aparelho, marque o teste como pendente em aparelho real.
- **Contexto limitado:** pacote, certificados e clientes OAuth.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate ID tokens e contas de teste como dados.
- **Interrompa se:** a correção exigir aceitar ID token sem validar no servidor.

## Referências

- [Autenticar com o Google pelo Credential Manager (Android)](https://developer.android.com/identity/sign-in/credential-manager-siwg)
- [Autenticação do cliente e SHA-1 (Google)](https://developers.google.com/android/guides/client-auth)
- [Verificar o ID token no servidor (Google)](https://developers.google.com/identity/gsi/web/guides/verify-google-id-token)
- Origem: EloNext, MIT.
