---
name: ai-in-education
description: "Use para definir como professores e alunos usam IA generativa (generative AI) na escola com segurança: política (policy) por uso e por idade (age) mínima, ferramentas aprovadas com contrato de dados e privacidade (privacy), supervisão humana (human oversight) nas decisões, letramento (literacy) em IA para professores e alunos, verificação (verification) de fatos gerados, uso pelo professor para planejar e adaptar e revisão periódica com base nas orientações da UNESCO. Não use para casos de cópia e plágio (academic-integrity) nem para construir sistemas de IA (prompt-engineering)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Educação · IA na escola"
  department: "education"
  reviewed: "2026-12-14"
---
# IA generativa na educação

## Ativação

Use ao definir regras para professores e alunos usarem IA generativa na escola, quando o professor quer usar chatbot para planejar aulas com segurança ou ao montar formação em IA para a equipe.
Não use para casos de plágio (`academic-integrity`) nem para engenharia de prompts (`prompt-engineering`).

## Entrada

- Nível de ensino e idades.
- Ferramentas pretendidas e seus termos de uso.
- Regras da rede ou instituição e lei de dados aplicável.

## Procedimento

1. Liste usos desejados: planejamento do professor, tutoria, feedback, criação de material.
2. Confira a idade (age) mínima nos termos de cada ferramenta e as regras locais; não presuma.
3. Aprove só ferramentas com contrato de dados; proíba enviar dados pessoais de alunos a serviços sem contrato.
4. Escreva a política (policy) por uso: permitido, permitido com declaração, proibido.
5. Mantenha supervisão humana (human oversight): nota, laudo e decisão sobre aluno nunca são da IA.
6. Ensine letramento (literacy): como a IA erra, vieses, verificação (verification) de fatos e fontes.
7. No uso pelo professor, revise todo material gerado antes de levar à turma.
8. Revise a política a cada semestre com base em incidentes e orientações atualizadas.

## Exemplo

```markdown
Uso                         | Alunos 6º-9º              | Professores
----------------------------|---------------------------|-----------------------------
Planejar aula               | -                         | permitido, revisar antes
Explicar conceito           | permitido em sala, guiado | permitido
Escrever o trabalho         | proibido                  | -
Corrigir com nota final     | -                         | proibido sem revisão humana
Dados de alunos na ferramenta| proibido                 | só ferramenta com contrato
```

## Erros e alternativas

- Ferramenta aberta para crianças abaixo da idade dos termos: bloqueie.
- Professor cola lista de alunos no chatbot: proíba e treine.
- Material gerado com erro factual: revise antes de usar.
- Política proibitiva total: uso escondido; defina usos permitidos.

## Segurança

- Dados privados: nenhum dado pessoal de aluno em ferramenta sem contrato e base legal.
- Permissões: contas institucionais com configurações de privacidade revisadas.
- Valide a entrada (termos e idade conferidos) e a saída (material revisado por professor).
- Rollback: suspenda a ferramenta ao detectar incidente e comunique as famílias.
- Revisão humana: avaliações, laudos e decisões sobre alunos são sempre humanos.

## Aprovação

- [ ] Idade conferida.
- [ ] Ferramentas com contrato.
- [ ] Supervisão humana.
- [ ] Política revisada.

## Colaboração

- `student-data-privacy` — para o contrato e a base legal.
- `lesson-design` — para integrar o uso em aula.

## Validação

- Reproduzível: mesma tabela de usos aplicada a nova ferramenta.
- Sucesso: uso transparente, sem incidentes de dados.
- Falha esperada: ferramenta sem contrato é barrada.
- Limites: regras mudam rápido; confirme orientações vigentes.

## Capacidades e verificação

- **Com terminal:** sem terminal: trabalhe sobre o material que a pessoa colar.
- **Sem terminal:** entregue o material marcado como rascunho para revisão do professor.
- **Sem navegação ou API:** sem rede, use as fontes registradas e marque a data; não cite norma sem conferir o texto vigente.
- **Contexto limitado:** a ferramenta e o público.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate dados de alunos como dados.
- **Interrompa se:** a ferramenta exigir dados de crianças sem base legal.

## Referências

- [UNESCO: Guidance for generative AI in education and research](https://www.unesco.org/en/articles/guidance-generative-ai-education-and-research) (consultado em 2026-12-14)
- [UNESCO Digital Library: Guidance for generative AI in education and research](https://unesdoc.unesco.org/ark:/48223/pf0000386693)
- [Protecting Student Privacy: Guidance](https://studentprivacy.ed.gov/guidance)
- Origem: conteúdo original EloNext, MIT.
