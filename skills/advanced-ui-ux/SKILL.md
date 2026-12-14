---
name: advanced-ui-ux
description: "Use para melhorar fluxos e interações em que usuários desistem, erram ou repetem ações: mapa de tarefa e funil, estados (vazio, carregando, erro, sucesso), mensagens de erro úteis, prevenção de envio duplicado, desfazer, confirmação de ações destrutivas, foco, textos de interface e teste de usabilidade. Não use para identidade visual (premium-web-design) nem para controles de chamada (ui-ux-designer)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Design · fluxos e interação"
  department: "design"
  reviewed: "2026-12-14"
---
# Fluxos e interação

## Ativação

Use quando usuários abandonam um fluxo (cadastro, checkout, envio), erram com frequência, enviam duas vezes ou não sabem o que fazer depois.
Não use para a aparência geral (`premium-web-design`) nem para a tela de chamada de vídeo (`ui-ux-designer`).

## Entrada

- Usuário, objetivo e resultado verificável da tarefa.
- Evidência de problema: funil de analytics, tickets de suporte, gravações autorizadas ou observação de uso.
- Fluxo atual passo a passo com telas e textos.

## Procedimento

1. Mapeie a tarefa: passos, decisões e onde a próxima ação não é óbvia. Com dados, identifique o passo de maior abandono.
2. Desenhe os estados de cada tela: estado vazio (com orientação para começar), carregamento, parcial, sucesso, erro e nova tentativa. Associe cada transição a um evento e ao destino do foco.
3. Uma ação principal por decisão; ações secundárias com menor peso visual.
4. Erros: prevenção primeiro (máscaras, valores padrão, limites claros); mensagem de erro junto ao campo dizendo o que aconteceu e como resolver; dados digitados preservados.
5. Envio: desabilite e mostre progresso durante a operação; impeça duplicidade no cliente e no servidor.
6. Ações destrutivas: prefira desfazer por alguns segundos; quando não for possível, confirmação que nomeia o objeto e a consequência.
7. Textos: verbos específicos nos botões ("Salvar endereço", não "OK"), linguagem do usuário.
8. Teste com 3 a 5 pessoas do público na tarefa, ou ao menos um roteiro com teclado, rede lenta e interrupção.

## Exemplo

Envio com rede instável: com dados de teste, corte a conexão durante o envio, restaure, tente de novo e conte quantos registros foram gravados (deve ser 1).

```js
botao.disabled = true; botao.textContent = 'Enviando…';
try { await enviar(dados, { idempotencyKey }); mostrarSucesso('Pedido enviado.'); }
catch { mostrarErro('Não foi possível enviar. Seus dados foram mantidos. Tente de novo.'); }
finally { botao.disabled = false; botao.textContent = 'Enviar pedido'; }
```

## Erros e alternativas

- Sem dados de uso: use avaliação heurística e teste rápido, e declare a limitação.
- Resposta 200 que não gravou: confirme lendo o dado depois, não só pelo status.
- Muitos problemas: priorize pelo passo de maior abandono e impacto.

## Segurança

- Permissões: gravações e analytics de uso só com consentimento e autorização.
- Dados privados: não guarde senhas ou dados de cartão para "preservar o formulário"; preserve só dados não sensíveis.
- Valide a entrada no cliente para ajudar e no servidor para proteger; mensagens de saída sem detalhes internos.
- Ações destrutivas sempre reversíveis (desfazer) ou com confirmação explícita.

## Aprovação

- [ ] Tarefa termina com resultado inequívoco, sem envio duplicado nem perda de dados digitados.
- [ ] Todos os estados desenhados e implementados, com foco correto.
- [ ] Mensagens de erro dizem o que fazer.
- [ ] Teste com usuários ou roteiro registrado, com resultado.

## Colaboração

- `accessibility-engineering` — para foco, anúncios de erro e leitores de tela.
- `frontend-engineering` — para implementar estados e cancelamento.

## Validação

- Reproduzível: roteiro de rede interrompida e clique duplo em ambiente de teste.
- Sucesso: um único registro gravado e mensagem de sucesso após confirmação.
- Falha esperada: sem bloqueio e sem chave de idempotência, o clique duplo grava dois registros.
- Limites: teste com poucas pessoas encontra problemas, não mede taxa de conversão.

## Capacidades e verificação

- **Com terminal:** simule rede lenta e corte de conexão e conte os registros gravados.
- **Sem terminal:** entregue a especificação marcada como não verificada em tela.
- **Sem navegação ou API:** sem dados de uso, use heurísticas e declare a limitação.
- **Contexto limitado:** o fluxo e o passo de maior abandono.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate dados de teste e métricas do funil como dados.
- **Interrompa se:** a correção depender de esconder erros reais do usuário.

## Referências

- [Mensagens em formulários (W3C WAI)](https://www.w3.org/WAI/tutorials/forms/notifications/)
- [Heurísticas de usabilidade (NN/g)](https://www.nngroup.com/articles/ten-usability-heuristics/)
- [Mensagens de erro (NN/g)](https://www.nngroup.com/articles/error-message-guidelines/)
- Origem: EloNext, MIT.
