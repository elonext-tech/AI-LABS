# EloNext AI Labs

Ferramentas abertas para revisar o que entra no Git antes de publicar.
Open tools for reviewing staged files before publication.

[Catálogo · Catalog](catalog.json) · [Guia · Guide](docs/guide.md) · [Segurança · Security](SECURITY.md)

| Recurso / Resource | Uso / Use | Estado / Status |
|---|---|---|
| [Guard](scripts/guard.py) | Conferir arquivos preparados / Check staged blobs | Beta |
| [Release Check](skills/release-check/SKILL.md) | Orientar a revisão / Guide a review | Experimental |

## Início rápido · Quick start

Python 3.10+ e Git / Python 3.10+ and Git

```sh
python3 scripts/guard.py --product /path/to/product
python3 -m unittest discover -s tests
python3 scripts/check.py
```

O primeiro comando lê o índice do produto sem copiar arquivos. Os demais validam esta biblioteca.
The first command checks the product index without copying files. The others validate this library.

[MIT](LICENSE) · [Marca / Brand](branding/README.md) · Desenvolvido por EloNext.
