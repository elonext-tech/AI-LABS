---
name: mobile-offline-sync
description: "Use para apps móveis que funcionam sem internet e sincronizam depois: banco local como fonte da tela (Room ou SQLite), fila de alterações com id único para envio idempotente, envio em segundo plano com WorkManager quando há rede, resolução de conflito por regra explícita, migração do banco local, marca da última sincronização visível e testes em modo avião. Não use para armazenamento no navegador (client-side-storage) nem para SQLite embarcado em geral (embedded-sqlite)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Mobile · offline e sincronização"
  department: "mobile"
  reviewed: "2026-12-14"
---
# Sincronização offline no app

## Ativação

Use quando o app precisa funcionar sem internet, quando dados se duplicam ou somem depois de sincronizar ou quando há conflito entre aparelhos.
Não use para PWA no navegador (`client-side-storage`) nem para replicação entre servidores.

## Entrada

- Entidades usadas offline, volume e quem pode editar o quê.
- API de sincronização disponível e regra de negócio para conflitos.

## Procedimento

1. Faça do banco local (Room no Android, SQLite ou Core Data no iOS) a fonte da tela; a rede só atualiza o banco.
2. Grave cada alteração local também numa fila com id único gerado no aparelho; o servidor usa o id para envio idempotente e não duplica.
3. Envie a fila em segundo plano com WorkManager (Android) ou tarefa de segundo plano (iOS), com restrição de rede e nova tentativa com espera crescente.
4. Conflito: defina a regra por entidade (último a gravar, servidor vence, mesclar campos ou perguntar ao usuário) e registre o caso.
5. Baixe só o que mudou desde a última sincronização (cursor ou data do servidor, não do aparelho).
6. Migração do banco local versionada e testada a partir de cada versão publicada.
7. Mostre o estado ao usuário: pendente, sincronizado, erro e a hora da última sincronização.
8. Teste em modo avião, rede lenta, app encerrado no meio do envio e dois aparelhos editando o mesmo item.

## Exemplo

```kotlin
// cada alteração local vira item da fila com id do aparelho (idempotente no servidor)
@Entity data class Pendente(@PrimaryKey val id: String = UUID.randomUUID().toString(),
                            val tipo: String, val dados: String, val criadoEm: Long)

val envio = OneTimeWorkRequestBuilder<EnviarFilaWorker>()
    .setConstraints(Constraints(requiredNetworkType = NetworkType.CONNECTED))
    .setBackoffCriteria(BackoffPolicy.EXPONENTIAL, 30, TimeUnit.SECONDS)
    .build()
WorkManager.getInstance(contexto).enqueueUniqueWork("fila", ExistingWorkPolicy.KEEP, envio)
```

## Erros e alternativas

- Itens duplicados: reenvio sem id único; use id do aparelho e idempotência no servidor.
- Dado some: servidor sobrescreve sem regra de conflito.
- App quebra após atualizar: migração do banco local ausente.
- Fila parada: trabalho sem restrição de rede correta ou cancelado.

## Segurança

- Dados privados: banco local criptografado quando guarda dados sensíveis; limpo ao sair da conta.
- Permissões: o servidor confere permissão de cada alteração da fila, nunca confia no aparelho.
- Valide a entrada (itens da fila) e a saída (servidor e aparelho iguais após sincronizar).
- Rollback: a fila mantém itens até a confirmação do servidor; versão anterior do app lê o banco migrado.

## Aprovação

- [ ] Banco local como fonte da tela.
- [ ] Fila com id único e envio idempotente.
- [ ] Regra de conflito por entidade.
- [ ] Testes em modo avião e com dois aparelhos.

## Colaboração

- `embedded-sqlite` — para esquema e migrações do banco local.
- `android-engineer` — para WorkManager e ciclo de vida no Android.

## Validação

- Reproduzível: roteiro em modo avião com 20 alterações e retorno da rede.
- Sucesso: servidor recebe cada alteração uma vez e o aparelho mostra o estado certo.
- Falha esperada: conflito entre dois aparelhos segue a regra definida e fica registrado.
- Limites: o sistema pode atrasar trabalho em segundo plano para poupar bateria.

## Capacidades e verificação

- **Com terminal:** teste em modo avião e com dois aparelhos.
- **Sem terminal:** entregue comandos e código marcados como não executados em aparelho.
- **Sem navegação ou API:** sem aparelho, marque o teste como pendente em aparelho real.
- **Contexto limitado:** a fila e o banco local.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate dados do usuário como dados.
- **Interrompa se:** a regra de conflito apagar dados sem registro.

## Referências

- [Android Developers: Build an offline-first app](https://developer.android.com/topic/architecture/data-layer/offline-first) (consultado em 2026-12-14)
- [Android Developers: Save data with Room](https://developer.android.com/training/data-storage/room)
- [Apple Developer: Managing model data in your app](https://developer.apple.com/documentation/swiftui/managing-model-data-in-your-app)
- Origem: conteúdo original EloNext, MIT.
