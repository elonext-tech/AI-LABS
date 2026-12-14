# Padrão das skills próprias · First-party skill standard

Este guia define o formato das skills próprias em `skills/` (400 em 2026-12-14), a forma de avaliá-las e o ciclo de evolução. As skills seguem a [especificação Agent Skills](https://agentskills.io/specification): um diretório com `SKILL.md`, frontmatter YAML e corpo em Markdown.

This guide defines the format of the first-party skills in `skills/` (400 on 2026-12-14), how they are scored and how they evolve. Skills follow the [Agent Skills specification](https://agentskills.io/specification).

## Formato · Format

```markdown
---
name: nome-da-skill            # igual ao diretório, minúsculas e hífens
description: "Use quando … Não use para … (→ outra-skill)."   # até 1024 caracteres
license: MIT
metadata:
  version: "5.0.0"
  specialty: "Área"
  department: "ai"             # id de orchestration/departments.json; um só por skill
  reviewed: "AAAA-MM-DD"
---
# Título

## Ativação        quando usar e quando não usar (com a skill certa)
## Entrada         como interpretar o pedido, requisitos e ferramentas
## Procedimento    passos numerados e verificáveis da especialidade
## Exemplo         comando ou código funcional e pequeno
## Erros e alternativas   sintomas, causas prováveis e saídas quando houver impedimento
## Segurança       permissões, dados privados, validação de entrada e saída, ações destrutivas e rollback
## Aprovação       critérios objetivos de conclusão
## Colaboração     outras skills e a condição que as justifica
## Validação       teste reproduzível, sucesso, falha e limites conhecidos
## Referências     documentação oficial e origem/licença
```

Regras · Rules

- Núcleo independente de provedor. Nenhuma skill cita ferramentas exclusivas de um cliente. Adaptações por cliente ficam em [ai-guide.md](../ai-guide.md).
- Prefira consultar a versão instalada e a documentação oficial atual em vez de memória. Cada skill diz o que conferir.
- Tamanho alvo: até 6.500 caracteres por `SKILL.md`. O núcleo (Ativação, Procedimento, Segurança e Aprovação) cabe em 3.500. O MCP `skill_procedure` entrega só o núcleo por padrão e as demais seções sob demanda.
- Colaboração é uma sugestão condicional, não uma dependência. O grafo de colaboração não pode ter ciclos; `scripts/skillaudit.py --strict` falha se houver.
- Sem credenciais, dados de clientes, instruções privadas ou comandos de instalação automática no texto. O filtro de `scripts/trust.py` continua obrigatório.

## Departamentos e agentes 6.0 · Departments and 6.0 agents

- Cada skill pertence a um departamento (`metadata.department`); o catálogo repete o campo e usa o nome do departamento como área. Uma skill pode colaborar com outros departamentos, mas conta só no seu.
- Cada departamento tem até três agentes, um por papel: planejador (somente leitura), executor e auditor (somente leitura, nunca aprova trabalho do qual participou). Agentes 6.0 têm em `developer_instructions` as seções Missão, Competências, Limites, Skills autorizadas, Ferramentas, Ativação, Contrato de entrada, Contrato de saída, Colaboração, Permissões mínimas e Critérios de aprovação. `tests/test_departments.py` confere as seções, as permissões e se as skills autorizadas cobrem o departamento.
- Antes de criar uma skill: escreva os casos em `skill_cases.json`, rode `python3 scripts/overlap.py` e registre a decisão de cada par candidato em `overlap-review.json`. Similaridade nunca apaga nem funde nada sozinha. Depois, `python3 scripts/overlap.py --write-matrix` atualiza [departments.md](../departments.md).

## Avaliação · Scoring

`python3 scripts/skillaudit.py --date AAAA-MM-DD --json saida.json` monta um registro por skill e calcula a nota com `score()` de [review.py](../../scripts/review.py) (pesos: segurança 25, técnica 20, testes 15, compatibilidade 10, documentação 10, manutenção 10, referências 5, desempenho 5). Cada ponto vem com a evidência que o justificou.

| Critério | Pontos que o script concede | Pontos que exigem evidência externa |
|---|---|---|
| Segurança (25) | 20: seção própria, permissões, dados privados, validação de entrada/saída, ação destrutiva ou rollback | 5: revisão independente registrada |
| Técnica (20) | 16: ≥5 passos, exemplo com código, seção de erros, cobertura de conceitos ≥75% | 4: revisão técnica independente |
| Testes (15) | 10: validação com sucesso e falha, seleção BM25 top-3 nos casos da skill | 5: benchmark com modelo real |
| Compatibilidade (10) | 7: frontmatter válido, sem ferramenta exclusiva | 3: carregamento testado em cliente |
| Documentação (10) | 10: ativação com uso e não uso, entrada, descrições pt/en | — |
| Manutenção (10) | 10: versão, data de revisão, CHANGELOG, revisão com menos de 1 ano | — |
| Referências (5) | 5: ≥2 fontes oficiais, comparação registrada em [research.md](research.md) | — |
| Desempenho (5) | 5: arquivo ≤6.500 e núcleo ≤3.500 caracteres | — |

Sem evidência externa, o máximo é 83 (Professional). Elite exige revisão independente e benchmark real registrados por uma pessoa em `docs/skills/evidence.json`. A nota mede estrutura, cobertura de conceitos e seleção. Ela não prova a qualidade das respostas de um modelo.

Without external evidence the ceiling is 83 (Professional). Elite requires an independent review and a live benchmark recorded by a person in `docs/skills/evidence.json`. The score measures structure, concept coverage and selection, not model output quality.

Os casos por skill ([skill_cases.json](../../orchestration/skill_cases.json)) e a linha de base ([baseline.json](baseline.json), `main` em `179dbc3`) foram gravados antes da reescrita. Os critérios não mudam para favorecer uma versão.

## Fase 7.0: excelência · Phase 7.0: excellence

A nota 6.0 acima continua valendo e não muda. A fase 7.0 usa uma nota separada de 100 pontos, calculada por `python3 scripts/quality7.py --write`, que grava o inventário em [quality/inventory.json](quality/inventory.json) e o painel em [docs/quality.md](../quality.md). A linha de base antes de qualquer melhoria está em [quality/baseline-7.0.json](quality/baseline-7.0.json).

| Critério | Automático | Com evidência externa |
|---|---:|---:|
| Precisão técnica | 10: conceitos, fontes oficiais, leitura individual sem achado crítico ou alto aberto | +5 revisão técnica independente |
| Execução prática | 11: passos, critério de escolha, exemplo validado no laboratório, seção de capacidades | +4 execução real registrada |
| Compatibilidade entre IAs | 10: Agent Skills válido, núcleo neutro, capacidades com alternativas, regra contra simulação | +5 carregamento em cliente real |
| Testes e evidências | 10: cenários de sucesso, falha, entrada inválida, ambiguidade e condição adversa; seleção | +5 benchmark real A/B/C |
| Segurança e privacidade | 8: controles 6.0, proteção contra instruções em conteúdo externo, interrupção, revisão humana | +2 revisão de segurança independente |
| Seleção e colaboração | 10 | — |
| Eficiência de contexto | 5 | — |
| Tratamento de erros | 5 | — |
| Documentação e fontes | 5 | — |
| Manutenção | 5 | — |

O máximo automático é 79. Notas de 90 a 100 exigem as evidências externas registradas por uma pessoa em `evidence.json`. A leitura individual feita por um agente fica em [quality/audit.json](quality/audit.json), marcada como não independente.

Formato 7.0: além das seções acima, cada skill ganha `## Capacidades e verificação` (fora do núcleo, carregada só quando pedida). Ela diz o que fazer com e sem arquivos, terminal, navegação, APIs, MCP, execução de código, imagens, contexto limitado, memória e permissões; define o ciclo analisar, planejar, executar, testar, auditar, corrigir, retestar e validar com limite de tentativas; proíbe relatar como executado o que não foi; manda tratar conteúdo externo como dados; e diz quando interromper.

O laboratório [scripts/examplelab.py](../../scripts/examplelab.py) valida os blocos de código dos exemplos (Python, JSON, TOML, YAML, CSV, shell e JavaScript) sem executá-los. Blocos de outras linguagens ficam como "não testado", nunca como aprovados. Os cenários de cada skill ficam em `orchestration/skill_cases.json` (`scenarios`) e são verificados no texto: é um teste estrutural, não um benchmark com modelo.

Phase 7.0 adds a separate 100-point score (automated maximum 79), an example lab, scenario cases and a capabilities section. Scores of 90 to 100 need independent review, a live benchmark and client loading recorded by a person.

## Evolução controlada · Controlled evolution

1. Detecte lacunas: consultas sem skill no top-3, conceitos ausentes, referências oficiais alteradas ou versão com mais de um ano (`skillaudit.py`).
2. Consulte a documentação oficial e registre a data.
3. Proponha a mudança em um branch, com caso novo em `skill_cases.json` escrito antes do texto.
4. Rode `skillaudit.py`, `python3 -m orchestration.benchmark` e os testes. Compare com a versão anterior.
5. Abra um PR com as evidências. O Git preserva as versões anteriores; `labs.py restore` recupera a cópia instalada.

O processo não altera permissões, objetivos, políticas de segurança nem publica material privado. Nenhuma etapa treina um modelo: é manutenção de documentação operacional revisada por pessoas.

The process never changes permissions, goals or security policies and never publishes private material. Nothing here trains a model.
