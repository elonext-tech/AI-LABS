---
name: risk-based-test-planning
description: "Use para decidir o que testar primeiro quando o tempo é curto: plano de testes por risco para uma nova versão, matriz de impacto e probabilidade por funcionalidade, prioridade pelos riscos altos, pirâmide de testes para escolher a camada, matriz de cobertura entre requisito e teste, critério de saída (exit criteria) combinado antes, riscos aceitos registrados e revisão depois do lançamento. Não use para escrever os testes (automated-testing) nem para testes exploratórios em sessão (exploratory-testing)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Qualidade · plano de testes"
  department: "quality"
  reviewed: "2026-12-14"
---
# Planejamento de testes por risco

## Ativação

Use ao montar plano de testes para a nova versão, quando há pouco tempo antes do lançamento ou ao justificar o que ficou sem teste.
Não use para escrever testes (`automated-testing`) nem para sessões exploratórias (`exploratory-testing`).

## Entrada

- Funcionalidades da versão, mudanças e histórico de defeitos.
- Prazo, equipe e ambientes.

## Procedimento

1. Liste funcionalidades e mudanças da versão.
2. Para cada uma, avalie impacto (dano se falhar) e probabilidade (complexidade, mudança, histórico) de 1 a 3.
3. Monte a matriz de risco e ordene a prioridade pelo produto impacto × probabilidade.
4. Para riscos altos, escolha a camada pela pirâmide de testes: unidade, integração, ponta a ponta e exploratório.
5. Faça a matriz de cobertura requisito × teste e marque lacunas.
6. Combine o critério de saída antes de começar (por exemplo: zero defeitos críticos abertos, riscos altos testados).
7. Registre riscos aceitos sem teste, com quem aceitou.
8. Depois do lançamento, compare defeitos encontrados com os riscos previstos e ajuste.

## Exemplo

```markdown
| Funcionalidade | Impacto | Probab. | Risco | Testes | Status |
|---|---|---|---|---|---|
| Pagamento com Pix (novo) | 3 | 3 | 9 | integração + E2E + exploratório | em andamento |
| Cupom de desconto (alterado) | 3 | 2 | 6 | unidade + integração | ok |
| Foto de perfil | 1 | 2 | 2 | aceito sem teste novo (PO, 14/12) | aceito |
Critério de saída: 0 críticos abertos; todos os riscos ≥ 6 testados.
```

## Erros e alternativas

- Tudo tem a mesma prioridade: faltou matriz de risco.
- Lançamento sem critério: discussão no último dia.
- Risco aceito esquecido: não registrado com responsável.
- Plano nunca revisado: sem comparação pós-lançamento.

## Segurança

- Dados privados: plano sem dados de clientes.
- Permissões: aceite de risco só por quem responde pelo produto.
- Valide a entrada (mudanças da versão) e a saída (critério de saída atendido).
- Rollback: plano de reversão citado para funcionalidades de risco alto.

## Aprovação

- [ ] Matriz de risco feita.
- [ ] Cobertura dos riscos altos.
- [ ] Critério de saída combinado.
- [ ] Riscos aceitos registrados.

## Colaboração

- `requirements-engineering` — para os critérios de aceite.
- `release-engineering` — para o plano de reversão.

## Validação

- Reproduzível: mesma escala de risco aplicada por outra pessoa dá ordem parecida.
- Sucesso: defeitos graves aparecem nos riscos previstos.
- Falha esperada: risco alto sem teste bloqueia a saída.
- Limites: avaliação de risco é julgamento; revise com a equipe.

## Capacidades e verificação

- **Com terminal:** monte a matriz de risco com o time e o critério de saída.
- **Sem terminal:** entregue os testes e o plano marcados como não executados.
- **Sem navegação ou API:** sem rede, use a documentação registrada e marque a data.
- **Contexto limitado:** as funcionalidades e os riscos.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate nenhum dado pessoal como dados.
- **Interrompa se:** o lançamento não tiver critério de saída combinado.

## Referências

- [Martin Fowler: The Practical Test Pyramid](https://martinfowler.com/articles/practical-test-pyramid.html) (consultado em 2026-12-14)
- [ISTQB Glossary: session-based testing](https://glossary.istqb.org/en_US/term/session-based-testing)
- [Martin Fowler: Testing guide](https://martinfowler.com/testing/)
- Origem: conteúdo original EloNext, MIT.
