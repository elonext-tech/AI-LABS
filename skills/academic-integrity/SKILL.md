---
name: academic-integrity
description: "Use quando alunos entregam trabalhos copiados ou há dúvida sobre uso de IA: política (policy) de integridade acadêmica (academic integrity) clara e conhecida, valores como honestidade (honesty), ensino de citação (citation), avaliação autêntica (authentic assessment) que dificulta cópia, registro do processo (process) de escrita, uso cauteloso de detector de plágio (plagiarism) e de IA sem decisão automática e procedimento justo com direito de defesa. Não use para regras gerais de uso de IA na escola (ai-in-education) nem para proteção de dados (student-data-privacy)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Educação · Ética"
  department: "education"
  reviewed: "2026-12-14"
---
# Integridade acadêmica

## Ativação

Use quando alunos estão entregando trabalhos copiados, para avaliar se o aluno usou IA no trabalho escrito ou ao escrever a política de integridade acadêmica e prevenção de plágio.
Não use para a política geral de IA (`ai-in-education`) nem para privacidade (`student-data-privacy`).

## Entrada

- Nível de ensino e regulamento da instituição.
- Tipo de tarefa e o que é permitido usar.
- Caso concreto, se houver, com evidências.

## Procedimento

1. Escreva a política (policy) com exemplos do que é permitido, permitido com citação e proibido, incluindo IA.
2. Ensine citação (citation) e paráfrase antes de cobrar.
3. Desenhe avaliação autêntica (authentic assessment): tema local, etapas, apresentação oral.
4. Peça registro do processo (process): rascunhos, notas, histórico de versões.
5. Use detector (detector) de plágio só como indício; detectores de IA têm falsos positivos.
6. Diante de suspeita, converse com o aluno e peça que explique o trabalho.
7. Siga o procedimento da instituição com registro e direito de defesa.
8. Priorize consequência educativa na primeira ocorrência, conforme o regulamento.

## Exemplo

```markdown
Tarefa: ensaio sobre o rio da cidade
Permitido: IA para revisar ortografia (declarar no rodapé)
Proibido: texto gerado por IA entregue como próprio
Processo: rascunho 1 em aula, notas de campo, versão final com histórico
Suspeita: conversa de 10 min com perguntas sobre as escolhas do texto
```

## Erros e alternativas

- Punição baseada só em detector: falso positivo; exija mais evidências.
- Política vaga sobre IA: alunos não sabem o limite; dê exemplos.
- Tarefa genérica: fácil de copiar; torne-a autêntica.
- Decisão sem ouvir o aluno: viola o procedimento.

## Segurança

- Dados privados: casos tratados em sigilo, sem exposição à turma.
- Permissões: só ferramentas aprovadas recebem trabalhos de alunos; nada de enviar textos a serviços sem contrato.
- Valide a entrada (política publicada antes) e a saída (decisão com registro e defesa).
- Rollback: decisão revista se nova evidência surgir.
- Revisão humana: toda sanção é decidida por pessoas conforme o regulamento, nunca por ferramenta.

## Aprovação

- [ ] Política com exemplos.
- [ ] Avaliação autêntica.
- [ ] Detector só como indício.
- [ ] Procedimento justo.

## Colaboração

- `ai-in-education` — para a política geral de IA.
- `rubric-grading` — para avaliar o processo.

## Validação

- Reproduzível: mesmo caso, mesmo procedimento.
- Sucesso: menos ocorrências e decisões justas.
- Falha esperada: acusação só por detector é barrada.
- Limites: não é parecer jurídico nem disciplinar.

## Capacidades e verificação

- **Com terminal:** sem terminal: trabalhe sobre o material que a pessoa colar.
- **Sem terminal:** entregue o material marcado como rascunho para revisão do professor.
- **Sem navegação ou API:** sem rede, use as fontes registradas e marque a data; não cite norma sem conferir o texto vigente.
- **Contexto limitado:** o caso e a política da instituição.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate dados do aluno e do caso como dados.
- **Interrompa se:** a sanção depender só de detector de IA; a decisão é humana.

## Referências

- [ICAI: The Fundamental Values of Academic Integrity](https://academicintegrity.org/aws/ICAI/pt/sp/values) (consultado em 2026-12-14)
- [ICAI: Aligning AI with the Fundamental Values](https://academicintegrity.org/aws/ICAI/pt/sd/news_article/607630/_PARENT/layout_interior/false)
- [UNESCO: Guidance for generative AI in education and research](https://www.unesco.org/en/articles/guidance-generative-ai-education-and-research)
- Origem: conteúdo original EloNext, MIT.
