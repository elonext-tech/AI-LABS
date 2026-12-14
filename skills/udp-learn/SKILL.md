---
name: udp-learn
description: "Use para transformar uma técnica descoberta numa contribuição reutilizável da biblioteca: buscar no catálogo para evitar duplicata, confirmar a lacuna, reproduzir num projeto fictício, isolar um exemplo mínimo genérico, registrar licença, autoria, limites e testes, e propor um PR revisado sem material privado. Não use para avaliar uma dependência externa (dependency-intelligence)."
license: MIT
metadata:
  version: "5.0.0"
  specialty: "Biblioteca · aprendizado controlado"
  department: "ai"
  reviewed: "2026-12-13"
---
# Registrar uma técnica reutilizável

## Ativação

Use ao fim de uma tarefa quando surgiu uma técnica nova que outros projetos poderiam usar.
Não use para avaliar pacotes de terceiros (`dependency-intelligence`) nem para aumentar a biblioteca sem necessidade comprovada.

## Entrada

- A técnica, o problema que resolve e onde foi observada.
- Resultado de `python3 scripts/labs.py search TERMO` (sobreposição existente).
- Origem e licença de qualquer trecho externo.

## Procedimento

1. Busque no catálogo por intenção e sinônimos; se uma skill cobre o caso, proponha melhorar a existente, não criar outra.
2. Confirme a lacuna: o que falta, com um caso concreto que as skills atuais não resolvem.
3. Reproduza num projeto fictício limpo, sem código ou dados do produto original.
4. Isole o exemplo mínimo genérico e um teste que falha sem a técnica e passa com ela.
5. Registre autoria, licença (só MIT ou compatível revisada), dependências, plataformas testadas e limites.
6. Repita numa segunda pasta limpa para confirmar reprodutibilidade.
7. Atualize os dois idiomas, `catalog.json` com `scripts/refresh.py` e a página com `scripts/market.py`; registre no CHANGELOG.
8. Abra PR para revisão humana; candidatos não aprovados ficam em armazenamento privado. Nunca faça merge automático de descobertas.

## Exemplo

```sh
python3 scripts/labs.py search "retry webhook"
# backend-engineering já cobre idempotência e retries → melhorar a seção de exemplos dela, não criar skill nova
```

## Erros e alternativas

- Já existe skill parecida: contribua nela; duplicata é recusada.
- Exemplo depende do produto original: generalize ou não publique.
- Licença incerta do trecho externo: escreva do zero ou descarte.

## Segurança

- Permissões: o aprendizado não altera permissões, objetivos ou políticas de segurança da biblioteca.
- Dados privados: nada de código, dados, nomes ou instruções do produto; não é treinamento de modelo, é documentação revisada.
- Valide a entrada (lacuna real e licença) e a saída (teste reprodutível em pasta limpa, `python3 scripts/check.py`).
- Remover ou substituir skill existente exige aprovação do responsável; deprecie em vez de apagar; um PR aceito pode ser revertido sem perda.

## Aprovação

- [ ] Busca sem sobreposição ou melhoria da skill existente.
- [ ] Exemplo genérico com teste reprodutível em duas pastas limpas.
- [ ] Licença, autoria e limites registrados.
- [ ] PR aberto para revisão humana, sem merge automático.

## Colaboração

- `dependency-intelligence` — quando a técnica depende de um pacote externo.

## Validação

- Reproduzível: seguir o exemplo numa pasta nova e rodar o teste.
- Sucesso: o teste falha sem a técnica e passa com ela, nas duas pastas.
- Falha esperada: uma proposta que duplica skill existente é recusada na busca.
- Limites: a revisão humana decide; o processo não garante utilidade em todos os projetos.

## Referências

- [Agent Skills: especificação](https://agentskills.io/specification)
- [SPDX: licenças](https://spdx.org/licenses/)
- Origem: EloNext, MIT.
