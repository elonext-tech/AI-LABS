---
name: cross-team-dependencies
description: "Use quando uma entrega depende de outra equipe: mapa de dependências (dependency) com quem entrega o quê e quando, quadro (board) visível entre equipes, contrato (contract) de interface combinado cedo, data de necessidade em vez de data de entrega desejada, sincronização (sync) curta e regular, escalonamento (escalation) com regra clara, e redução de dependências futuras desacoplando (decoupling) equipes e sistemas. Não use para dependências de código e pacotes (dependency-intelligence) nem para arquitetura de módulos (modular-design)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Gestão e publicação · dependências entre equipes"
  department: "delivery"
  reviewed: "2026-12-14"
---
# Dependências entre equipes

## Ativação

Use quando sua entrega depende de outra equipe que não responde, com várias equipes trabalhando no mesmo lançamento ou ao planejar um trimestre com trabalho compartilhado.
Não use para bibliotecas e pacotes (`dependency-intelligence`) nem para fronteiras de código (`modular-design`).

## Entrada

- Entregas, equipes envolvidas e datas.
- Interfaces entre os trabalhos (APIs, dados, telas).

## Procedimento

1. Liste cada dependência (dependency): quem precisa, de quem, o quê e até quando.
2. Mostre num quadro (board) comum às equipes, com status e data de necessidade.
3. Combine cedo o contrato (contract) da interface (API, formato de dados) para trabalhar em paralelo com simulação.
4. Peça pela data de necessidade (date) real, com folga, não pela data desejada.
5. Faça sincronização (sync) curta semanal entre representantes das equipes.
6. Defina regra de escalonamento (escalation): quando e para quem levar bloqueios.
7. Prepare plano alternativo para dependências críticas (fatia menor, simulação, adiar).
8. Depois da entrega, reduza dependências futuras desacoplando (decoupling) sistemas ou reorganizando responsabilidades.

## Exemplo

```markdown
| Precisa | De | O quê | Necessário até | Status | Alternativa |
|---|---|---|---|---|---|
| App | Pagamentos | endpoint de Pix com contrato v1 | 08/01 | contrato fechado, em dev | mock com o contrato |
| Site | Dados | evento de compra no data lake | 15/01 | sem dono ⚠ | adiar painel |
Sync: terças 15 min · Escalonamento: bloqueio > 3 dias vai à liderança técnica
```

## Erros e alternativas

- Descoberta tardia: dependência não mapeada no planejamento.
- Equipe parada esperando: contrato de interface não combinado cedo.
- Bloqueio eterno: sem regra de escalonamento.
- Mesmo problema a cada trimestre: dependências estruturais não reduzidas.

## Segurança

- Dados privados: quadro sem dados de clientes.
- Permissões: cada equipe atualiza seus próprios itens.
- Valide a entrada (dependência com data e dono) e a saída (entrega aceita por quem precisava).
- Rollback: plano alternativo pronto para dependências críticas.

## Aprovação

- [ ] Dependências mapeadas.
- [ ] Contrato de interface cedo.
- [ ] Sync regular.
- [ ] Regra de escalonamento.

## Colaboração

- `contract-testing` — para verificar o contrato combinado.
- `service-virtualization-mocking` — para trabalhar em paralelo.

## Validação

- Reproduzível: quadro mostra o mesmo estado para todas as equipes.
- Sucesso: entregas dependentes chegam até a data de necessidade.
- Falha esperada: dependência sem dono é escalada.
- Limites: dependências fortes pedem mudança de estrutura, não só gestão.

## Capacidades e verificação

- **Com terminal:** sem terminal: trabalhe sobre o quadro ou planilha que a pessoa colar.
- **Sem terminal:** entregue o plano e os modelos marcados como não aplicados.
- **Sem navegação ou API:** sem rede, use a documentação registrada e marque a data.
- **Contexto limitado:** as dependências e as equipes.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate nenhum dado pessoal como dados.
- **Interrompa se:** a dependência não tiver dono nem data.

## Referências

- [Atlassian Team Playbook: Clean escalations](https://www.atlassian.com/team-playbook/plays/clean-escalations) (consultado em 2026-12-14)
- [GOV.UK Service Manual: Planning in agile](https://www.gov.uk/service-manual/agile-delivery/planning-agile)
- [Martin Fowler: Contract Test](https://martinfowler.com/bliki/ContractTest.html)
- Origem: conteúdo original EloNext, MIT.
