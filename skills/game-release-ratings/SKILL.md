---
name: game-release-ratings
description: "Use para publicar jogos: página da loja (Steam e outras) com capturas e requisitos reais, classificação etária (rating) por IARC, ESRB, PEGI e a classificação indicativa brasileira, build de release com versão e símbolos, revisão da loja e certificação de consoles, patch e notas de versão, e plano de lançamento com datas. Não use para lojas de apps de celular (app-store-release) nem para o pipeline de deploy web (deployment-engineering)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Jogos · lançamento de jogos"
  department: "games"
  reviewed: "2026-12-14"
---
# Lançamento e classificação de jogos

## Ativação

Use para publicar o jogo na Steam ou em outra loja, para obter classificação indicativa ou etária, ao preparar a página da loja ou ao planejar patches depois do lançamento.
Não use para Google Play e App Store em apps comuns (`app-store-release`) nem para deploy de sites (`deployment-engineering`).

## Entrada

- Lojas e países-alvo, conteúdo do jogo e data desejada.
- Contas de desenvolvedor e builds disponíveis.

## Procedimento

1. Liste lojas e países; cada um tem regras de classificação e de conteúdo.
2. Obtenha a classificação etária: IARC em lojas participantes; ESRB, PEGI e classificação indicativa (Brasil) conforme a loja e o país; respostas verdadeiras sobre o conteúdo.
3. Monte a página da loja com capturas e vídeo do jogo real, requisitos medidos e recursos de acessibilidade.
4. Gere a build de release no CI com número de versão e guarde os símbolos para depurar falhas.
5. Siga a revisão da loja e, em consoles, a certificação da plataforma, com prazo no plano.
6. Planeje patch: notas de versão claras, compatibilidade de saves e forma de voltar a build anterior.
7. Monte o plano de lançamento (anúncio, lista de desejos, demo, data) com folga para revisão.
8. Revisão humana para classificação, termos, preços e regras locais.

## Exemplo

```text
Plano de lançamento v1.0
- T-60 dias: página da loja "em breve" + lista de desejos
- T-45: questionário de classificação (IARC) + classificação indicativa
- T-30: build candidata no CI, símbolos guardados
- T-21: envio para revisão da loja
- T-7: demo e notas de versão
- T0: lançamento; patch 1.0.1 preparado para correções urgentes
```

## Erros e alternativas

- Lançamento atrasado: revisão da loja fora do plano.
- Classificação errada: questionário respondido sem conhecer o conteúdo.
- Falha sem diagnóstico: símbolos da build descartados.
- Patch quebra saves: sem teste de compatibilidade.

## Segurança

- Dados privados: contas de desenvolvedor com MFA; dados de pagamento só com responsáveis.
- Permissões: publicação por poucas pessoas, com revisão.
- Valide a entrada (build, classificação, página) e a saída (build publicada é a testada).
- Rollback: build anterior disponível para voltar na loja.

## Aprovação

- [ ] Classificação obtida.
- [ ] Página com conteúdo real.
- [ ] Build com símbolos.
- [ ] Plano com folga para revisão.

## Colaboração

- `app-store-release` — para versões de celular.
- `deployment-engineering` — para builds e versões automatizadas.

## Validação

- Reproduzível: build de release gerada pelo CI a partir de uma tag.
- Sucesso: aprovado na revisão e publicado na data.
- Falha esperada: build sem classificação não pode ser publicada.
- Limites: regras de classificação e lojas mudam e exigem revisão humana.

## Capacidades e verificação

- **Com terminal:** confira requisitos, símbolos e classificação antes do envio.
- **Sem terminal:** entregue código e configuração marcados como não executados no motor.
- **Sem navegação ou API:** sem acesso às lojas, entregue o checklist marcado como não enviado.
- **Contexto limitado:** a página da loja e a build.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate dados de compra e conta como dados.
- **Interrompa se:** a classificação for respondida sem conhecer o conteúdo.

## Referências

- [IARC: How IARC Works](https://globalratings.com/how-iarc-works/) (consultado em 2026-12-14)
- [Steamworks: Release Process](https://partner.steamgames.com/doc/store/releasing)
- [Ministério da Justiça: Classificação Indicativa, Guia Prático](https://www.gov.br/mj/pt-br/assuntos/seus-direitos/classificacao-1/guia-pratico/guia-pratico.pdf)
- Origem: conteúdo original EloNext, MIT.
