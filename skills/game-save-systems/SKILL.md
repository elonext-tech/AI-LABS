---
name: game-save-systems
description: "Use para salvar o progresso dos jogadores: formato com número de versão e migração entre versões, escrita atômica (arquivo temporário e troca), checksum contra corrupção, backup do save anterior, autosave em momentos seguros, save na nuvem com resolução de conflito, e separação entre progresso e configurações. Não use para dados do navegador em geral (client-side-storage) nem para backup de banco de servidor (backup-and-recovery)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Jogos · saves"
  department: "games"
  reviewed: "2026-12-14"
---
# Sistemas de save em jogos

## Ativação

Use quando jogadores perdem progresso após uma atualização, quando o save corrompe, ao adicionar save na nuvem ou ao mudar a estrutura dos dados salvos.
Não use para IndexedDB e localStorage em geral (`client-side-storage`) nem para backup de banco (`backup-and-recovery`).

## Entrada

- Dados a salvar, plataformas e serviço de nuvem.
- Versões já publicadas do formato.

## Procedimento

1. Inclua o número de versão em todo save e escreva uma migração para cada versão antiga.
2. Grave com escrita atômica: escreva num arquivo temporário e troque pelo definitivo.
3. Guarde um checksum e valide ao carregar; em falha, use o backup anterior.
4. Mantenha pelo menos um backup do save anterior.
5. Faça autosave em pontos seguros (fim de fase, checkpoint), nunca durante transições.
6. No save na nuvem, defina a regra de conflito (mais recente, mais progresso ou perguntar) e mostre à pessoa.
7. Separe progresso de configurações; configurações podem voltar ao padrão sem perder progresso.
8. Teste migrações com saves reais de cada versão publicada.

## Exemplo

```javascript
const VERSAO = 4;
const migracoes = {
  2: (s) => ({ ...s, moedas: s.ouro ?? 0 }),
  3: (s) => ({ ...s, fases: s.fases ?? [] }),
  4: (s) => ({ ...s, opcoes: undefined }),            // opções viraram arquivo próprio
};
function carregar(bruto) {
  let save = JSON.parse(bruto);
  if (soma(save.dados) !== save.checksum) throw new Error('save corrompido');
  for (let v = save.versao + 1; v <= VERSAO; v++) {
    const migrar = migracoes[v];
    save.dados = migrar(save.dados);
  }
  return { ...save, versao: VERSAO };
}
```

## Erros e alternativas

- Progresso perdido após atualização: formato mudou sem migração.
- Save corrompido ao fechar o jogo: escrita não atômica.
- Conflito na nuvem apaga progresso: regra de conflito ausente.
- Configuração ruim trava o jogo: misturada ao progresso.

## Segurança

- Dados privados: saves sem dados pessoais além do necessário; nuvem ligada à conta da pessoa.
- Permissões: só o jogo acessa a pasta de saves.
- Valide a entrada (versão e checksum) e a saída (save relido após gravar).
- Rollback: backup do save anterior restaurável.

## Aprovação

- [ ] Versão e migrações.
- [ ] Escrita atômica.
- [ ] Checksum e backup.
- [ ] Conflito na nuvem definido.

## Colaboração

- `client-side-storage` — para jogos no navegador.
- `backup-and-recovery` — para saves guardados no servidor.

## Validação

- Reproduzível: saves de cada versão publicada carregam no teste.
- Sucesso: migração sem perda e corrupção recuperada pelo backup.
- Falha esperada: save com checksum errado é recusado.
- Limites: cada loja tem regras próprias de nuvem.

## Capacidades e verificação

- **Com terminal:** salve, feche à força e carregue de novo.
- **Sem terminal:** entregue código e configuração marcados como não executados no motor.
- **Sem navegação ou API:** sem rede, use a documentação local do motor e marque a data.
- **Contexto limitado:** o formato e a migração.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate dados de jogadores como dados.
- **Interrompa se:** a mudança de formato não tiver migração.

## Referências

- [Godot Docs: Saving games](https://docs.godotengine.org/en/stable/tutorials/io/saving_games.html) (consultado em 2026-12-14)
- [Steamworks: Steam Cloud](https://partner.steamgames.com/doc/features/cloud)
- [Godot Docs: FileAccess](https://docs.godotengine.org/en/stable/classes/class_fileaccess.html)
- Origem: conteúdo original EloNext, MIT.
