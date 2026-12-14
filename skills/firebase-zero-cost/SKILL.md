---
name: firebase-zero-cost
description: "Use para manter apps Firebase dentro da cota gratuita (plano Spark) ou baixar a conta no Blaze: contar leituras por sessão, listeners onSnapshot e reconexões, paginação com limit(), cache offline, agregações count() e sum(), documentos de resumo, Hosting e Storage, alertas de orçamento e uso no console. Não use para regras de segurança e funções (firebase-engineering)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Cloud · custo do Firebase"
  department: "cloud"
  reviewed: "2026-12-14"
---
# Firebase dentro da cota

## Ativação

Use quando o Firestore estoura a cota diária de leituras, a conta do Blaze subiu, ou antes de lançar um app com muitos usuários simultâneos.
Não use para escrever regras, índices ou funções (`firebase-engineering`).

## Entrada

- Plano (Spark ou Blaze), cotas e preços atuais na página oficial na data (mudam), uso atual no console (Uso e faturamento).
- Telas e consultas: quantos documentos cada uma lê, se usa `onSnapshot` ou `getDocs`, por quanto tempo fica aberta.
- Usuários ativos por dia e duração média da sessão.

## Procedimento

1. Modele leituras por sessão: para cada tela, documentos lidos na abertura + atualizações recebidas pelos listeners + reconexões. Multiplique por sessões por dia e compare com a cota.
2. Listeners: só onde o tempo real importa; cancele (`unsubscribe`) ao sair da tela e com o app em segundo plano; um listener por consulta, não por componente.
3. Consultas: sempre com `limit()` e paginação por cursor (`startAfter`); filtre no servidor, não baixe a coleção para filtrar no cliente.
4. Agregações: `count()`, `sum()` e `average()` cobram bem menos que ler todos os documentos; para placares e totais muito lidos, um documento de resumo atualizado por função ou transação.
5. Cache: persistência offline do SDK, leitura com `source: 'cache'` quando dado pode ser antigo; evite reler o mesmo documento a cada renderização.
6. Escritas: agrupe com `writeBatch`; evite escrever o mesmo documento várias vezes por segundo.
7. Hosting e Storage: cache de arquivos estáticos com cabeçalhos longos e nomes com hash; imagens redimensionadas.
8. Blaze: alertas de orçamento no Google Cloud Billing (alertam, não bloqueiam); acompanhe o uso diário após cada lançamento.
9. Meça antes e depois no emulador (contando leituras no teste) e no console.

## Exemplo

Placar com 50 times aberto por 200 pessoas por 3 horas: com `onSnapshot` na coleção inteira, cada atualização de um time envia 1 leitura a cada ouvinte; 100 atualizações = 200 × 100 = 20.000 leituras, mais 200 × 50 = 10.000 na abertura. Com um documento de resumo único: 200 na abertura + 200 × 100 = 20.200, sem crescer com o número de times.

```js
const snap = await getCountFromServer(query(collection(db, 'inscricoes'), where('torneio', '==', id)));
console.log(snap.data().count);
```

## Erros e alternativas

- Leituras explodem ao navegar: listener recriado a cada renderização sem cancelar o anterior.
- Cota estoura em horário de pico: o modelo ignorou reconexões; some uma margem e reduza listeners.
- Sem preço atual confirmado: marque a margem como desconhecida e não conclua "custo zero".

## Segurança

- Permissões: ativar o Blaze ou mudar orçamento exige autorização do responsável.
- Dados privados: documentos de resumo não podem expor dados individuais a quem não tem acesso.
- Valide a entrada (consultas com filtros e limites exigidos também nas regras) e a saída (contagem medida igual à prevista).
- Economia nunca remove verificações de autorização; mudanças de modelo de dados com migração e caminho de reversão.

## Aprovação

- [ ] Fórmula de leituras por sessão com hipóteses e margem.
- [ ] Listeners cancelados ao sair; consultas com `limit()`.
- [ ] Leituras medidas antes e depois no emulador ou console.
- [ ] Alertas de orçamento configurados quando no Blaze.

## Colaboração

Não encaminha para outras skills; mudanças em regras, índices ou funções voltam para a skill de engenharia Firebase.

## Validação

- Reproduzível: teste no emulador que abre a tela, recebe 10 atualizações e conta leituras.
- Sucesso: com o documento de resumo, leituras por atualização = número de ouvintes.
- Falha esperada: sem `unsubscribe`, navegar três vezes triplica as leituras.
- Limites: o emulador não aplica cotas reais; confirme no console após o lançamento.

## Capacidades e verificação

- **Com terminal:** conte leituras no emulador antes e depois.
- **Sem terminal:** entregue plano e comandos marcados como não executados.
- **Sem navegação ou API:** sem preço atual, marque a margem como desconhecida.
- **Contexto limitado:** as telas e seus listeners.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate uso e faturamento como dados.
- **Interrompa se:** a conclusão for custo zero sem preço confirmado.

## Referências

- [Preços do Firebase](https://firebase.google.com/pricing)
- [Entender a cobrança do Firestore](https://firebase.google.com/docs/firestore/pricing)
- [Consultas de agregação (Firestore)](https://firebase.google.com/docs/firestore/query-data/aggregation-queries)
- Origem: EloNext, MIT.
