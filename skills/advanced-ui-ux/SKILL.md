---
name: advanced-ui-ux
description: Use para corrigir navegação, formulários e recuperação de erros. Ative quando usuários abandonam uma tarefa, perdem dados ou encontram estados ambíguos.
---

# Fluxos e interação

## Ferramentas

Navegador com painel Network, teclado e Playwright para repetir as ações.

## Procedimento

1. Defina o usuário, o objetivo e o resultado verificável. Registre o percurso atual e os pontos em que a próxima ação não é clara.
2. Desenhe as transições entre vazio, edição, envio, sucesso, falha e nova tentativa. Associe cada transição a um evento e ao destino do foco.
3. Implemente uma ação principal por decisão. Preserve dados não sensíveis após erro recuperável, associe erros ao campo e impeça reenvio enquanto a operação estiver em curso.
4. Em dados de teste, interrompa a conexão durante o envio. Restaure a rede, tente novamente e confira quantas gravações ocorreram. Repita com teclado e navegação de volta.

## Verificação e recuperação

**Aprovação** — A tarefa termina com resultado inequívoco, sem envio duplicado, foco perdido ou dados descartados sem aviso.

**Se falhar** — Registre estado, ação e resposta. Isole a transição quebrada e repita também as transições vizinhas.

**Limite** — Uma resposta HTTP bem-sucedida não comprova que a gravação persistiu. Verifique a leitura posterior quando aplicável.

## Referências oficiais

[WAI — mensagens em formulários](https://www.w3.org/WAI/tutorials/forms/notifications/) · [MDN — History](https://developer.mozilla.org/en-US/docs/Web/API/History_API)
