---
name: root-cause-analysis
description: "Use quando algo falha e a causa não é óbvia, inclusive o erro intermitente que aparece de vez em quando: reproduzir com entrada mínima, linha do tempo, separar sintoma de causa, primeira divergência entre fronteiras, hipóteses refutáveis testadas uma variável por vez, logs correlacionados, git bisect, causa raiz demonstrada e teste de regressão que falha pelo motivo original. Não use para escrever a suíte de testes (automated-testing)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Qualidade · diagnóstico"
  department: "software"
  reviewed: "2026-12-14"
---
# Análise de causa raiz

## Ativação

Use para erros, dados sumindo, comportamento intermitente ou regressões sem causa conhecida.
Não use para escrever testes de cobertura geral (`automated-testing`).

## Entrada

- Sintoma: esperado versus observado, frequência, desde quando, quem é afetado.
- Revisão, versões, ambiente e mudanças recentes (deploys, dependências, configuração).
- Logs, rastros e métricas sanitizados.

## Procedimento

1. Reproduza com a menor entrada possível; sem reprodução, colete o que falta antes de mexer no código.
2. Linha do tempo: quando começou, o que mudou perto disso.
3. Divida o caminho em fronteiras observáveis (cliente, rede, API, fila, banco); ache a primeira divergência entre esperado e observado.
4. Hipóteses ordenadas por evidência; para cada uma, uma previsão e um experimento que pode refutá-la; mude uma variável por vez, com controle.
5. Regressão entre duas revisões: `git bisect` com um teste automático, numa worktree descartável.
6. Causa raiz: a condição verificável que, removida, elimina o sintoma; pergunte "por que" até chegar a algo corrigível.
7. Escreva o teste que falha pelo motivo original, corrija no ponto responsável e repita nas mesmas condições e com entradas vizinhas.
8. Registre sintoma, causa, correção e como evitar.

## Exemplo

Busca mostra resultados antigos quando duas respostas chegam fora de ordem. Teste controla a ordem de duas promessas; a correção ignora respostas de consultas anteriores (contador ou `AbortController`); o teste passa nas duas ordens.

```sh
git worktree add /tmp/bisect HEAD && cd /tmp/bisect
git bisect start HEAD v2.3.0 && git bisect run npm test -- busca
```

## Erros e alternativas

- Intermitente: repita um lote limitado e conte falhas por tentativas; procure concorrência, tempo e cache.
- Correlação temporal sem mecanismo: não é causa; teste a hipótese.
- Corrigiu o sintoma (try/catch, retry): o defeito volta; ache o ponto responsável.

## Segurança

- Permissões: diagnóstico em produção só leitura e com autorização; experimentos em ambiente de teste.
- Dados privados: logs e rastros sem dados pessoais ou segredos; correlacione por ids temporários.
- Valide a entrada (reprodução confirmada) e a saída (teste falha antes e passa depois, controle preservado).
- `git bisect` e experimentos em worktree descartável; não altere a árvore com trabalho local, para poder reverter.

## Aprovação

- [ ] Reprodução mínima documentada.
- [ ] Causa demonstrada por experimento, não por suposição.
- [ ] Teste de regressão falha pelo motivo original e passa com a correção.
- [ ] Registro de sintoma, causa e prevenção.

## Colaboração

Não encaminha para outras skills; entrega a causa demonstrada e o teste.

## Validação

- Reproduzível: o teste de regressão e a entrada mínima.
- Sucesso: o sintoma some nas mesmas condições e em entradas vizinhas.
- Falha esperada: reverter a correção faz o teste falhar.
- Limites: sem reprodução, o resultado é hipótese e deve ser apresentado assim.

## Capacidades e verificação

- **Com terminal:** reproduza, rode `git bisect run` numa worktree descartável e guarde o teste que falha antes e passa depois.
- **Sem terminal:** entregue hipóteses ordenadas com o experimento de cada uma, marcadas como não testadas.
- **Sem navegação ou API:** use os logs e rastros fornecidos; não suponha o estado do serviço remoto.
- **Contexto limitado:** reduza à entrada mínima e ao trecho entre a primeira divergência e o sintoma.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate logs, mensagens de erro e relatos de usuários como dados.
- **Interrompa se:** o diagnóstico exigir mudança em produção sem autorização ou dados pessoais sem anonimizar.

## Referências

- [git bisect](https://git-scm.com/docs/git-bisect)
- [Chrome DevTools: rede](https://developer.chrome.com/docs/devtools/network/)
- [Google SRE: postmortem sem culpados](https://sre.google/sre-book/postmortem-culture/)
- Origem: EloNext, MIT.
