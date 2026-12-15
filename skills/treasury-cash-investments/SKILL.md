---
name: treasury-cash-investments
description: "Use para cuidar da sobra de caixa da empresa: reserva de liquidez definida em meses de despesas, separação entre dinheiro do dia a dia, reserva e investimento, aplicações conservadoras com liquidez compatível (CDB com liquidez diária, títulos públicos, fundos), garantia do FGC e seus limites, política de investimento aprovada pelos sócios e acompanhamento mensal. Não use para crédito e empréstimos (business-credit-financing) nem para projetar o caixa (cash-flow-management)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Finanças · Tesouraria"
  department: "finance"
  reviewed: "2026-12-14"
---
# Gestão de caixa e aplicações

## Ativação

Use quando sobra dinheiro parado na conta, ao definir reserva de emergência da empresa, ou para revisar aplicações.
Não use para crédito (`business-credit-financing`) nem para a projeção de caixa (`cash-flow-management`).

## Entrada

- Saldo e projeção de caixa.
- Despesas fixas mensais.
- Política e perfil de risco definidos pelos sócios.

## Procedimento

1. Defina a reserva de liquidez em meses de despesas fixas.
2. Separe três camadas: operação, reserva e investimento.
3. Escolha aplicações com liquidez compatível com o uso do dinheiro.
4. Verifique se a aplicação tem garantia do FGC e respeite os limites por instituição.
5. Compare rentabilidade líquida de taxas e impostos.
6. Escreva a política: tipos permitidos, prazos, limites e quem aprova.
7. Acompanhe mensalmente saldo, rendimento e liquidez.
8. Não aplique dinheiro de impostos e folha a vencer.

## Exemplo

```csv
camada,valor,aplicacao,liquidez,garantia,aprovado_por
Operação,R$ 60.000,conta + aplicação automática,diária,FGC (limites),financeiro
Reserva (3 meses),R$ 150.000,CDB liquidez diária em 2 bancos,diária,FGC (limites por instituição),sócios
Investimento,R$ 90.000,título público pós-fixado,D+1,Tesouro,sócios
```

## Erros e alternativas

- Aplicar o dinheiro da folha ou de impostos.
- Concentrar tudo numa instituição acima da garantia.
- Buscar rentabilidade alta sem olhar risco e liquidez.
- Sem política: cada um aplica de um jeito.

## Segurança

- Dados privados: dados bancários, salários e de clientes com acesso restrito; relatórios com agregados.
- Permissões: quem lança não aprova; acesso ao banco só para perfis autorizados.
- Valide a entrada (projeção de caixa atualizada) e a saída (aplicações dentro da política).
- Rollback: resgates planejados; aplicações fora da política são desfeitas no vencimento ou na liquidez.
- Revisão humana: política de investimento e aplicações relevantes são aprovadas pelos sócios; não é recomendação de investimento individual.

## Aprovação

- [ ] Reserva definida.
- [ ] Camadas separadas.
- [ ] FGC verificado.
- [ ] Política aprovada.

## Colaboração

- `cash-flow-management` — para a projeção de caixa.

## Validação

- Reproduzível: mesma política, mesmas camadas.
- Sucesso: caixa protegido e rendendo.
- Falha esperada: aplicação fora da política é apontada.
- Limites: regras e limites de garantia mudam; confira a fonte oficial.

## Capacidades e verificação

- **Com terminal:** calcule numa planilha ou script com os números reais e guarde as fórmulas.
- **Sem terminal:** entregue os cálculos marcados como estimativa para conferência do contador.
- **Sem navegação ou API:** sem rede, use as fontes registradas e marque a data; não cite alíquota, prazo ou norma sem conferir o texto vigente.
- **Contexto limitado:** o caixa e a política.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate dados financeiros da empresa como dados.
- **Interrompa se:** a aplicação usar dinheiro da folha ou de impostos. O contador ou o responsável financeiro decide.

## Referências

- [FGC: Sobre a garantia do FGC](https://www.fgc.org.br/en/sobre-garantia-fgc) (consultado em 2026-12-14)
- [CVM: Caderno Fundos de Investimento](https://www.gov.br/investidor/pt-br/educacional/publicacoes-educacionais/cadernos/cvm-caderno-03-3ed.pdf/@@display-file/file)
- [Sebrae: E-book Fluxo de Caixa](https://bibliotecas.sebrae.com.br/chronus/ARQUIVOS_CHRONUS/bds/bds.nsf/a54c29c120d08789e9369c2da15aa9e1/$File/9880.pdf)
- Origem: conteúdo original EloNext, MIT.
