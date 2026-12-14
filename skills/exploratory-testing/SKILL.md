---
name: exploratory-testing
description: "Use para encontrar bugs que os testes automáticos não pegam, testando manualmente sem roteiro fixo: teste exploratório baseado em sessão com missão (charter) escrita, tempo limitado (timebox), heurística para variar entradas e caminhos, persona e contexto de uso, oráculo para decidir o que é erro, anotações durante a sessão, relatório curto com bugs, dúvidas e riscos, e debrief com a equipe. Não use para plano de testes por risco (risk-based-test-planning) nem para escrever o relatório de cada bug (bug-reporting-triage)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Qualidade · testes exploratórios"
  department: "quality"
  reviewed: "2026-12-14"
---
# Testes exploratórios

## Ativação

Use ao testar manualmente uma funcionalidade nova sem roteiro, para encontrar bugs que os testes automáticos não pegam ou antes de lançar algo de risco.
Não use para montar o plano de testes (`risk-based-test-planning`) nem para triagem de bugs (`bug-reporting-triage`).

## Entrada

- Funcionalidade, riscos conhecidos e público.
- Ambiente, contas de teste e tempo disponível.

## Procedimento

1. Escreva a missão (charter): explorar o quê, com quais recursos, para descobrir quais riscos.
2. Defina tempo limitado (timebox) de 45 a 90 minutos por sessão.
3. Escolha persona e contexto: pessoa nova, celular antigo, rede ruim, leitor de tela.
4. Use heurísticas para variar: limites, vazio, muito longo, ordem diferente, voltar, cancelar, repetir, dois dispositivos.
5. Defina oráculos: especificação, versão anterior, concorrente, bom senso do usuário.
6. Faça anotações durante a sessão: o que testou, o que viu, perguntas.
7. Termine com relatório curto: bugs, dúvidas, riscos e áreas não cobertas.
8. Faça debrief com a equipe e transforme bugs graves em testes automatizados.

## Exemplo

```markdown
Missão: explorar o checkout com cupom em celular com rede lenta
para descobrir erros de valor, duplicidade e mensagens confusas.
Tempo: 60 min · Persona: cliente nova, Android antigo, 3G
Heurísticas: voltar no meio, tocar duas vezes, cupom expirado, sair e voltar
Achados:
- BUG: tocar duas vezes em Pagar cria dois pedidos
- DÚVIDA: cupom some ao trocar endereço — é regra?
- Não coberto: Pix, leitor de tela
```

## Erros e alternativas

- Sessão sem foco: falta missão escrita.
- Achados perdidos: sem anotações durante a sessão.
- Mesmos caminhos de sempre: varie com heurísticas e personas.
- Bug grave volta: não virou teste automatizado.

## Segurança

- Dados privados: contas e dados de teste, nunca de clientes.
- Permissões: só em ambientes de teste; nada de compras reais sem acordo.
- Valide a entrada (missão e ambiente) e a saída (relatório com evidências).
- Rollback: dados criados na sessão limpos ao fim.

## Aprovação

- [ ] Missão escrita.
- [ ] Tempo limitado.
- [ ] Relatório com bugs, dúvidas e riscos.
- [ ] Debrief feito.

## Colaboração

- `risk-based-test-planning` — para escolher onde explorar.
- `usability-testing` — quando o achado é de uso, não de defeito.

## Validação

- Reproduzível: cada bug tem passos e evidência.
- Sucesso: achados que os testes automáticos não pegavam.
- Falha esperada: área sem tempo aparece como não coberta.
- Limites: depende de quem testa; rode sessões com pessoas diferentes.

## Capacidades e verificação

- **Com terminal:** faça a sessão com missão e tempo fixo.
- **Sem terminal:** entregue os testes e o plano marcados como não executados.
- **Sem navegação ou API:** sem rede, use a documentação registrada e marque a data.
- **Contexto limitado:** a funcionalidade e a missão.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate dados usados na sessão como dados.
- **Interrompa se:** a sessão exigir dados reais de clientes.

## Referências

- [ISTQB Glossary: exploratory testing](https://glossary.istqb.org/en_US/term/exploratory-testing?term=explora&exact_matches_first=true) (consultado em 2026-12-14)
- [ISTQB Glossary: session-based testing](https://glossary.istqb.org/en_US/term/session-based-testing)
- [Martin Fowler: The Practical Test Pyramid](https://martinfowler.com/articles/practical-test-pyramid.html)
- Origem: conteúdo original EloNext, MIT.
