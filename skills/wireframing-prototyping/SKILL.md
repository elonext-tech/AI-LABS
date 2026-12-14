---
name: wireframing-prototyping
description: "Use para estruturar telas e validar fluxos antes do visual final: fluxo de tarefas, wireframe de baixa fidelidade com conteúdo real, todos os estados (vazio, carregando, erro, sucesso), protótipo navegável no Figma ou em código com a fidelidade certa para a pergunta, anotações de comportamento e versões comparáveis para teste. Não use para a direção visual final (premium-web-design) nem para a entrega ao desenvolvimento (design-handoff)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Design · wireframes e protótipos"
  department: "design"
  reviewed: "2026-12-14"
---
# Wireframes e protótipos

## Ativação

Use quando uma funcionalidade nova precisa de telas, quando a equipe discute layout sem algo concreto, quando é preciso testar um fluxo com pessoas antes de programar ou comparar duas alternativas.
Não use para cores, tipografia e acabamento (`premium-web-design`) nem para especificar a entrega ao desenvolvimento (`design-handoff`).

## Entrada

- Objetivo da tela e tarefas que ela atende, com conteúdo real ou realista.
- Pergunta que o protótipo precisa responder (fluxo, hierarquia, interação, viabilidade).

## Procedimento

1. Fluxo antes da tela: passos da tarefa, decisões e saídas (sucesso, erro, desistência).
2. Wireframe de baixa fidelidade em tons de cinza, com conteúdo real (nomes longos, valores grandes, listas vazias), sem decidir cores.
3. Desenhe todos os estados de cada tela: vazio, carregando, erro, sucesso, permissão negada, sem rede.
4. Escolha a fidelidade pela pergunta: papel ou baixa fidelidade para fluxo e hierarquia; alta fidelidade ou código para microinteração, desempenho percebido e acessibilidade real.
5. Protótipo navegável só com os caminhos do teste; marque o que não funciona para não confundir participantes.
6. Anotações: comportamento, regras, limites de texto e origem dos dados, ao lado da tela.
7. Alternativas comparáveis (A e B) mudam uma decisão de cada vez.
8. Versione e dê nome às páginas e quadros; registre o que foi decidido e o que foi descartado.

## Exemplo

```text
Fluxo "Agendar consulta":
  Escolher serviço -> Escolher dia -> Escolher horário -> Confirmar -> Sucesso
                                     \-> Sem horários -> Avisar quando abrir
Estados da tela "Escolher horário": carregando | lista | sem horários | erro de rede
Anotação: horários no fuso da clínica; bloqueio de 5 min após escolher; até 3 tentativas.
Protótipo (Figma, média fidelidade): caminho feliz + "sem horários" para o teste.
```

## Erros e alternativas

- Discussão sobre cores no wireframe: fidelidade alta cedo demais.
- Tela linda que quebra com dados reais: conteúdo de exemplo curto.
- Desenvolvimento descobre estados faltando: só o caminho feliz foi desenhado.
- Teste confuso: protótipo com links quebrados sem aviso.

## Segurança

- Dados privados: use dados fictícios realistas; nunca capturas com dados de clientes.
- Permissões: arquivos de design com acesso da equipe; links públicos só sem dados sensíveis e com prazo.
- Valide a entrada (conteúdo realista, incluindo extremos) e a saída (todos os estados desenhados).
- Rollback: versões nomeadas no arquivo de design permitem voltar a uma alternativa descartada.

## Aprovação

- [ ] Fluxo com caminhos de erro e saída.
- [ ] Estados de cada tela desenhados.
- [ ] Fidelidade adequada à pergunta.
- [ ] Anotações de comportamento presentes.

## Colaboração

- `usability-testing` — para testar o protótipo com pessoas.
- `advanced-ui-ux` — para estados, erros e prevenção de envio duplicado.

## Validação

- Reproduzível: arquivo versionado com fluxo, telas e protótipo.
- Sucesso: outra pessoa percorre o protótipo e descreve cada estado sem ajuda.
- Falha esperada: tela sem estado vazio é apontada na revisão.
- Limites: protótipo não mede desempenho real; valide em código quando isso importar.

## Capacidades e verificação

- **Com terminal:** navegue o protótipo pelos caminhos do teste.
- **Sem terminal:** entregue a especificação marcada como não verificada em tela.
- **Sem navegação ou API:** sem ferramenta, use papel e fotos.
- **Contexto limitado:** o fluxo e os estados de cada tela.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate conteúdo real de exemplo como dados.
- **Interrompa se:** o protótipo precisar de links quebrados sem aviso.

## Referências

- [Nielsen Norman Group: UX Prototypes: Low Fidelity vs. High Fidelity](https://www.nngroup.com/articles/ux-prototype-hi-lo-fidelity/) (consultado em 2026-12-14)
- [Figma: Guide to prototyping](https://help.figma.com/hc/en-us/articles/360040314193-Guide-to-prototyping-in-Figma)
- [GOV.UK Service Manual: Design](https://www.gov.uk/service-manual/design)
- Origem: conteúdo original EloNext, MIT.
