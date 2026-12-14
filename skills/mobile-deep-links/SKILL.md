---
name: mobile-deep-links
description: "Use para links que abrem o app na tela certa: Android App Links verificados com assetlinks.json e autoVerify no intent-filter, Universal Links no iOS com apple-app-site-association e associated domains, esquemas próprios só como último recurso, fallback para o site quando o app não está instalado, validação dos parâmetros recebidos e teste de cada rota. Não use para notificações (mobile-push-notifications) nem para rotas da web (client-routing)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Mobile · deep links"
  department: "mobile"
  reviewed: "2026-12-14"
---
# Deep links no app

## Ativação

Use quando um link do site não abre o app, quando o link compartilhado deve levar à tela de um produto ou partida, ou quando o app abre a tela errada a partir de um link.
Não use para rotas internas da web (`client-routing`) nem para envio de push.

## Entrada

- Domínio, rotas que devem abrir o app e telas de destino.
- Pacote Android com impressão SHA-256 da chave da loja e Team ID e bundle iOS.

## Procedimento

1. Prefira links HTTPS verificados (App Links e Universal Links) a esquemas próprios, que outro app pode registrar.
2. Android: `intent-filter` com `android:autoVerify="true"` para cada host e publique `assetlinks.json` em `/.well-known/` com o pacote e a impressão SHA-256 da chave usada pela loja.
3. iOS: ative associated domains (`applinks:`) e publique `apple-app-site-association` em `/.well-known/`, sem redirecionamento e com as rotas permitidas.
4. Mapeie cada rota para uma tela; rota desconhecida abre a tela inicial com aviso, nunca falha.
5. Validar parâmetros é obrigatório: trate-os como qualquer entrada externa (formato, tamanho, existência do recurso e permissão do usuário); nunca execute ação sensível só pelo link.
6. Fallback: sem app, o mesmo endereço abre a página no site.
7. Teste com app fechado, aberto, sem login e após instalar.
8. Verifique o estado da verificação no aparelho após cada mudança de chave ou domínio.

## Exemplo

```xml
<!-- Android: abre /partida/<id> no app; o domínio precisa do assetlinks.json -->
<intent-filter android:autoVerify="true">
  <action android:name="android.intent.action.VIEW" />
  <category android:name="android.intent.category.DEFAULT" />
  <category android:name="android.intent.category.BROWSABLE" />
  <data android:scheme="https" android:host="placar.exemplo.com.br"
        android:pathPrefix="/partida/" />
</intent-filter>
```

## Erros e alternativas

- Link abre o navegador no Android: verificação falhou (assetlinks.json com chave de debug em vez da chave da loja).
- Universal Link não abre: arquivo servido com redirecionamento ou tipo errado.
- Tela errada: rota sem mapeamento ou parâmetro não validado.
- Ação feita só por abrir o link: falta confirmação do usuário.

## Segurança

- Dados privados: nada de token ou dado pessoal no link; links compartilhados podem vazar.
- Permissões: o link só navega; ações exigem sessão e confirmação.
- Valide a entrada (parâmetros do link) e a saída (tela certa e verificação do domínio ativa).
- Rollback: remover a rota do arquivo de associação faz o link voltar a abrir o site.

## Aprovação

- [ ] Links HTTPS verificados nas duas plataformas.
- [ ] Parâmetros validados como entrada externa.
- [ ] Fallback no site.
- [ ] Testes com app fechado, aberto e sem login.

## Colaboração

- `mobile-app-engineering` — para navegação e estrutura do app.
- `input-validation` — para validar parâmetros recebidos.

## Validação

- Reproduzível: lista de links de teste por rota executada em aparelho.
- Sucesso: cada link abre a tela certa sem passar pelo navegador.
- Falha esperada: parâmetro inválido leva à tela inicial com aviso.
- Limites: alguns apps de mensagem abrem links no navegador interno.

## Capacidades e verificação

- **Com terminal:** teste com app fechado, aberto e sem login.
- **Sem terminal:** entregue comandos e código marcados como não executados em aparelho.
- **Sem navegação ou API:** sem aparelho, marque o teste como pendente em aparelho real.
- **Contexto limitado:** as rotas e os arquivos de verificação.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate parâmetros recebidos como dados.
- **Interrompa se:** o link precisar executar ação sem confirmação.

## Referências

- [Android Developers: About App Links](https://developer.android.com/training/app-links) (consultado em 2026-12-14)
- [Android Developers: Verify Android App Links](https://developer.android.com/training/app-links/verify-android-applinks)
- [Apple Developer: Supporting universal links in your app](https://developer.apple.com/documentation/xcode/supporting-universal-links-in-your-app)
- [Apple Developer: Supporting associated domains](https://developer.apple.com/documentation/xcode/supporting-associated-domains)
- Origem: conteúdo original EloNext, MIT.
