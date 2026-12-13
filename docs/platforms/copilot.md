# GitHub Copilot e VS Code · GitHub Copilot and VS Code

[Guia principal · Main guide](../ai-guide.md) · [VS Code instructions](https://code.visualstudio.com/docs/copilot/customization/custom-instructions) · [Copilot CLI](https://github.com/github/copilot-cli)

No editor, selecione o trecho relevante e use o chat em modo de consulta quando disponível. Confira se o cliente lê `.github/copilot-instructions.md`. No terminal, consulte `copilot --help` para a versão instalada. As superfícies podem usar contextos e permissões diferentes.

In the editor, select the relevant snippet and use ask mode where available. Check whether the client loads `.github/copilot-instructions.md`. In the terminal, consult `copilot --help` for the installed version. The interfaces may have different context and permissions.

**Pedido manual / Manual request**

> Leia a alteração selecionada e descreva em até cinco linhas o efeito para quem usa o app. Aponte um caso de entrada inválida e um caso de compatibilidade. Proponha um comentário de revisão sem publicá-lo.

> Read the selected change and describe the user impact in five lines or less. Identify an invalid input and a compatibility case. Draft a review comment without posting it.

**Aceite / Acceptance** · Confira as linhas citadas no diff e execute os testes propostos antes de aceitar sugestões. / Match quoted lines against the diff and run the proposed tests before accepting suggestions.
