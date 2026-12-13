# Guard e Release Check

## Português

Clone a biblioteca e confira a revisão aprovada. Com Python 3.10+ e Git no Linux, rode `python3 scripts/guard.py --product /caminho/do/projeto` a partir desta biblioteca após preparar o commit. A saída agrupa padrões por tipo e omite caminhos e valores. Código 0 indica ausência de alertas nas verificações executadas. Código 1 pede revisão. Erros de execução também bloqueiam a entrega. Antes de tornar um repositório público, adicione `--history` para examinar todos os commits alcançáveis: apagar um arquivo ou incluí-lo no `.gitignore` não o remove do histórico. Se houver alerta, revogue a credencial na origem antes de qualquer limpeza.

Examine em privado arquivos sensíveis, binários, links simbólicos, submódulos e arquivos acima de 4 MiB. O modo produto também sinaliza ferramentas incorporadas. O programa só lê o índice Git. Histórico, arquivos ignorados, mudanças não preparadas, segredos desconhecidos e conteúdo de imagens exigem outras verificações. Use em repositórios confiáveis. Não conceda acesso de gravação ou rede.

A skill pode ser lida manualmente. O reconhecimento automático por clientes não foi verificado. Consulte o histórico de CI para resultados por commit.

## English

Clone the library and verify the approved revision. With Python 3.10+ and Git on Linux, run `python3 scripts/guard.py --product /path/to/product` from this checkout after staging. Counts omit paths and values. Exit 0 means no rule matched. Exit 1 requires review. Execution failures also block release. Before making a repository public, add `--history` to scan every reachable commit: deleting a file or adding it to `.gitignore` does not remove it from history. If it reports a finding, revoke the credential at its source first.

Privately review sensitive files, binaries, symlinks, submodules and files larger than 4 MiB. Product mode also flags embedded tools. Only the Git index is read. Check history, ignored files, unstaged edits, unknown secrets and image contents separately. Use trusted repositories with read access only. No network is required.

Read the skill manually. Automatic client discovery remains unverified. See CI for per-commit test results.
