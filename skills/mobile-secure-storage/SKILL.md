---
name: mobile-secure-storage
description: "Use para guardar segredos e sessões no aparelho: tokens no Keychain do iOS e com chaves do Android Keystore, nunca em SharedPreferences ou UserDefaults sem criptografia, desbloqueio por biometria com BiometricPrompt e LocalAuthentication ligado a uma chave, exclusão do backup para dados sensíveis, limpeza ao sair da conta e postura em aparelho com root ou jailbreak. Não use para segredos do servidor nem para senhas no banco (database-security)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Mobile · armazenamento seguro"
  department: "mobile"
  reviewed: "2026-12-14"
---
# Armazenamento seguro no app

## Ativação

Use para decidir onde guardar o token de login, para desbloquear o app com digital ou rosto ou quando uma auditoria acha segredo em texto puro no aparelho.
Não use para segredos de servidor e CI nem para criptografia do banco do servidor (`database-security`).

## Entrada

- Que segredos o app guarda (token de acesso, token de renovação, chaves) e por quanto tempo.
- Plataformas e exigência de biometria.

## Procedimento

1. Guarde no aparelho só o necessário; prefira token de curta duração com renovação.
2. iOS: Keychain com acessibilidade adequada (por exemplo só após o primeiro desbloqueio, sem migrar para outro aparelho).
3. Android: chave gerada no Android Keystore (não exportável) para criptografar os dados; nunca token em SharedPreferences em texto puro.
4. Biometria: BiometricPrompt (Android) e LocalAuthentication (iOS) ligados a uma chave que exige autenticação, não só a um sim ou não na interface.
5. Exclua dados sensíveis do backup automático e da transferência entre aparelhos.
6. Ao sair da conta, apague tokens, chaves e caches; ao trocar de usuário, nada do anterior fica.
7. Root ou jailbreak: trate como risco maior (menos tempo de sessão, mais checagens no servidor); não confie só na detecção.
8. Nenhum segredo de servidor no app: tudo no pacote pode ser extraído.

## Exemplo

```kotlin
// chave não exportável no Keystore que exige biometria para cada uso
val gerador = KeyGenerator.getInstance(KeyProperties.KEY_ALGORITHM_AES, "AndroidKeyStore")
gerador.init(KeyGenParameterSpec.Builder("sessao",
        KeyProperties.PURPOSE_ENCRYPT or KeyProperties.PURPOSE_DECRYPT)
    .setBlockModes(KeyProperties.BLOCK_MODE_GCM)
    .setEncryptionPaddings(KeyProperties.ENCRYPTION_PADDING_NONE)
    .setUserAuthenticationRequired(true)
    .setUserAuthenticationParameters(0, KeyProperties.AUTH_BIOMETRIC_STRONG)
    .build())
gerador.generateKey()
```

## Erros e alternativas

- Token aparece em backup: dado sensível não excluído do backup.
- Biometria contornável: resultado só na interface, sem chave ligada.
- Sessão do usuário anterior aparece: limpeza incompleta ao sair.
- Chave de API no APK: segredo de servidor no app; mova para o servidor.

## Segurança

- Dados privados: tokens e chaves só no Keychain ou protegidos pelo Keystore; nada em logs.
- Permissões: biometria opcional e com alternativa por senha.
- Valide a entrada (lista de segredos) e a saída (inspeção do armazenamento e do backup sem segredo legível).
- Rollback: revogar tokens no servidor invalida qualquer cópia no aparelho.

## Aprovação

- [ ] Segredos só no Keychain ou com Keystore.
- [ ] Biometria ligada a chave.
- [ ] Backup sem dados sensíveis.
- [ ] Limpeza total ao sair da conta.

## Colaboração

- `android-engineer` — para níveis de API e ciclo de vida.
- `service-authentication` — para duração e renovação de tokens no servidor.

## Validação

- Reproduzível: inspeção do armazenamento do app em aparelho de teste após login e após sair.
- Sucesso: nenhum token legível fora do Keychain ou do Keystore e nada após sair.
- Falha esperada: sem biometria válida, a chave não decifra a sessão.
- Limites: aparelho com root pode contornar proteções; o servidor continua sendo a defesa final.

## Capacidades e verificação

- **Com terminal:** confira backup e limpeza ao sair da conta.
- **Sem terminal:** entregue comandos e código marcados como não executados em aparelho.
- **Sem navegação ou API:** sem aparelho, marque o teste como pendente em aparelho real.
- **Contexto limitado:** o armazenamento de tokens.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate tokens e chaves como dados.
- **Interrompa se:** o app precisar guardar segredo de servidor.

## Referências

- [Android Developers: Android Keystore system](https://developer.android.com/privacy-and-security/keystore) (consultado em 2026-12-14)
- [Android Developers: Show a biometric authentication dialog](https://developer.android.com/training/sign-in/biometric-auth)
- [Apple Developer: Keychain services](https://developer.apple.com/documentation/security/keychain-services)
- [Apple Developer: Local Authentication](https://developer.apple.com/documentation/localauthentication)
- Origem: conteúdo original EloNext, MIT.
