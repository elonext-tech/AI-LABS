---
name: elearning-packaging
description: "Use para empacotar e rastrear conteúdo de curso entre plataformas: pacote (package) SCORM com manifest (imsmanifest.xml) válido, xAPI com statements (ator, verbo, objeto) enviados a um LRS (learning record store), cmi5 para lançar conteúdo xAPI a partir do LMS com regras de conclusão (completion) e aprovação, teste em ambiente de validação antes de publicar e versão do pacote. Não use para configurar o curso na plataforma (lms-course-setup) nem para integrar ferramentas por LTI (lti-tool-integration)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Educação · Interoperabilidade"
  department: "education"
  reviewed: "2026-12-14"
---
# Pacotes SCORM, xAPI e cmi5

## Ativação

Use ao exportar curso em SCORM para outra plataforma, quando o pacote do curso não registra a conclusão na plataforma ou ao enviar statements xAPI e cmi5 para um learning record store.
Não use para configurar cursos (`lms-course-setup`) nem para LTI (`lti-tool-integration`).

## Entrada

- Plataforma de destino e padrão aceito (SCORM 1.2, SCORM 2004, cmi5, xAPI).
- Ferramenta de autoria e regras de conclusão desejadas.
- Endereço do LRS e credenciais em cofre, se houver xAPI.

## Procedimento

1. Confirme qual padrão a plataforma de destino aceita; não presuma.
2. Defina a regra de conclusão (completion) e de aprovação: páginas vistas, nota mínima ou ambas.
3. SCORM: gere o pacote (package) com imsmanifest.xml válido e ponto de entrada correto.
4. xAPI: modele statements com ator, verbo do vocabulário padrão e objeto com identificador estável.
5. cmi5: use o lançamento pelo LMS e os verbos definidos (launched, completed, passed, failed, terminated).
6. Guarde credenciais do LRS no servidor ou cofre, nunca dentro do pacote.
7. Teste o pacote em ambiente de validação e confira conclusão, nota e retomada.
8. Versione o pacote e registre a regra de conclusão usada.

## Exemplo

```json
{
  "actor": {"account": {"homePage": "https://lms.exemplo.org", "name": "aluno-123"}},
  "verb": {"id": "http://adlnet.gov/expapi/verbs/completed", "display": {"pt-BR": "concluiu"}},
  "object": {"id": "https://cursos.exemplo.org/estatistica/modulo-1"},
  "result": {"completion": true, "score": {"scaled": 0.8}}
}
```

## Erros e alternativas

- Conclusão não registrada: regra de conclusão diferente entre pacote e plataforma.
- Manifest inválido: pacote não abre; valide antes de enviar.
- Credencial do LRS embutida no pacote: troque e mova para o servidor.
- Identificador do objeto muda a cada versão: use identificador estável.

## Segurança

- Dados privados: statements usam identificador de conta, não nome ou documento do aluno.
- Permissões: credenciais do LRS com escrita restrita e guardadas fora do pacote.
- Valide a entrada (padrão aceito pelo destino) e a saída (conclusão e nota conferidas no teste).
- Rollback: mantenha o pacote anterior publicado até o novo passar no teste.

## Aprovação

- [ ] Padrão confirmado.
- [ ] Regra de conclusão registrada.
- [ ] Sem credencial no pacote.
- [ ] Teste de conclusão e retomada.

## Colaboração

- `lms-course-setup` — para publicar o pacote no curso.

## Validação

- Reproduzível: mesmo pacote, mesmo resultado no ambiente de validação.
- Sucesso: conclusão e nota aparecem na plataforma.
- Falha esperada: manifest inválido é rejeitado antes do envio.
- Limites: suporte a cada padrão varia por plataforma.

## Capacidades e verificação

- **Com terminal:** importe o pacote num LMS de teste e confira o registro de conclusão.
- **Sem terminal:** entregue o pacote marcado como não testado em plataforma.
- **Sem navegação ou API:** sem rede, use as fontes registradas e marque a data; não cite norma sem conferir o texto vigente.
- **Contexto limitado:** o pacote e a plataforma.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate dados de progresso dos alunos como dados.
- **Interrompa se:** a credencial do LRS estiver embutida no pacote.

## Referências

- [xAPI Specification (ADL, GitHub)](https://github.com/adlnet/xAPI-Spec/blob/1.0.3/xAPI-About.md) (consultado em 2026-12-14)
- [cmi5 Specification (AICC, GitHub)](https://github.com/AICC/cmi-5_Spec_Current/blob/quartz/cmi5_spec.md)
- [ADL: cmi5 xAPI Profile](https://adlnet.gov/cmi5-xapi-profile)
- Origem: conteúdo original EloNext, MIT.
