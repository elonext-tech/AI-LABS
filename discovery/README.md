# Pesquisa pública / Public discovery

Execute com Python 3.11 e GitHub CLI autenticado. O cache fica fora da biblioteca. Use um diretório novo para uma nova fotografia e o mesmo caminho para retomar.

```sh
python3 discovery/discover.py ~/elo-scan --pages 10 --trees
python3 discovery/discover.py ~/elo-scan --report-only
```

A API de pesquisa do GitHub entrega até 1.000 resultados por consulta. A lista prioriza até 100 repositórios por categoria por estrelas. As árvores recursivas podem ser truncadas. Caminhos não comprovam qualidade, compatibilidade ou licença. O job diário usa rotação de árvores e prepara somente propostas de metadados para revisão. O GitHub precisa permitir PRs pelo Actions. Não execute código obtido na pesquisa.

Use a new cache for a fresh snapshot. Reuse a cache to resume. GitHub Search exposes up to 1,000 matches per query. Review up to 100 ranked repositories per category. Truncated trees, license hints and filename matches are not evidence of safety. The scheduled job creates metadata proposals only and needs permission to open pull requests. Audit each file before redistribution.
