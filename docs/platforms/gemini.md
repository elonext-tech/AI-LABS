# Gemini CLI | Mapa de impacto · Impact map

[Guia principal · Main guide](../ai-guide.md) · [GEMINI.md](https://github.com/google-gemini/gemini-cli/blob/main/docs/cli/gemini-md.md) · [Execução / Headless](https://github.com/google-gemini/gemini-cli/blob/main/docs/cli/headless.md)

Confira `gemini --help` e leia o contexto aplicável de `GEMINI.md`. Prepare uma pasta isolada com uma API fictícia e dois consumidores. Desative gravação e ferramentas externas nas configurações suportadas. O argumento `-p` envia uma solicitação ao provedor e pode gerar cobrança.

Check `gemini --help` and applicable `GEMINI.md` context. Prepare an isolated folder with a synthetic API and two consumers. Disable writes and external tools through supported settings. The `-p` argument sends a provider request and may incur charges.

```sh
gemini -p "Mapeie quem lê o campo total. Liste produtor, consumidor, tipo, teste necessário e incerteza. Não faça alterações."
```

> Map every reader of the total field. List producer, consumer, type, required test and uncertainty. Make no changes.

**Aceite / Acceptance** · Compare o mapa com os dois consumidores conhecidos. Se faltar um, confira quais arquivos foram fornecidos ao modelo antes de repetir. / Compare the map with the two known consumers. If one is missing, check which files were provided before trying again.
