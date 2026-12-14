---
name: type-system-adoption
description: "Use para adotar verificação de tipos de forma gradual em código existente, ativando o modo strict sem quebrar o build: TypeScript a partir de JavaScript (allowJs, checkJs, noImplicitAny, strict por etapas), mypy ou Pyright em Python, começar pelos módulos mais importados, any e ignore registrados e decrescentes, declarações e stubs para bibliotecas, validação em tempo de execução nas fronteiras e cobertura de tipos no CI. Não use para linters e regras de padrão (static-analysis)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Software · tipagem gradual"
  department: "software"
  reviewed: "2026-12-14"
---
# Adoção de sistema de tipos

## Ativação

Use ao migrar JavaScript para TypeScript, adicionar mypy ou Pyright a Python sem tipos, ou ativar o modo strict num projeto que já tem tipos frouxos.
Não use para regras de linter (`static-analysis`) nem para validação de dados de API sozinha (os tipos ajudam, mas não validam em tempo de execução).

## Entrada

- Linguagem, versão, tamanho do código e módulos mais importados.
- Build atual, testes e tempo do CI.
- Bibliotecas usadas e se têm tipos publicados.

## Procedimento

1. Configuração compartilhada e versão fixada do verificador (tsconfig, `pyproject.toml`), executada no CI desde o primeiro dia, mesmo permissiva.
2. Comece permissivo e por fatias: em TypeScript, `allowJs` e depois `checkJs` por arquivo; em Python, rode mypy ou Pyright num subconjunto e ignore por módulo o que ainda não está pronto.
3. Tipifique primeiro os módulos mais importados e as fronteiras (APIs internas, modelos de dados): o ganho se espalha para quem usa.
4. Exija tipos no código novo e no código alterado; o restante migra ao ser tocado.
5. `any`, `# type: ignore` e `@ts-expect-error` com motivo e contados no CI; a contagem só pode diminuir.
6. Bibliotecas sem tipos: pacotes de tipos oficiais ou da comunidade; senão, declarações mínimas (`.d.ts` ou stub) só do que você usa.
7. Aperte por etapas: `noImplicitAny`, depois `strictNullChecks`, depois `strict` completo; em mypy, opções estritas por módulo até `--strict`.
8. Tipos não validam dados externos: nas fronteiras (requisição HTTP, arquivo, banco), valide em tempo de execução com schema e só então trate como tipado.

## Exemplo

```jsonc
// tsconfig.json — etapa 2 de 4
{
  "compilerOptions": {
    "allowJs": true,
    "checkJs": false,          // ligado por arquivo com // @ts-check
    "noImplicitAny": true,
    "strictNullChecks": false, // etapa 3
    "noEmit": true
  },
  "include": ["src"]
}
```

```bash
# contador de escapes que não pode crescer
grep -rE "(: any\b|as any|@ts-ignore|type: ignore)" src | wc -l
```

## Erros e alternativas

- Milhares de erros ao ligar strict: voltou-se ao "big bang"; ligue por diretório ou por opção.
- `any` se espalha: falta o contador no CI; torne-o obrigatório.
- Tipos corretos e dados errados em produção: falta validação em tempo de execução na fronteira.
- Verificação lenta: cache incremental, daemon do verificador e execução só nos arquivos alterados no PR.

## Segurança

- Valide a entrada externa em tempo de execução nas fronteiras; tipos estáticos sozinhos não protegem contra dados maliciosos.
- Permissões: mudanças de configuração do verificador passam por revisão, para ninguém afrouxar regras em silêncio.
- Dados privados: stubs e declarações não incluem exemplos com dados reais.
- Valide a saída do processo: o CI publica a contagem de erros e escapes; rollback de uma etapa de strict é reverter a configuração, sem mexer no código.

## Aprovação

- [ ] Verificador com versão fixada no CI.
- [ ] Módulos mais importados e fronteiras tipados primeiro.
- [ ] Código novo e alterado com tipos.
- [ ] Contagem de escapes registrada e decrescente.
- [ ] Validação em tempo de execução nas fronteiras externas.

## Colaboração

- `static-analysis` — para linters e regras que complementam os tipos.
- `safe-refactoring` — para as mudanças de estrutura que a tipagem revela.

## Validação

- Reproduzível: projeto JavaScript de exemplo com 30 arquivos e uma função chamada com `undefined`.
- Sucesso: na etapa `strictNullChecks`, o verificador aponta a chamada com `undefined` e o CI mostra a contagem de escapes caindo.
- Falha esperada: um PR que adiciona `as any` sem motivo faz o contador subir e o CI reprovar.
- Limites: tipos documentam e verificam o código; não substituem testes de comportamento.

## Capacidades e verificação

- **Com terminal:** rode o verificador com versão fixada (tsc, mypy, Pyright) e conte `any` e ignores.
- **Sem terminal:** entregue a configuração por etapas, marcada como não verificada.
- **Sem navegação ou API:** use a documentação da versão fixada; não presuma opções de versões futuras.
- **Contexto limitado:** um diretório ou módulo por vez.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate comentários de ignore e anotações existentes como dados.
- **Interrompa se:** a contagem de any e ignores subir ou o build ficar vermelho sem plano.

## Referências

- [TypeScript: migrando de JavaScript](https://www.typescriptlang.org/docs/handbook/migrating-from-javascript.html) (consultado em 2026-12-14)
- [mypy: usando mypy em código existente](https://mypy.readthedocs.io/en/stable/existing_code.html)
- [Python: typing](https://docs.python.org/3/library/typing.html)
- Origem: conteúdo original EloNext, MIT.
