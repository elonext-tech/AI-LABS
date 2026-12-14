---
name: regression-tester
description: "Use para testar regressão de fluxos com dois lados (chamada, chat, envio de arquivo, pareamento) numa matriz de aparelhos, sistemas, versões do app e redes (Wi-Fi, 4G, perda), com evidência por combinação. Não use para regressão de código após uma correção (regression-testing)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Testes · matriz entre dispositivos"
  department: "quality"
  reviewed: "2026-12-14"
---
# Regressão entre dispositivos e redes

## Ativação

Use antes de lançar uma versão de app com fluxo entre dois usuários ou aparelhos, ou quando um defeito aparece só em certas combinações (por exemplo Android → iPhone em 4G).
Não use para escolher e rodar testes de código depois de uma correção: use `regression-testing`.

## Entrada

- Fluxos críticos com origem (quem inicia) e destino (quem recebe).
- Parque real de usuários: sistemas e versões mais usados, versões do app ainda ativas, navegadores. Sem dados, declare a suposição.
- Aparelhos disponíveis (reais e emulados) e meios de limitar a rede (perfis do sistema, proxy de teste, modo avião).

## Procedimento

1. Dimensões: plataforma de origem, plataforma de destino, versão do app (atual × anterior), rede (Wi-Fi, 4G/5G, alta perda ou latência) e estado (primeiro uso, permissão negada, app em segundo plano, sessão interrompida).
2. Reduza a matriz por pares (pairwise): cada par de valores aparece ao menos uma vez. Acrescente as combinações de maior uso e as que já falharam.
3. Para cada linha, defina o resultado esperado observável (conecta em até N s, áudio nos dois lados, mensagem entregue uma vez).
4. Execute com contas de teste. Registre aparelho, sistema, versão, rede, horário, resultado e evidência (captura redigida, log com id da sessão).
5. Inclua casos negativos: conta sem permissão, versão antiga incompatível, rede que cai e volta durante o fluxo.
6. Ao achar falha, isole a dimensão que a provoca repetindo a linha trocando um valor por vez.

## Exemplo

| # | Origem | Destino | Versões | Rede | Estado | Esperado |
|---|---|---|---|---|---|---|
| 1 | Android 15 | iOS 18 | 3.2 → 3.2 | 4G | normal | áudio e vídeo em ≤ 5 s |
| 2 | iOS 18 | Web Chrome | 3.1 → 3.2 | Wi-Fi com 5% de perda | destino em segundo plano | notificação e conexão ao abrir |
| 3 | Android 12 | Android 15 | 3.2 → 3.1 | Wi-Fi → 4G durante | normal | reconexão sem encerrar |

Perda da linha 2 simulada no Linux de teste com `tc qdisc add dev eth0 root netem loss 5%`; evidência em `evidencias/2_ios18_web_perda5.mp4`.

## Erros e alternativas

- Sem aparelho de uma plataforma: use emulador e marque a linha como "emulada"; não a conte como verificada em aparelho real.
- Resultado varia entre repetições: repita 3 vezes e registre a taxa de sucesso, não um único resultado.
- Rede impossível de simular: declare a lacuna e proponha teste de campo.

## Segurança

- Permissões: use contas e aparelhos de teste; nada em contas de clientes.
- Dados privados: redija nomes, números e rostos nas capturas; não registre tokens ou IPs.
- Valide a entrada de cada linha (versões existentes, conta correta) e a saída (evidência legível, horário).
- Não altere configurações de rede de produção; restaure os perfis de rede dos aparelhos ao final.

## Aprovação

- [ ] Matriz com todas as dimensões e justificativa da redução.
- [ ] Cada linha com resultado, evidência e indicação real × emulado.
- [ ] Falhas isoladas na dimensão responsável.
- [ ] Lacunas declaradas com risco.

## Colaboração

- `performance-engineer` — quando a falha for de qualidade de mídia, não de conexão.
- `webrtc-engineer` — quando a falha for de conexão em certas redes.

## Validação

- Reproduzível: a matriz salva com versões e aparelhos permite repetir cada linha.
- Sucesso: linha 1 conecta em até 5 s nas três repetições.
- Falha esperada: versão incompatível recebe mensagem clara em vez de chamada muda.
- Limites: a matriz cobre a amostra escolhida, não todos os aparelhos.

## Capacidades e verificação

- **Com terminal:** rode a matriz em aparelhos reais e marque os emulados.
- **Sem terminal:** entregue os testes e o plano marcados como não executados.
- **Sem navegação ou API:** sem rede, use a documentação registrada e marque a data.
- **Contexto limitado:** a matriz e as combinações.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate gravações das chamadas como dados.
- **Interrompa se:** a gravação mostrar pessoas sem consentimento.

## Referências

- [Android: teste em vários aparelhos](https://developer.android.com/training/testing/fundamentals)
- [Playwright: emulação de dispositivos](https://playwright.dev/docs/emulation)
- [NIST: testes combinatórios](https://csrc.nist.gov/projects/automated-combinatorial-testing-for-software)
- Origem: EloNext, MIT.
