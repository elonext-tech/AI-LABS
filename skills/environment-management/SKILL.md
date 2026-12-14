---
name: environment-management
description: "Use para organizar ambientes de desenvolvimento, staging e produção: paridade entre eles (mesma imagem, mesma infraestrutura por código, mesmas versões), diferenças só por configuração, contas ou projetos separados por ambiente, ambientes efêmeros de preview por pull request, dados fictícios ou anonimizados fora da produção, acesso mais restrito em produção e limpeza automática do que não é usado. Não use para o pipeline de deploy (deployment-engineering) nem para infraestrutura como código em si (infrastructure-as-code)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Cloud · ambientes"
  department: "cloud"
  reviewed: "2026-12-14"
---
# Gestão de ambientes

## Ativação

Use quando bugs só aparecem em produção porque staging é diferente, ao criar ambientes de preview por PR, ao separar contas da nuvem por ambiente ou quando dados reais aparecem em teste.
Não use para o pipeline de publicação (`deployment-engineering`) nem para escrever o código da infraestrutura (`infrastructure-as-code`).

## Entrada

- Ambientes existentes, como são criados e o que difere entre eles.
- Dados usados fora da produção e quem acessa cada ambiente.

## Procedimento

1. Liste as diferenças entre staging e produção (versões, tamanhos, serviços, configurações) e elimine as que não são intencionais (paridade).
2. Mesma imagem e mesmo código de infraestrutura em todos os ambientes; só a configuração muda, por variáveis versionadas.
3. Separe contas ou projetos por ambiente, com permissões e orçamento próprios; produção com acesso mais restrito.
4. Crie ambientes efêmeros de preview por pull request, destruídos automaticamente ao fechar.
5. Fora da produção, use dados fictícios ou anonimizados; nunca cópia direta com dados pessoais.
6. Segredos diferentes por ambiente; nada de credencial de produção em staging.
7. Identifique visualmente o ambiente (faixa ou cor) para evitar ações por engano.
8. Limpe recursos esquecidos e acompanhe o custo por ambiente.

## Exemplo

```yaml
# preview por PR: criado ao abrir e destruído ao fechar
on:
  pull_request: { types: [opened, synchronize, closed] }
jobs:
  preview:
    if: github.event.action != 'closed'
    steps:
      - run: ./infra/aplicar.sh --ambiente "pr-${{ github.event.number }}" --dados ficticios
  limpar:
    if: github.event.action == 'closed'
    steps:
      - run: ./infra/destruir.sh --ambiente "pr-${{ github.event.number }}"
```

## Erros e alternativas

- Bug só em produção: versões ou serviços diferentes em staging.
- Dado real vazado de teste: cópia da produção sem anonimizar.
- Ação em produção por engano: ambientes indistinguíveis.
- Custo crescendo: previews nunca destruídos.

## Segurança

- Dados privados: nada de dados pessoais reais fora da produção.
- Permissões: contas separadas e acesso mínimo em produção.
- Valide a entrada (lista de diferenças) e a saída (ambientes iguais exceto configuração).
- Rollback: ambientes recriados a partir do código; previews descartáveis.

## Aprovação

- [ ] Diferenças não intencionais eliminadas.
- [ ] Contas separadas por ambiente.
- [ ] Previews efêmeros com limpeza.
- [ ] Sem dados reais fora da produção.

## Colaboração

- `deployment-engineering` — para promover o mesmo build entre ambientes.
- `secrets-management` — para segredos por ambiente.

## Validação

- Reproduzível: comparação automática de versões e configurações entre ambientes.
- Sucesso: só as diferenças previstas aparecem.
- Falha esperada: tentativa de usar credencial de produção em staging é negada.
- Limites: tamanho e tráfego de staging raramente igualam produção.

## Capacidades e verificação

- **Com terminal:** compare versões e serviços entre staging e produção.
- **Sem terminal:** entregue plano e comandos marcados como não executados.
- **Sem navegação ou API:** sem rede, use a documentação registrada e marque a data.
- **Contexto limitado:** os ambientes e suas configurações.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate cópias de dados como dados.
- **Interrompa se:** a cópia de produção não for anonimizada.

## Referências

- [Azure Well-Architected Framework: Operational Excellence checklist](https://learn.microsoft.com/en-us/azure/well-architected/operational-excellence/checklist) (consultado em 2026-12-14)
- [The Twelve-Factor App: Dev/prod parity](https://12factor.net/dev-prod-parity)
- [GitHub Docs: Deployment environments](https://docs.github.com/en/actions/concepts/workflows-and-actions/deployment-environments)
- Origem: conteúdo original EloNext, MIT.
