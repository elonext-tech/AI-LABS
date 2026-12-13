# Contribuir com o EloNext AI Labs

[English](CONTRIBUTING.en.md)

## Escolha uma mudança

Consulte as [issues](https://github.com/elonext-tech/AI-LABS/issues), os [PRs](https://github.com/elonext-tech/AI-LABS/pulls) e o [catálogo](docs/catalog.md). Procure duplicidades por finalidade. Combine o escopo antes de iniciar uma mudança ampla. Siga o [código de conduta](CODE_OF_CONDUCT.md).

- Para um bug comum, informe revisão, plataforma, passos mínimos, resultado esperado e observado. Use dados fictícios. Encaminhe suspeitas de vulnerabilidade conforme a [política de segurança](SECURITY.md).
- Para uma funcionalidade, descreva o usuário, a tarefa, alternativas, impacto na compatibilidade e um critério verificável de conclusão.

## Ambiente e organização

Use Git, Python 3.11 ou superior e uma cópia revisada da branch `main`. Consulte o [README](README.md) e o [guia local](docs/library.md). No Windows, use `py -3.11 -X utf8` se essa versão estiver instalada. Confira o estado da cópia e procure recursos antes de instalar algo.

```sh
git status --short
python3 scripts/labs.py search 3D
```

Crie uma branch curta por assunto, como `docs/catalog-guide` ou `fix/mobile-tabs`. Escreva commits pequenos com verbo e objeto. Preserve alterações alheias e defina como reverter a mudança.

- Coloque procedimentos em `skills/<nome>/SKILL.md`, perfis TOML em `agents/` e manifestos em `plugins/`. Registre recursos no [catálogo](catalog.json) com autoria, versão, licença, dependências e hash.
- Mantenha ferramentas em `scripts/`, o controlador em `orchestration/` e regressões em `tests/`. Siga o estilo do módulo, use UTF-8 explícito, valide entradas e trate falhas sem registrar dados sensíveis.
- Edite o modelo `scripts/market.html` e os recursos em `portal/`. Atualize a documentação em ambos os idiomas e o [histórico](CHANGELOG.md) para mudanças relevantes.

## Responsabilidade e procedência

Quem envia a contribuição deve revisar cada linha, inclusive saídas de IA, testar o comportamento e confirmar direitos de distribuição. Descreva no PR as partes geradas e a validação humana. Um agente não pode aprovar o próprio trabalho. Siga [AGENTS.md](AGENTS.md) e mantenha uma pessoa responsável pela contribuição.

Nunca transfira para este ou outro repositório público skills proprietárias, prompts privados, memória de trabalho, configurações internas, dados pessoais ou de clientes, credenciais ou propriedade intelectual confidencial. Use exemplos independentes autorizados. Preserve APIs, dados e comportamento dos produtos existentes.

Justifique dependências novas. Registre origem, revisão imutável, integridade, permissões e licenças diretas e transitivas. Verifique manutenção e alertas conhecidos. Teste isoladamente antes de incorporar. Preserve os [avisos](THIRD_PARTY_NOTICES.md) e a proveniência em `upstream/`. Sem autorização clara, mantenha apenas uma referência permitida.

## Validação e revisão

Depois de revisar os arquivos de origem alterados, use `python3 scripts/refresh.py` somente se precisar atualizar hashes em `catalog.json`. Para mudanças no catálogo ou portal, `python3 scripts/market.py` regrava `index.html` e `docs/catalog.md`. Confira os arquivos gerados.

Prepare apenas os arquivos pretendidos no índice Git. Na raiz, execute as verificações abaixo. A suíte usa arquivos temporários.

```sh
git diff --cached --check
git diff --cached
python3 -m unittest discover -s tests
python3 scripts/check.py
python3 .github/verify.py
```

Inclua regressões para correções. Para interfaces, teste teclado, foco, contraste, zoom e telas pequenas. Compare tamanho transferido e tempo de interação nas mesmas condições. Consulte os [testes de navegador](tests/portal_browser.py) e informe quais dispositivos foram simulados.

Abra um PR com objetivo, issue relacionada, arquivos afetados, riscos, evidências, limitações e reversão. Solicite revisão independente. Antes de aprovar, confirme testes pertinentes, compatibilidade, privacidade, licenças e resolução dos comentários. Bloqueie a entrega se faltar autorização ou houver falha grave pendente.
