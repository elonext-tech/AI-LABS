---
name: react-native-engineering
description: "Use para apps React Native: listas lentas (FlatList com keyExtractor, getItemLayout e itens memorizados), renderizações a mais, motor Hermes, nova arquitetura (Fabric e Turbo Module) e bibliotecas compatíveis, bundler Metro, Expo ou projeto nativo, atualização de versão com Upgrade Helper em passos pequenos e medição em build de release no aparelho. Não use para React na web (frontend) nem para a escolha geral de tecnologia (mobile-app-engineering)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Mobile · apps React Native"
  department: "mobile"
  reviewed: "2026-12-14"
---
# Engenharia React Native

## Ativação

Use quando um app React Native fica lento em listas ou animações, quando uma biblioteca não funciona na nova arquitetura ou quando é preciso atualizar a versão do React Native sem quebrar o app.
Não use para React na web nem para Flutter (`flutter-engineering`).

## Entrada

- Versão do React Native, se usa Expo, `package.json` e lockfile.
- Tela afetada, aparelho e medição em build de release.

## Procedimento

1. Meça em build de release no aparelho; o modo de desenvolvimento é muito mais lento.
2. Listas: FlatList com `keyExtractor` estável, `getItemLayout` quando a altura é fixa, itens memorizados e janela de renderização ajustada.
3. Evite renderizações a mais: props estáveis, `memo` onde a medição mostra ganho e estado perto de quem usa.
4. Confirme o motor Hermes e a nova arquitetura (Fabric, Turbo Module); verifique se cada biblioteca nativa é compatível antes de atualizar.
5. Expo ou projeto nativo: use o fluxo do Expo quando ele cobre o que o app precisa; módulos nativos próprios exigem build de desenvolvimento.
6. Atualize com o Upgrade Helper, uma versão por vez, lendo as notas e rodando os testes no aparelho.
7. Metro: limpe o cache só para diagnóstico e registre o motivo.
8. Registre medições antes e depois.

## Exemplo

```jsx
// itens memorizados e altura fixa evitam medição a cada rolagem
const ALTURA = 72;
const Item = React.memo(function Item({ produto }) {
  return <Text style={{ height: ALTURA }}>{produto.nome}</Text>;
});
export function Lista({ produtos }) {
  return (
    <FlatList
      data={produtos}
      keyExtractor={(p) => p.id}
      renderItem={({ item }) => <Item produto={item} />}
      getItemLayout={(_, i) => ({ length: ALTURA, offset: ALTURA * i, index: i })}
    />
  );
}
```

## Erros e alternativas

- Lento só em desenvolvimento: meça em release.
- Lista pisca ou repete itens: chave instável (índice); use id.
- Biblioteca quebra na nova arquitetura: verifique compatibilidade ou alternativa antes de atualizar.
- Build falha após atualizar: arquivos nativos não migrados; compare no Upgrade Helper.

## Segurança

- Dados privados: nada de dados do usuário em logs; segredos no armazenamento seguro, nunca no bundle JavaScript.
- Permissões: bibliotecas revisadas, com permissões nativas conferidas no manifesto e no Info.plist.
- Valide a entrada (versões e medição) e a saída (medição em release e testes passando).
- Rollback: lockfile e arquivos nativos anteriores versionados; atualização em branch separada.

## Aprovação

- [ ] Medição em release no aparelho.
- [ ] Listas com chaves estáveis e itens memorizados.
- [ ] Bibliotecas compatíveis com a nova arquitetura.
- [ ] Atualização em passos com testes.

## Colaboração

- `mobile-app-engineering` — para requisitos de loja e decisões comuns.
- `mobile-performance` — para medir inicialização e travamentos nativos.

## Validação

- Reproduzível: mesma lista com 1.000 itens em build de release.
- Sucesso: rolagem sem quadros perdidos no aparelho de entrada.
- Falha esperada: com chave por índice, a reordenação mostra itens trocados no teste.
- Limites: comportamento depende da versão do React Native e das bibliotecas.

## Capacidades e verificação

- **Com terminal:** meça em build de release no aparelho.
- **Sem terminal:** entregue comandos e código marcados como não executados em aparelho.
- **Sem navegação ou API:** sem aparelho, marque o teste como pendente em aparelho real.
- **Contexto limitado:** a tela e a lista.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate nenhum dado pessoal como dados.
- **Interrompa se:** a melhoria só aparecer em desenvolvimento.

## Referências

- [React Native: Performance Overview](https://reactnative.dev/docs/performance) (consultado em 2026-12-14)
- [React Native: Optimizing FlatList Configuration](https://reactnative.dev/docs/optimizing-flatlist-configuration)
- [React Native: New Architecture is here](https://reactnative.dev/blog/2024/10/23/the-new-architecture-is-here)
- Origem: conteúdo original EloNext, MIT.
