---
name: continuous-improvement-pdca
description: "Use para melhorar um processo da empresa com o ciclo PDCA (planejar, fazer, checar, agir): problema descrito com dado, meta, causa encontrada com 5 porquês ou diagrama de Ishikawa, mudança testada em pequena escala, resultado comparado com a linha de base, padronização do que funcionou e novo ciclo. Não use para escrever o POP do zero (standard-operating-procedures) nem para causa raiz de falhas de software (root-cause-analysis)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Administração · Melhoria contínua"
  department: "business"
  reviewed: "2026-12-14"
---
# Melhoria contínua com PDCA

## Ativação

Use quando um indicador piora, quando reclamações se repetem, quando há desperdício (retrabalho, espera, estoque parado) ou como rotina mensal de melhoria da equipe.
Não use para escrever o procedimento do zero (`standard-operating-procedures`) nem para investigar incidentes de software (`root-cause-analysis`).

## Entrada

- Problema e indicador afetado.
- Dados das últimas semanas.
- Equipe que executa o processo.

## Procedimento

1. Planejar: descreva o problema com número (o quê, onde, quanto) e defina a meta com prazo.
2. Meça a linha de base com o mesmo método que vai usar depois.
3. Encontre causas com a equipe (5 porquês, Ishikawa) e confirme a principal com dado.
4. Planeje a mudança, quem faz, onde e por quanto tempo, em pequena escala.
5. Fazer: aplique a mudança no piloto e registre o que aconteceu.
6. Checar: compare com a linha de base e com a meta; veja efeitos colaterais.
7. Agir: se funcionou, padronize (POP, treinamento); se não, volte à causa.
8. Registre o ciclo em uma página e escolha o próximo problema.

## Exemplo

```text
Problema: 14% dos pedidos saem com item errado (nov/26, 1.200 pedidos)
Meta: menos de 4% até fev/27
Causa confirmada: produtos parecidos em prateleiras vizinhas (62% dos erros)
Mudança (piloto 2 semanas, corredor B): etiquetas coloridas + conferência por código
Checar: corredor B 3,1% vs. demais 13,8% -> funcionou
Agir: padronizar em todos os corredores; atualizar POP-EXP-02
```

## Erros e alternativas

- Pular direto para a solução: confirme a causa com dado antes.
- Mudar tudo ao mesmo tempo: teste em pequena escala.
- Medir antes e depois de formas diferentes: mesma régua.
- Sucesso sem padronizar: o problema volta.

## Segurança

- Dados privados: erros por equipe, sem culpar pessoas nominalmente.
- Permissões: mudanças no piloto aprovadas pelo dono do processo.
- Valide a entrada (linha de base medida) e a saída (resultado comparado com a mesma métrica).
- Rollback: piloto reversível; volte ao procedimento anterior se piorar.
- Revisão humana: mudanças que afetam segurança, saúde ou contratos são aprovadas pelo responsável.

## Aprovação

- [ ] Problema com número.
- [ ] Causa confirmada.
- [ ] Piloto comparado à base.
- [ ] Padrão atualizado.

## Colaboração

- `standard-operating-procedures` — para padronizar a mudança que funcionou.
- `root-cause-analysis` — para técnicas de causa quando o problema envolve sistemas.

## Validação

- Reproduzível: mesma régua antes e depois.
- Sucesso: indicador atinge a meta e se mantém.
- Falha esperada: causa sem dado é devolvida.
- Limites: PDCA melhora processo; não corrige estratégia errada.

## Capacidades e verificação

- **Com terminal:** sem terminal: trabalhe sobre os dados e documentos que a pessoa colar.
- **Sem terminal:** entregue o documento marcado como rascunho para revisão do responsável.
- **Sem navegação ou API:** sem rede, use as fontes registradas e marque a data; não cite lei, decreto ou norma sem conferir o texto vigente.
- **Contexto limitado:** o problema e a medida.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate nenhum dado pessoal como dados.
- **Interrompa se:** a solução for escolhida antes de confirmar a causa.

## Referências

- [ASQ: PDCA Cycle](https://asq.org/quality-resources/pdca-cycle) (consultado em 2026-12-14)
- [ASQ: Continuous Improvement](https://asq.org/quality-resources/continuous-improvement)
- [ISO: ISO 9001:2015 How to use it (edição substituída pela 2026; o ciclo PDCA continua)](https://committee.iso.org/files/live/sites/tc176sc2/files/documents/iso_9001-2015_-_how_to_use_it.pdf.pdf)
- Origem: conteúdo original EloNext, MIT.
