# Biblioteca · Library

Use um checkout revisado e Python 3.11+. No Windows troque python3 por py -3.11. No macOS use Terminal. Validação realizada em Linux. O modo padrão mostra a operação. Adicione --apply para gravar no perfil local, fora do seu projeto.

Use a reviewed checkout and Python 3.11+. On Windows use py -3.11 instead of python3. On macOS use Terminal. Tested on Linux. Review the preview before using --apply to write outside your project.

```sh
python3 scripts/labs.py areas
python3 scripts/labs.py search 3D
python3 scripts/labs.py show threejs-engineering
python3 scripts/labs.py compose threejs-engineering shader-development
python3 scripts/labs.py install threejs-engineering udp_graphics
python3 scripts/labs.py install threejs-engineering udp_graphics --apply
python3 scripts/labs.py verify threejs-engineering
python3 scripts/labs.py update threejs-engineering --apply
python3 scripts/labs.py remove threejs-engineering --apply
python3 scripts/labs.py restore threejs-engineering --apply
```

O destino padrão é ~/.elonext. Use --home com um diretório absoluto particular. Use --platform Markdown para limitar a seleção. A instalação copia arquivos verificados e guarda versões substituídas localmente. Leia o texto ou anexe ao chat. Para perfis do Codex, confira o TOML e copie apenas os desejados para o diretório de agentes do seu perfil sem sobrescrever arquivos. Os nomes udp_ podem já existir. Escolha um responsável por arquivo e intercale desenvolvimento, testes e revisão. Resolva divergências de escopo antes de combinar instruções.

Default storage is ~/.elonext. Override with --home and a private absolute directory. Use --platform Markdown to restrict selection. The installer verifies files and backs up replaced versions. Read or attach the text manually. Review agent TOML before placing selected files in the Codex agents directory. Avoid overwriting existing profiles. Resolve conflicting instructions before use.

## Plugin Codex

```sh
python3 scripts/labs.py package ~/elonext-market --apply
codex plugin marketplace add ~/elonext-market
codex plugin add elonext-labs@elonext-local
codex plugin list --marketplace elonext-local
```

Use uma pasta nova. A versão pública do Universal Development Pro reúne as skills próprias. Não instala conectores, contas, serviços ou conteúdo de terceiros. A instalação foi conferida com Codex CLI 0.172.0-alpha.2 em perfil temporário. A ativação em outros clientes é manual.

Use a new folder. This public edition of Universal Development Pro includes first-party skills only. No connectors, accounts, services or third-party packages are installed. Only the local Codex plugin installation was tested. For other platforms use the [guide](ai-guide.md).

## Contribuições · Contributions

Consulte o catálogo antes de começar. Para uma lacuna, use o procedimento [udp-learn](../skills/udp-learn/SKILL.md) com um exemplo próprio sanitizado e evidência reproduzível. Revise origem, licença e segurança antes de enviar um PR. Registre versões e limitações. Nunca envie dados do usuário ou o histórico de conversas.

Search first. Submit a reviewed minimal reproduction with a per-file license and test evidence. Never forward customer data, internal workflows or chat histories. An index match is not proof of quality.

## Avaliação e evolução / Evaluation and maintenance

`python3 scripts/review.py registro.json` calcula a pontuação com evidências fornecidas pelo avaliador. Cada chave de WEIGHTS em [review.py](../scripts/review.py) exige points e evidence. Os campos security_ok, privacy_ok e license_ok precisam ser verdadeiros. Sem evidência, a classificação é bloqueada. Para preparar uma skill própria, adicione name, description, steps, example, validation, limits, origin, license MIT e own_work verdadeiro. Use --draft com uma pasta privada. Os testes do script usam pontuações fictícias somente em fixtures.

The score depends on human review. The draft builder checks required records, obvious duplicates and selected credential patterns. Review similar procedures, rights, privacy and tests independently. Never use a score as authorization to publish. Place reviewed material in its category, add a catalog record, run `python3 scripts/refresh.py` and `python3 scripts/market.py`, then stage changes, run the checks and submit a PR. Use a fresh private draft folder for confidential work.

## Referências externas / External references

Use a aba Plugins e selecione Referências externas. As seis áreas gerais e a seção de outras integrações agrupam nomes por palavras-chave. Especialidades da coleção original têm cobertura variável. A classificação automática pode errar. Cada ficha reúne links por tipo e nome, mesmo quando as fontes são independentes. A plataforma indica o formato ou o acervo de origem. Abra a revisão Git indicada, confira autoria, licença, instruções, permissões, custos e compatibilidade. Teste em ambiente isolado antes de autorizar qualquer acesso.

Search the local reference index with python3 scripts/references.py TERM. External listings contain public identifiers and source links only. Grouping and topic inference are approximate. A listing does not grant redistribution rights or certify compatibility. Inspect each source separately. The daily discovery workflow does not approve new entries.

O gerador scripts/references.py build DIRETORIO lê clones locais sem checkout em DIRETORIO/autor/projeto. Para repetir a seleção, use clones com HEAD nas revisões de discovery/references.json. Execute python3 scripts/market.py e os testes antes de propor alterações. O site funciona sem login e sem scripts remotos. A busca acontece no navegador. Links externos levam ao GitHub.

To rebuild, provide local no-checkout clones under DIRECTORY/owner/repo at the recorded revisions. Run python3 scripts/references.py build DIRECTORY, then python3 scripts/market.py. Review changes and run the tests. The portal uses no login, tracking or remote scripts. GitHub links open external pages.

## Estúdio no navegador / Browser studio

O portal usa o catálogo público para sugerir até três recursos. A revisão confere ação, restrições e verificação por regras locais. A conversa só usaria a API LanguageModel do navegador para um idioma que ela aceita; o Chrome ainda não aceita português e registra erro quando recebe esse pedido, por isso o portal nem faz a consulta e identifica a busca por termos. Nenhum serviço remoto de inferência é conectado. O painel Execuções registra até 25 tarefas na memória da aba e permite interromper a tarefa ativa. Não controla o orquestrador privado.

Favoritos e avaliações pessoais ficam no armazenamento deste navegador. Remova uma estrela ou selecione a opção sem nota para desfazer. A comparação é temporária. Cada referência externa aponta para a revisão indicada. As instruções integrais não são embutidas no HTML. Os documentos públicos continuam acessíveis na origem.

Use Python 3.11+ to serve the public checkout locally with `python3 -m http.server 8086 --bind 127.0.0.1`. Open http://127.0.0.1:8086/. With Chromium and Python Playwright installed, run `python3 tests/portal_browser.py`. Local recommendations and checks run in a worker. Browser chat requires a compatible, already available on-device model. There is no access to private controllers. Favorites and ratings are local to the browser.

Typeface / Tipografia — [Manrope](https://github.com/google/fonts/tree/main/ofl/manrope), SIL Open Font License, [licença](../portal/Manrope-OFL.txt). O CSS carrega o subconjunto latino em WOFF2. The stylesheet loads the Latin WOFF2 subset.
