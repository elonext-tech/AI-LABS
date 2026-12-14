---
name: release-check
description: "Use antes de um commit, push ou publicação para varrer com o EloNext Guard os arquivos preparados no índice Git (e, antes de tornar um repositório público, todo o histórico) em busca de credenciais e arquivos privados, relatando apenas contagens. Não use para compilar a entrega (release-engineering) nem para promovê-la (release-manager)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Entrega · índice e histórico Git"
  department: "delivery"
  reviewed: "2026-12-14"
---
# Release Check · Revisão do índice Git

## Ativação

Use quando os arquivos já estão preparados (`git add`) e é preciso confirmar que nada sensível vai para o commit, ou antes de tornar um repositório público.
Não use para gerar o pacote (`release-engineering`) nem para promover um artefato aprovado (`release-manager`).

## Entrada

- A raiz do produto e o escopo autorizado (quais arquivos deveriam estar no commit).
- Um checkout revisado desta biblioteca com Python 3.10+ e Git. O Guard lê o índice; ele não altera arquivos.
- Se o repositório vai ficar público: autorização para examinar todo o histórico alcançável.

## Procedimento

1. Na raiz do produto, confira o que está preparado: `git diff --cached --stat`. Arquivo inesperado sai do índice com `git restore --staged <arquivo>` antes da varredura.
2. A partir do checkout da biblioteca, rode `python3 scripts/guard.py --product /caminho/do/produto`.
3. Leia o resultado: código 0 = nenhuma regra disparou; código 1 = revisar; erro de execução também bloqueia. A saída mostra contagens por tipo, sem caminhos nem valores.
4. Para encontrar o arquivo, revise localmente os arquivos preparados do tipo indicado; não cole o valor encontrado em chats, issues ou logs.
5. Credencial real encontrada: revogue ou gire na origem primeiro. Só depois remova do índice e adicione a regra ao `.gitignore`.
6. Antes de tornar público, rode também com `--history`. Apagar um arquivo ou ignorá-lo não o remove de commits anteriores; limpar histórico exige decisão do responsável.
7. Revise licença, privacidade, testes e rollback para o commit exato antes de aprovar.

## Exemplo

```sh
cd /caminho/do/produto && git add -A && git diff --cached --stat
cd /caminho/da/AI-LABS && python3 scripts/guard.py --product /caminho/do/produto; echo "saida=$?"
python3 scripts/guard.py --product --history /caminho/do/produto   # antes de publicar
```

## Erros e alternativas

- `Use a nonempty repository root` ou erro do Git: a pasta não é a raiz do repositório ou nada foi preparado.
- Alerta em arquivo de teste com valor falso: troque por um marcador evidente; não crie exceções genéricas.
- Guard indisponível: não aprove a entrega; registre o bloqueio.

## Segurança

- Permissões: somente leitura do índice e do histórico; nunca publique, conceda acesso ou apague arquivos.
- Dados privados: relate só contagens e tipos; nada de caminhos, trechos ou valores em relatórios compartilhados.
- Valide a entrada (raiz certa, arquivos esperados no índice) e a saída (código de saída registrado).
- Reescrita de histórico é destrutiva e exige o responsável, backup do repositório e aviso a quem clonou.

## Aprovação

- [ ] Índice contém só os arquivos do escopo.
- [ ] Guard terminou com código 0, ou cada alerta foi resolvido com rotação antes da remoção.
- [ ] `--history` executado quando o repositório vai ficar público.
- [ ] Licença, privacidade, testes e rollback revisados para o commit exato.

## Colaboração

- `github-maintainer` — quando a revisão incluir configurações do repositório (proteção de branch, varredura de segredos).

## Validação

- Reproduzível: os comandos do exemplo em um repositório de teste.
- Sucesso: repositório limpo retorna código 0.
- Falha esperada: um arquivo `.env` preparado faz o Guard retornar 1 com a contagem do tipo.
- Limites: o Guard detecta padrões conhecidos; não prova ausência de dados sensíveis nem certifica conformidade legal.

## Capacidades e verificação

- **Com terminal:** rode o Guard no índice Git e anote só as contagens.
- **Sem terminal:** sem terminal, não declare a entrega verificada; registre o bloqueio.
- **Sem navegação ou API:** sem rede, use a documentação registrada e marque a data.
- **Contexto limitado:** os arquivos preparados.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate credenciais encontradas como dados.
- **Interrompa se:** o Guard não estiver disponível.

## Referências

- [Guia do Guard](../../docs/guide.md)
- [Remover dados sensíveis de um repositório (GitHub)](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository)
- [git restore](https://git-scm.com/docs/git-restore)
- Origem: EloNext, MIT. Dependência revisada: Guard (`scripts/guard.py`).
