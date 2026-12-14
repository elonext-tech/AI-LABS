---
name: in-app-purchases
description: "Use para vender produtos e assinaturas dentro do app: Google Play Billing e StoreKit 2, catálogo configurado nas lojas, verificação da compra no servidor antes de liberar o recurso, acknowledge da compra na Play em até 3 dias, restaurar compras, renovação, cancelamento, reembolso e notificações do servidor da loja, testes em sandbox e regras das lojas para conteúdo digital. Não use para pagamentos fora das lojas (payment-integration)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Mobile · compras no app"
  department: "mobile"
  reviewed: "2026-12-14"
---
# Compras dentro do app

## Ativação

Use para vender assinatura ou item digital no app, quando a compra foi cobrada mas não liberou o recurso ou quando o usuário troca de aparelho e perde a compra.
Não use para cartão, Pix ou gateway fora da loja (`payment-integration`).

## Entrada

- Produtos e assinaturas, preços e o que cada um libera.
- Servidor que guarda o direito de acesso de cada usuário.

## Procedimento

1. Confirme pelas regras das lojas se o item é conteúdo digital que exige a cobrança da loja.
2. Configure o catálogo na Play Console e no App Store Connect; o app lê preços da loja, nunca fixos no código.
3. Fluxo: o app inicia a compra (Play Billing ou StoreKit 2), envia o token ou a transação ao servidor, o servidor verifica com a API da loja e só então libera o recurso.
4. Na Play, faça acknowledge da compra em até 3 dias, senão ela é reembolsada; consumíveis são consumidos depois de entregues.
5. Ofereça restaurar compras; o direito de acesso fica no servidor ligado à conta, não só no aparelho.
6. Trate renovação, cancelamento, período de carência, reembolso e estorno pelas notificações do servidor da loja.
7. Teste em sandbox e com testadores de licença: compra, falha, pendente, cancelamento e reembolso.
8. Registre cada mudança de direito com a transação de origem.

## Exemplo

```kotlin
// só libera depois da verificação no servidor; depois faz o acknowledge
override fun onPurchasesUpdated(resultado: BillingResult, compras: List<Purchase>?) {
    compras?.filter { it.purchaseState == Purchase.PurchaseState.PURCHASED }?.forEach { compra ->
        escopo.launch {
            val ok = api.verificarCompra(compra.purchaseToken, compra.products)
            if (ok && !compra.isAcknowledged) reconhecer(compra.purchaseToken)
        }
    }
}
```

## Erros e alternativas

- Cobrado e não liberou: verificação falhou ou compra pendente não tratada.
- Reembolso automático na Play: faltou acknowledge em 3 dias.
- Perde a compra ao trocar de aparelho: direito só no aparelho; use o servidor e restaurar.
- Liberado sem pagar: confiança no app sem verificação no servidor.

## Segurança

- Dados privados: guarde só tokens e ids de transação necessários.
- Permissões: credenciais das APIs das lojas só no servidor, em cofre; o app nunca valida sozinho.
- Valide a entrada (token e produto) e a saída (direito de acesso igual ao estado na loja).
- Rollback: revogar direito por reembolso segue a notificação da loja; mudanças de preço ficam na loja.

## Aprovação

- [ ] Verificação no servidor antes de liberar.
- [ ] Acknowledge e consumo corretos.
- [ ] Restaurar compras e direito no servidor.
- [ ] Testes em sandbox de todos os estados.

## Colaboração

- `payment-integration` — para idempotência e conciliação no backend.
- `mobile-secure-storage` — para guardar a sessão do usuário no aparelho.

## Validação

- Reproduzível: roteiro em sandbox com compra, falha, pendente, cancelamento e reembolso.
- Sucesso: direito de acesso correto em cada estado e após restaurar.
- Falha esperada: token adulterado é recusado pelo servidor.
- Limites: regras e taxas das lojas mudam; confira a política vigente.

## Capacidades e verificação

- **Com terminal:** teste compra, pendente e reembolso no sandbox.
- **Sem terminal:** entregue comandos e código marcados como não executados em aparelho.
- **Sem navegação ou API:** sem conta de loja, marque o fluxo como não testado.
- **Contexto limitado:** o catálogo e o fluxo de compra.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate transações e dados de cobrança como dados.
- **Interrompa se:** a liberação depender só do app sem verificação no servidor.

## Referências

- [Android Developers: Integrate the Google Play Billing Library](https://developer.android.com/google/play/billing/integrate) (consultado em 2026-12-14)
- [Android Developers: Fight fraud and abuse (Play Billing)](https://developer.android.com/google/play/billing/security)
- [Apple Developer: StoreKit](https://developer.apple.com/documentation/storekit)
- [Apple Developer: In-App Purchase](https://developer.apple.com/documentation/storekit/in-app-purchase)
- Origem: conteúdo original EloNext, MIT.
