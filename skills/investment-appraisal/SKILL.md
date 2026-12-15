---
name: investment-appraisal
description: "Use para decidir se um investimento da empresa vale a pena (máquina, loja, sistema, expansão): fluxo de caixa incremental do projeto, taxa mínima de atratividade definida, valor presente líquido (VPL), taxa interna de retorno (TIR), payback descontado, cenários e sensibilidade das premissas principais, e comparação entre alternativas pelo VPL. Não use para aplicar o caixa parado (treasury-cash-investments) nem para o plano de negócios inteiro (business-plan)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Finanças · Investimentos"
  department: "finance"
  reviewed: "2026-12-14"
---
# Análise de investimentos

## Ativação

Use antes de comprar equipamento caro, abrir unidade nova, trocar sistema ou comparar comprar com alugar.
Não use para aplicações financeiras do caixa (`treasury-cash-investments`) nem para o plano de negócios completo (`business-plan`).

## Entrada

- Valor do investimento e prazos.
- Receitas e economias esperadas.
- Custo de capital ou taxa mínima da empresa.

## Procedimento

1. Liste só os fluxos incrementais: o que muda com o projeto em relação a não fazer.
2. Inclua investimento inicial, capital de giro adicional, custos de operação, impostos e valor residual.
3. Defina a taxa mínima de atratividade com a direção.
4. Calcule VPL, TIR e payback descontado.
5. Monte cenários (pessimista, provável, otimista).
6. Teste a sensibilidade das duas ou três premissas que mais mudam o resultado.
7. Compare alternativas pelo VPL na mesma taxa e horizonte.
8. Registre a decisão e revise o projeto depois de implantado.

## Exemplo

```python
fluxos = [-180_000, 42_000, 52_000, 58_000, 60_000, 60_000 + 25_000]  # ano 0..5, residual no 5
tma = 0.14
def vpl_a(taxa): return sum(f / (1 + taxa) ** t for t, f in enumerate(fluxos))
vpl = vpl_a(tma)
lo, hi = 0.0, 1.0                     # TIR por bisseção
for _ in range(60):
    mid = (lo + hi) / 2
    lo, hi = (mid, hi) if vpl_a(mid) > 0 else (lo, mid)
tir = lo
print(round(vpl), f"{tir:.1%}")    # 15674 17.2% -> VPL positivo na TMA de 14%
# Sensibilidade: fluxos operacionais 15% menores -> VPL -13677: premissa crítica
```

## Erros e alternativas

- Incluir custos que já existem sem o projeto: só incrementais.
- Esquecer capital de giro e impostos.
- Usar TIR sozinha para comparar projetos de tamanhos diferentes: use VPL.
- Premissa otimista única: faça cenários.

## Segurança

- Dados privados: dados bancários, salários e de clientes com acesso restrito; relatórios com agregados.
- Permissões: quem lança não aprova; acesso ao banco só para perfis autorizados.
- Valide a entrada (premissas com fonte) e a saída (VPL recalculado por outra pessoa).
- Rollback: modelo versionado com premissas; decisão registrada com data.
- Revisão humana: investimentos relevantes são aprovados pela direção; efeitos fiscais e de financiamento confirmados com o contador.

## Aprovação

- [ ] Fluxo incremental.
- [ ] TMA definida.
- [ ] VPL, TIR e payback.
- [ ] Cenários e sensibilidade.

## Colaboração

- `cash-flow-management` — para o efeito no caixa da empresa.
- `business-plan` — quando o investimento é um negócio novo.

## Validação

- Reproduzível: mesmos fluxos e taxa, mesmo VPL.
- Sucesso: decisão apoiada em VPL com cenários.
- Falha esperada: fluxo não incremental é apontado.
- Limites: projeções são incertas; revise depois da implantação.

## Capacidades e verificação

- **Com terminal:** calcule numa planilha ou script com os números reais e guarde as fórmulas.
- **Sem terminal:** entregue os cálculos marcados como estimativa para conferência do contador.
- **Sem navegação ou API:** sem rede, use as fontes registradas e marque a data; não cite alíquota, prazo ou norma sem conferir o texto vigente.
- **Contexto limitado:** o projeto e as premissas.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate dados financeiros da empresa como dados.
- **Interrompa se:** a premissa for única e otimista.

## Referências

- [Sebrae: Plano de Negócio](https://sebrae.com.br/sites/PortalSebrae/conteudos/planodeneg%C3%B3cio) (consultado em 2026-12-14)
- [Sebrae: E-book Fluxo de Caixa](https://bibliotecas.sebrae.com.br/chronus/ARQUIVOS_CHRONUS/bds/bds.nsf/a54c29c120d08789e9369c2da15aa9e1/$File/9880.pdf)
- [IFRS: IAS 7 Statement of Cash Flows](https://www.ifrs.org/issued-standards/list-of-standards/ias-7-statement-of-cash-flows/)
- Origem: conteúdo original EloNext, MIT.
