---
name: game-balancing-economy
description: "Use para balancear dificuldade e economia de jogos: curva de dificuldade e de progressão, economia com fonte e dreno de moedas, planilha de parâmetros, simulação antes de lançar, telemetria por fase, ajustes por configuração remota, e cuidado com compras e caixas de recompensa conforme a lei. Não use para compras dentro do app em si (in-app-purchases) nem para testes com jogadores (playtesting-analytics)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Jogos · balanceamento"
  department: "games"
  reviewed: "2026-12-14"
---
# Balanceamento e economia de jogos

## Ativação

Use quando o jogo fica fácil demais no começo e impossível depois, quando as moedas inflacionam, ao definir preços e recompensas ou ao ajustar dificuldade sem nova versão.
Não use para integrar a loja (`in-app-purchases`) nem para conduzir playtests (`playtesting-analytics`).

## Entrada

- Sistemas de progressão, moedas e recompensas.
- Dados de telemetria e metas de tempo por fase.

## Procedimento

1. Desenhe a curva de dificuldade e de progressão: tempo esperado por fase, picos e respiros.
2. Mapeie a economia: toda fonte (recompensas) e todo dreno (gastos) de cada moeda.
3. Mantenha os parâmetros numa planilha ou arquivo de dados versionado, não no código.
4. Simule a economia (jogador médio, casual, dedicado) antes de lançar; procure inflação e muros.
5. Meça com telemetria: tempo, mortes e saldo de moedas por fase.
6. Ajuste por configuração remota e compare grupos antes de aplicar a todos.
7. Compras e caixas de recompensa seguem as regras das lojas e da lei local; revisão humana para chances e preços.
8. Registre cada mudança de balanceamento com motivo e resultado.

## Exemplo

```python
# simulação simples: saldo de moedas por dia para três perfis
perfis = {"casual": 20, "medio": 45, "dedicado": 120}   # minutos por dia
ganho_por_min, gasto_upgrade = 12, 900
for nome, minutos in perfis.items():
    saldo, upgrades = 0, 0
    for dia in range(30):
        saldo += minutos * ganho_por_min
        while saldo >= gasto_upgrade * (1 + 0.15 * upgrades):
            saldo -= gasto_upgrade * (1 + 0.15 * upgrades); upgrades += 1
    print(nome, upgrades, round(saldo))
```

## Erros e alternativas

- Moedas inflacionadas: fontes crescem e drenos não.
- Muro na fase 7: curva com salto sem preparação.
- Ajuste exige nova versão: parâmetros no código.
- Reclamação sobre chances: probabilidades não divulgadas.

## Segurança

- Dados privados: telemetria agregada e sem identificar pessoas.
- Permissões: configuração remota com acesso restrito e histórico.
- Valide a entrada (parâmetros e simulação) e a saída (métricas por fase após a mudança).
- Rollback: configuração anterior restaurável na hora.

## Aprovação

- [ ] Curva desenhada.
- [ ] Fontes e drenos mapeados.
- [ ] Simulação feita.
- [ ] Regras de compras revisadas por pessoa.

## Colaboração

- `playtesting-analytics` — para dados reais de jogadores.
- `in-app-purchases` — para a loja.

## Validação

- Reproduzível: simulação com os mesmos parâmetros gera o mesmo resultado.
- Sucesso: tempo por fase e saldo dentro das metas.
- Falha esperada: parâmetro que cria inflação aparece na simulação.
- Limites: simulação não substitui comportamento real.

## Capacidades e verificação

- **Com terminal:** simule a economia por sessões e compare fontes e drenos.
- **Sem terminal:** entregue código e configuração marcados como não executados no motor.
- **Sem navegação ou API:** sem rede, use a documentação local do motor e marque a data.
- **Contexto limitado:** a curva e as tabelas.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate dados de progressão como dados.
- **Interrompa se:** as probabilidades não puderem ser divulgadas.

## Referências

- [Unity Gaming Services: Introduction to resources in Economy](https://docs.unity.com/ugs/en-us/manual/economy/manual/item-types) (consultado em 2026-12-14)
- [Unity Gaming Services: Add a currency to your game](https://docs.unity.com/ugs/manual/economy/manual/add-currency)
- [Unity Analytics: Funnels](https://docs.unity.com/ugs/manual/analytics/manual/Funnels)
- Origem: conteúdo original EloNext, MIT.
