---
name: android-updater
description: "Use para atualizações de apps Android: In-App Updates da Play para apps distribuídos pela loja, ou atualização de APK fora da loja com versionCode crescente, minSdk, download HTTPS, SHA-256, certificado igual, PackageInstaller, REQUEST_INSTALL_PACKAGES e confirmação do usuário. Não use para assinatura (android-signing) nem para publicar na loja (release-manager)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Mobile · atualização de apps"
  department: "mobile"
  reviewed: "2026-12-14"
---
# Atualizações de apps Android

## Ativação

Use quando o app precisa avisar ou instalar uma versão nova, quando a atualização instala versão errada ou corrompida, ou ao desenhar um atualizador para distribuição fora da loja.
Não use para assinar o pacote (`android-signing`) nem para o rollout na Play Console (`release-manager`).

## Entrada

- Canal: Play Store ou distribuição direta (site, MDM, loja alternativa). A política da Play proíbe apps distribuídos pela Play de se atualizarem por fora dela.
- Manifesto de versões no servidor: `versionCode`, `versionName`, `minSdk`, URL, SHA-256, tamanho, obrigatoriedade.
- Certificado de assinatura esperado (SHA-256).

## Procedimento

1. Pela Play: use a biblioteca Play In-App Updates (fluxo flexível ou imediato) e a prioridade definida no lançamento; não baixe APK por conta própria.
2. Fora da loja, verificação antes do download: `versionCode` remoto maior que o instalado, `minSdk` compatível com o aparelho, URL HTTPS do domínio esperado.
3. Download retomável para armazenamento interno do app; arquivo parcial nunca é instalado. Confira tamanho e SHA-256 após o download.
4. Antes de instalar, leia o certificado do APK baixado (`PackageManager.getPackageArchiveInfo` com `GET_SIGNING_CERTIFICATES`) e compare com o do app instalado; diferente, recuse.
5. Instalação pela `PackageInstaller` (sessão) com a confirmação do sistema; o usuário precisa permitir "instalar apps desconhecidos" para este app (`REQUEST_INSTALL_PACKAGES`).
6. Trate recusa, cancelamento, falta de espaço e falha de instalação com mensagens claras e sem loop de tentativas.
7. Atualização obrigatória só para versões com falha crítica ou incompatibilidade de servidor; dê prazo e explique.
8. Teste: download interrompido e retomado, arquivo truncado, hash errado, certificado diferente, `minSdk` maior e versão menor.

## Exemplo

```kotlin
fun podeInstalar(apk: File, esperado: Manifesto, instalado: Long): Boolean {
  if (esperado.versionCode <= instalado) return false
  if (Build.VERSION.SDK_INT < esperado.minSdk) return false
  if (apk.length() != esperado.tamanho) return false
  return sha256(apk).equals(esperado.sha256, ignoreCase = true) && mesmoCertificado(apk)
}
```

## Erros e alternativas

- Instala versão menor: comparação por `versionName` (texto) em vez de `versionCode`.
- `INSTALL_FAILED_UPDATE_INCOMPATIBLE`: certificado diferente; não instale e investigue o build.
- Usuário negou instalar apps desconhecidos: mostre como permitir nas configurações e ofereça baixar depois.

## Segurança

- Permissões: `REQUEST_INSTALL_PACKAGES` só em apps fora da Play que precisam; nunca contorne a confirmação do usuário.
- Dados privados: o manifesto de versões não envia identificadores do aparelho sem necessidade.
- Valide a entrada (manifesto assinado ou servido por HTTPS do domínio esperado, SHA-256 e certificado) e a saída (versão instalada igual à anunciada).
- Arquivos parciais ou inválidos são apagados; mantenha a versão anterior publicada para reverter o manifesto.

## Aprovação

- [ ] Canal respeitado (Play usa In-App Updates).
- [ ] Hash, tamanho, certificado, `versionCode` e `minSdk` conferidos antes de instalar.
- [ ] Download interrompido não instala arquivo parcial.
- [ ] Recusas e falhas com mensagem clara, sem loop.

## Colaboração

- `android-signing` — para confirmar o certificado esperado.
- `release-manager` — para publicar o manifesto de versão de forma gradual.

## Validação

- Reproduzível: emulador com servidor local servindo manifesto e APKs de teste.
- Sucesso: versão maior, mesmo certificado e hash correto instala após confirmação.
- Falha esperada: APK truncado ou de outro certificado é recusado antes da instalação.
- Limites: comportamento de fabricantes e lojas alternativas varia; teste nos aparelhos-alvo.

## Capacidades e verificação

- **Com terminal:** teste download interrompido, hash errado e certificado diferente.
- **Sem terminal:** entregue comandos e código marcados como não executados em aparelho.
- **Sem navegação ou API:** sem aparelho, marque o teste como pendente em aparelho real.
- **Contexto limitado:** o fluxo de atualização.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate APKs baixados como dados.
- **Interrompa se:** a atualização exigir instalar sem confirmação do sistema.

## Referências

- [In-App Updates (Android)](https://developer.android.com/guide/playcore/in-app-updates)
- [PackageInstaller (Android)](https://developer.android.com/reference/android/content/pm/PackageInstaller)
- [Política de abuso de dispositivo e rede (Play)](https://support.google.com/googleplay/android-developer/answer/9888379)
- Origem: EloNext, MIT.
