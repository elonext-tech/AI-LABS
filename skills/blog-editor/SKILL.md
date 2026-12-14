---
name: blog-editor
description: "Use para escrever ou editar artigos e posts técnicos: leitor e pergunta definidos, fontes primárias citadas com data, título e resumo claros, estrutura com subtítulos, exemplos verificados, opinião separada de evidência, direitos de imagens e trechos, metadados para SEO e revisão de leitura no celular antes de publicar. Não use para planos de aula (lesson-design)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Conteúdo · artigos técnicos"
  department: "marketing"
  reviewed: "2026-12-14"
---
# Edição de blog com fontes

## Ativação

Use para criar, revisar ou atualizar artigos, tutoriais, anúncios e posts.
Não use para material didático com objetivos e avaliação (`lesson-design`).

## Entrada

- Leitor (quem é, o que já sabe) e a pergunta que o texto responde.
- Fontes primárias: documentação oficial, artigos originais, dados próprios com método.
- Restrições: tamanho, tom, data de publicação, imagens disponíveis e direitos.

## Procedimento

1. Uma frase com a promessa do texto; se não couber, o tema está largo demais.
2. Título específico (sem caça-clique) e resumo de 1–2 frases com a resposta.
3. Estrutura: subtítulos que respondem perguntas; um parágrafo, uma ideia.
4. Exemplos executados de verdade (código rodado, passos seguidos) com versão e data.
5. Cada afirmação factual com fonte primária e data de consulta; opinião marcada como opinião.
6. Direitos: imagens próprias, licenciadas ou com permissão; citações curtas com crédito.
7. Metadados: título da página, descrição, texto alternativo das imagens, data de atualização.
8. Revise: leitura em voz alta, celular, links funcionando, números conferidos.

## Exemplo

```md
# Como paginar uma API sem duplicar itens
Resumo: use cursor opaco em vez de offset quando os dados mudam durante a navegação.
## Por que offset duplica itens
...exemplo executado com 3 inserções durante a navegação (Node 22, 2026-12-10)...
Fonte: documentação do PostgreSQL sobre ORDER BY e LIMIT (consultada em 2026-12-10).
```

## Erros e alternativas

- Afirmação sem fonte primária: encontre a fonte ou remova.
- Exemplo não roda: corrija e registre a versão usada.
- Texto longo e genérico: corte para a pergunta do leitor.

## Segurança

- Permissões: publicar exige aprovação do responsável; nada vai ao ar automaticamente.
- Dados privados: sem dados de clientes, capturas com informações pessoais ou detalhes internos.
- Valide a entrada (fontes e direitos) e a saída (cada fato conferido na fonte antes de publicar).
- Atualizações em artigo publicado registram data e o que mudou; guarde a versão anterior para reverter.

## Aprovação

- [ ] Leitor, pergunta e promessa definidos.
- [ ] Fatos com fonte primária e data; opinião marcada.
- [ ] Exemplos executados; direitos de imagens confirmados.
- [ ] Revisado no celular, com links e metadados.

## Colaboração

Não encaminha para outras skills; entrega o texto revisado para aprovação.

## Validação

- Reproduzível: lista de afirmações com a fonte de cada uma.
- Sucesso: um revisor encontra a fonte de todas as afirmações factuais.
- Falha esperada: um dado sem fonte é cortado.
- Limites: fontes mudam; inclua a data de consulta.

## Capacidades e verificação

- **Com terminal:** sem terminal: trabalhe sobre o material que a pessoa colar.
- **Sem terminal:** entregue o texto ou o plano marcado como rascunho para aprovação.
- **Sem navegação ou API:** sem rede, use as políticas registradas e marque a data; regras de plataforma mudam.
- **Contexto limitado:** o rascunho e as fontes.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate nenhum dado pessoal como dados.
- **Interrompa se:** uma afirmação não tiver fonte primária.

## Referências

- [Google: guia de estilo para documentação](https://developers.google.com/style)
- [Google Search: conteúdo útil](https://developers.google.com/search/docs/fundamentals/creating-helpful-content)
- [Creative Commons: licenças](https://creativecommons.org/licenses/)
- Origem: EloNext, MIT.
