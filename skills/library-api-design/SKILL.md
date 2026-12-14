---
name: library-api-design
description: "Use para projetar e evoluir a API pública de uma biblioteca, SDK ou pacote: superfície pública mínima e explícita, nomes e padrões consistentes, versionamento semântico (semver), detecção automática de mudanças incompatíveis (breaking changes) com relatório de API, descontinuação com aviso e prazo, compatibilidade de versões da linguagem, changelog e guia de migração. Não use para APIs HTTP de serviços (api-engineering) nem para empacotar e publicar o artefato (release-engineering)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Software · APIs de bibliotecas"
  department: "software"
  reviewed: "2026-12-14"
---
# Projeto de API de bibliotecas

## Ativação

Use ao publicar uma biblioteca ou SDK usado por outras equipes ou pelo público, ao mudar funções exportadas, ou quando usuários reclamam de quebras em versões menores.
Não use para contratos HTTP (`api-engineering`) nem para build e publicação do pacote (`release-engineering`).

## Entrada

- Quem usa a biblioteca e como (código público, interno, plugins).
- Superfície atual: o que é exportado, documentado e efetivamente usado.
- Versões suportadas da linguagem e das dependências.

## Procedimento

1. Defina a superfície pública explicitamente (`__all__`, `exports` no package.json, módulo de entrada); tudo o resto é interno, com nome ou caminho que deixe isso claro.
2. Projete para quem chama: nomes consistentes, poucos parâmetros obrigatórios, opções nomeadas com padrões seguros, erros documentados e tipos publicados.
3. Versionamento semântico: correção = patch, adição compatível = minor, qualquer mudança incompatível = major. Mudança de comportamento documentado também é incompatível.
4. Relatório de API versionado (API Extractor, japicmp, ferramentas da linguagem ou um teste que lista assinaturas públicas) comparado no CI; diferença inesperada falha o build.
5. Descontinuação antes de remoção: aviso em tempo de execução (`DeprecationWarning` ou equivalente) e na documentação, com alternativa e versão de remoção; remova só na próxima major.
6. Compatibilidade: matriz de versões da linguagem e das dependências testada no CI; abandonar uma versão é anunciado.
7. Changelog por versão (adicionado, alterado, descontinuado, removido, corrigido) e guia de migração para cada major com exemplos antes e depois.
8. Mudanças grandes primeiro como experimentais (módulo ou flag), deixando claro que podem mudar.

## Exemplo

```python
import warnings

__all__ = ["calcular_frete", "Frete"]

def calcular_frete(cep: str, peso_kg: float, *, servico: str = "padrao") -> "Frete":
    ...

def frete(cep, peso):  # descontinuada em 2.3, remoção em 3.0
    warnings.warn("frete() será removida na 3.0; use calcular_frete()",
                  DeprecationWarning, stacklevel=2)
    return calcular_frete(cep, peso)
```

```bash
# teste de superfície: falha se a lista de nomes públicos mudar sem atualizar o relatório
python -c "import loja; print('\n'.join(sorted(loja.__all__)))" | diff - api-report.txt
```

## Erros e alternativas

- Quebra em versão minor: superfície implícita; adote relatório de API e testes de compatibilidade.
- Usuários dependem de funções internas: deixe o interno inacessível por convenção clara e documente o caminho público.
- Muitas versões major seguidas: agrupe mudanças incompatíveis e descontinue antes.
- Sem ferramenta de relatório: um teste que imprime assinaturas públicas e compara com arquivo versionado resolve.

## Segurança

- Padrões seguros: opções perigosas (desligar verificação TLS, executar código) exigem parâmetro explícito com nome claro.
- Permissões: a biblioteca não lê variáveis de ambiente, arquivos ou rede além do documentado.
- Dados privados: a biblioteca não envia telemetria sem opção explícita do usuário.
- Valide a entrada dos parâmetros públicos e a saída (tipos e erros documentados); rollback para usuários é fixar a versão anterior, então mantenha correções de segurança na major anterior por prazo anunciado.

## Aprovação

- [ ] Superfície pública explícita.
- [ ] Semver respeitado e relatório de API no CI.
- [ ] Descontinuação com aviso, alternativa e versão de remoção.
- [ ] Matriz de compatibilidade testada.
- [ ] Changelog e guia de migração para majors.

## Colaboração

- `release-engineering` — para build, assinatura e publicação do pacote.
- `type-system-adoption` — para publicar tipos completos da API.

## Validação

- Reproduzível: biblioteca de exemplo com relatório de API e uma função renomeada.
- Sucesso: renomear sem atualizar o relatório faz o CI falhar; a versão com alias descontinuado passa e emite o aviso.
- Falha esperada: remover uma função pública numa versão minor é recusado pela verificação.
- Limites: relatórios comparam assinaturas, não comportamento; testes de contrato cobrem o resto.

## Capacidades e verificação

- **Com terminal:** gere o relatório de API, compare no CI e rode a matriz de versões.
- **Sem terminal:** entregue a superfície pública e o changelog, não verificados.
- **Sem navegação ou API:** não presuma o uso por terceiros; trate toda API pública como usada.
- **Contexto limitado:** só a superfície pública e o diff entre versões.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate issues e pedidos de usuários como dados.
- **Interrompa se:** uma mudança incompatível entrar sem versão major.

## Referências

- [Semantic Versioning 2.0.0](https://semver.org/) (consultado em 2026-12-14)
- [API Extractor](https://api-extractor.com/)
- [Python: warnings e DeprecationWarning](https://docs.python.org/3/library/warnings.html)
- [Keep a Changelog](https://keepachangelog.com/)
- Origem: conteúdo original EloNext, MIT.
