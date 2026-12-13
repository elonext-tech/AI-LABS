---
name: release-check
description: Review a trusted product Git index before publication with EloNext Guard. Use for staged changes only.
---

# Release Check · Revisão de entrega

1. Confirm the intended product root, authorized scope and staged files. Confirme a raiz, o escopo e os arquivos preparados.
2. Follow the [guide](../../docs/guide.md) from a reviewed AI Labs checkout. Use Guard in product mode with read access only. Execute o Guard em modo produto somente para leitura.
3. Stop on findings or errors. Report counts without paths or secrets. Bloqueie a entrega diante de alertas ou falhas e relate apenas contagens.
4. Review license, privacy, tests and rollback independently. Check the exact commit before approval. Confira licença, privacidade, testes e reversão para o commit exato.

Never publish, grant access or remove files. Nunca publique, conceda acesso ou remova arquivos. This check cannot certify legal compliance or inspect history. A revisão não certifica conformidade legal nem cobre o histórico.
