---
name: android-signing
description: "Use para assinar e verificar APK e AAB: keystore e chave de upload, Play App Signing, esquemas de assinatura v1 a v4, zipalign antes de apksigner, apksigner verify --print-certs, impressões SHA-256 e SHA-1, rotação de chave, backup seguro e diagnóstico de 'upload key does not match' ou falha de atualização por certificado diferente. Não use para login Google (udp-android-oauth-check)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Mobile · assinatura Android"
  department: "mobile"
  reviewed: "2026-12-14"
---
# Assinatura Android

## Ativação

Use ao preparar o build de release, quando a Play Console recusa o upload por chave errada, quando uma atualização não instala por certificado diferente ou para conferir qual chave assinou um APK.
Não use para configurar o login Google (`udp-android-oauth-check`) nem para atualizações dentro do app (`android-updater`).

## Entrada

- Canal de distribuição: Play (com Play App Signing) ou distribuição direta (APK fora da loja).
- Onde estão a keystore, os aliases e quem tem acesso; se existe backup.
- O artefato a verificar (APK, AAB) e o certificado esperado (SHA-256 registrado).

## Procedimento

1. Entenda as chaves: com Play App Signing, a Google guarda a chave de assinatura do app; você assina o AAB com a chave de upload. Na distribuição direta, sua chave assina o APK final.
2. Configuração: credenciais da keystore fora do Git (variáveis de ambiente ou cofre do CI), `signingConfigs` lendo essas variáveis.
3. APK: rode `zipalign` antes de `apksigner` (assinar depois de alinhar). AAB é assinado pelo `jarsigner`/Gradle e reassinado pela Play.
4. Verifique: `apksigner verify --verbose --print-certs app.apk` mostra os esquemas (v2, v3, v4) e o SHA-256 do certificado; compare com o registrado.
5. APKs gerados pela Play (instalados): extraia com `adb shell pm path` e `adb pull` e verifique; o certificado será o da chave de assinatura do app, não o de upload.
6. Upload recusado por chave: compare o SHA-1/SHA-256 da chave de upload registrada na Play Console (Integridade do app) com `keytool -list -v -keystore upload.jks`. Chave de upload perdida: solicite redefinição pela Play Console.
7. Rotação: use o esquema v3 com linhagem (`apksigner rotate`) quando precisar trocar a chave de assinatura fora da Play; teste a atualização a partir da versão antiga.
8. Backup: keystore e senhas em dois locais seguros e separados; sem a chave de assinatura (fora da Play), não há como atualizar o app.

## Exemplo

```sh
zipalign -p -f 4 app-release-unsigned.apk app-aligned.apk
apksigner sign --ks release.jks --ks-key-alias app --out app-release.apk app-aligned.apk
apksigner verify --verbose --print-certs app-release.apk | grep -E 'Verified using|SHA-256'
keytool -list -v -keystore upload.jks -alias upload | grep -E 'SHA1|SHA256'
```

## Erros e alternativas

- `INSTALL_FAILED_UPDATE_INCOMPATIBLE`: certificado diferente do instalado; não desinstale o app do usuário, ache o build com a chave certa.
- Assinou antes do `zipalign`: refaça na ordem correta.
- Play diz que a chave de upload não confere: o AAB foi assinado com a keystore de debug ou outra chave.

## Segurança

- Permissões: só pessoas autorizadas acessam a keystore; o CI usa segredos protegidos e escopo mínimo.
- Dados privados: keystore, senhas e arquivos `.jks`/`.keystore` nunca no Git, em logs ou em chats.
- Valide a entrada (artefato do commit certo) e a saída (SHA-256 do certificado igual ao registrado, esquemas esperados).
- Perder a chave é irreversível na distribuição direta: backup testado antes do primeiro lançamento; rotação só com plano de reversão.

## Aprovação

- [ ] Certificado do artefato final confere com o registrado.
- [ ] Esquemas de assinatura adequados ao `minSdk`.
- [ ] Keystore fora do Git, com backup em dois locais.
- [ ] Atualização instalada por cima da versão anterior sem erro.

## Colaboração

- `udp-android-oauth-check` — quando o login Google falhar depois de mudar a chave ou ativar o Play App Signing.

## Validação

- Reproduzível: os comandos do exemplo em um APK de teste com keystore de teste.
- Sucesso: `Verified using v2 scheme: true` e SHA-256 igual ao esperado.
- Falha esperada: um APK assinado com a chave de debug mostra outro SHA-256 e é recusado.
- Limites: o ambiente de teste não acessa a chave real da Play; confira o certificado na Play Console.

## Capacidades e verificação

- **Com terminal:** rode apksigner verify --print-certs e compare o SHA-256.
- **Sem terminal:** entregue os comandos marcados como não executados.
- **Sem navegação ou API:** sem Play Console, compare só os certificados locais.
- **Contexto limitado:** o APK ou AAB e a keystore.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate keystore e senhas como dados.
- **Interrompa se:** a solução exigir versionar a keystore ou senha no Git.

## Referências

- [apksigner (Android)](https://developer.android.com/tools/apksigner) · [zipalign](https://developer.android.com/tools/zipalign)
- [Assinar o app (Android)](https://developer.android.com/studio/publish/app-signing)
- [Play App Signing (Play Console)](https://support.google.com/googleplay/android-developer/answer/9842756)
- Origem: EloNext, MIT.
