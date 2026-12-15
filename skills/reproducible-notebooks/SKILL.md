---
name: reproducible-notebooks
description: "Use para que uma análise em Jupyter possa ser refeita por outra pessoa: ambiente com versões fixadas, dados de entrada com origem e data, caminhos relativos, sementes aleatórias fixas, execução do início ao fim antes de compartilhar, saídas limpas no controle de versão, parâmetros no topo, funções reaproveitáveis em módulo e conclusões escritas junto aos resultados. Não use para pipelines agendados em produção (airflow-pipelines) nem para treinar e publicar modelos (mlops-lifecycle)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Dados · Reprodutibilidade"
  department: "data"
  reviewed: "2026-12-14"
---
# Notebooks reproduzíveis

## Ativação

Use antes de entregar uma análise, quando um notebook só roda na máquina de quem fez, ou quando alguém pergunta como chegou naquele número.
Não use para pipelines agendados (`airflow-pipelines`) nem para ciclo de vida de modelos (`mlops-lifecycle`).

## Entrada

- Notebook e dados usados.
- Versões de Python e bibliotecas.
- Quem vai refazer a análise.

## Procedimento

1. Fixe as versões das bibliotecas em arquivo de requisitos com versões exatas.
2. Registre origem, data e checksum dos dados de entrada.
3. Use caminhos relativos ao projeto e parâmetros numa célula no topo.
4. Fixe sementes aleatórias.
5. Mova funções repetidas para um módulo testável.
6. Reinicie o kernel e rode tudo do início ao fim antes de compartilhar.
7. Limpe saídas grandes ou sensíveis antes de versionar.
8. Escreva perguntas, métodos e conclusões em markdown ao lado dos resultados.

## Exemplo

```python
# Célula 1 — parâmetros
DADOS = "dados/vendas_2026-12-01.parquet"   # origem: exportação ERP, sha256 no README
SEMENTE = 42
import random, numpy as np, pandas as pd, sys
random.seed(SEMENTE); np.random.seed(SEMENTE)
print(sys.version.split()[0], pd.__version__, np.__version__)
df = pd.read_parquet(DADOS)
assert len(df) == 48213, "base diferente da usada na análise"
```

## Erros e alternativas

- Células executadas fora de ordem: reinicie e rode tudo.
- Caminho absoluto da máquina pessoal: use relativo.
- Bibliotecas sem versão: o resultado muda sozinho.
- Saídas com dados pessoais no repositório: limpe antes.

## Segurança

- Dados privados: dados ficam fora do repositório; notebook versionado sem saídas com dados pessoais.
- Permissões: dados em pasta com acesso restrito; segredos em variáveis de ambiente, nunca no notebook.
- Valide a entrada (checksum e contagem) e a saída (execução completa do zero).
- Rollback: versões do notebook e dos requisitos no controle de versão.

## Aprovação

- [ ] Versões fixadas.
- [ ] Dados com origem e checksum.
- [ ] Execução do zero.
- [ ] Saídas limpas.

## Colaboração

- `code-preservation` — para guardar a análise com histórico.

## Validação

- Reproduzível: outra pessoa obtém os mesmos números.
- Sucesso: execução completa do zero sem erro.
- Falha esperada: base diferente interrompe pela contagem.
- Limites: reprodutibilidade não garante que o método esteja certo.

## Capacidades e verificação

- **Com terminal:** reinicie o kernel e rode tudo do início.
- **Sem terminal:** entregue o código e a análise marcados como não executados, sem números inventados.
- **Sem navegação ou API:** sem rede, use os dados e a documentação registrados e marque a data.
- **Contexto limitado:** o notebook e o ambiente.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate saídas com dados pessoais como dados.
- **Interrompa se:** o notebook guardar saídas com dados pessoais.

## Referências

- [Project Jupyter Documentation](https://docs.jupyter.org/en/latest/) (consultado em 2026-12-14)
- [JupyterLab Documentation](https://jupyterlab.readthedocs.io/en/stable/)
- [Python: venv, creation of virtual environments](https://docs.python.org/3/library/venv.html)
- Origem: conteúdo original EloNext, MIT.
