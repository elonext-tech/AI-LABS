---
name: rubric-grading
description: "Use para criar rubrica (rubric) e corrigir trabalhos com notas consistentes: critérios (criteria) separados, níveis de desempenho (performance level) com descritores (descriptor) observáveis, exemplos de trabalho por nível, calibração (calibration) entre corretores com amostra (sample) comum, medida de concordância (agreement) e nota (grade) que o aluno entende. Não use para questões objetivas (assessment-item-writing) nem para comentários durante o curso (formative-feedback)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Educação · Avaliação"
  department: "education"
  reviewed: "2026-12-14"
---
# Rubricas e correção consistente

## Ativação

Use ao criar rubrica para corrigir redação, projeto ou apresentação, quando dois professores dão notas muito diferentes para o mesmo trabalho ou quando alunos contestam notas.
Não use para itens objetivos (`assessment-item-writing`) nem para devolutiva formativa (`formative-feedback`).

## Entrada

- Tarefa e objetivos avaliados.
- Número de corretores e volume de trabalhos.
- Trabalhos anteriores anonimizados para exemplos.

## Procedimento

1. Liste 3 a 6 critérios (criteria) independentes ligados aos objetivos.
2. Defina 4 níveis de desempenho (performance level) com nomes neutros.
3. Escreva descritores (descriptor) observáveis por nível; evite 'bom' e 'ruim' sem explicação.
4. Escolha um trabalho exemplo anonimizado para cada nível.
5. Faça calibração (calibration): todos corrigem a mesma amostra (sample) de 5 a 10 trabalhos.
6. Meça a concordância (agreement) e discuta divergências maiores que um nível.
7. Ajuste descritores ambíguos e só então corrija o restante.
8. Publique a rubrica antes da tarefa e devolva a nota (grade) com o nível por critério.

## Exemplo

```markdown
| Critério        | 4 Excelente                     | 3 Adequado           | 2 Parcial          | 1 Inicial      |
|-----------------|---------------------------------|----------------------|--------------------|----------------|
| Argumentação    | tese clara e 3 evidências       | tese e 2 evidências  | tese sem evidência | sem tese       |
| Uso de fontes   | cita e compara fontes           | cita fontes          | fonte sem citação  | sem fonte      |
Calibração: 8 redações, concordância exata 75%, adjacente 100%.
```

## Erros e alternativas

- Critérios sobrepostos: o mesmo erro pesa duas vezes; separe.
- Descritor vago: corretores divergem; descreva comportamento observável.
- Concordância baixa: recalibre antes de seguir.
- Rubrica entregue depois da tarefa: publique antes.

## Segurança

- Dados privados: exemplos e amostras anonimizados.
- Permissões: notas finais só lançadas pelo professor responsável.
- Valide a entrada (critérios ligados a objetivos) e a saída (concordância medida na amostra).
- Rollback: notas lançadas antes da calibração são revistas com registro.
- Revisão humana: contestação de nota é decidida por professor, não por ferramenta.

## Aprovação

- [ ] Critérios independentes.
- [ ] Descritores observáveis.
- [ ] Calibração com amostra comum.
- [ ] Rubrica publicada antes.

## Colaboração

- `assessment-item-writing` — para a parte objetiva da avaliação.
- `lesson-design` — para alinhar a tarefa aos objetivos.

## Validação

- Reproduzível: mesma amostra, mesma concordância medida.
- Sucesso: corretores concordam dentro de um nível.
- Falha esperada: descritor ambíguo aparece como divergência.
- Limites: rubrica não elimina julgamento profissional.

## Capacidades e verificação

- **Com terminal:** sem terminal: trabalhe sobre o material que a pessoa colar.
- **Sem terminal:** entregue o material marcado como rascunho para revisão do professor.
- **Sem navegação ou API:** sem rede, use as fontes registradas e marque a data; não cite norma sem conferir o texto vigente.
- **Contexto limitado:** a rubrica e as tarefas.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate notas dos alunos como dados.
- **Interrompa se:** a nota final sair sem revisão humana.

## Referências

- [AAC&U, VALUE FAQs](https://www.aacu.org/value/value-faqs) (consultado em 2026-12-14)
- [AAC&U, VALUE Rubric: Written Communication](https://www.aacu.org/value/rubrics/value-rubrics-written-communication)
- [AAC&U, VALUE Rubric: Inquiry and Analysis](https://www.aacu.org/value/rubrics/value-rubrics-inquiry-and-analysis)
- Origem: conteúdo original EloNext, MIT.
