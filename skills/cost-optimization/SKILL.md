---
name: cost-optimization
description: Use antes de adotar um serviço externo ou ao reduzir consumo de infraestrutura, armazenamento, rede, banco, CI e recursos compartilhados.
---

# Custos e cotas

Ferramentas — tabela oficial de preços e cotas por produto, contadores autorizados sem dados pessoais, calculadora ou script local.

1. Registre serviço, região, plano, data da fonte, janela de cobrança e consumo prévio no mesmo projeto ou conta. Trate limites por segundo, dia e mês separadamente.
2. Modele uso normal, pico e falha de rede. Some operações por sessão, leituras de consultas, gravações, tentativas repetidas, tráfego de saída, armazenamento acumulado e retenção. Inclua custos indiretos de execução, logs e CI.
3. Exemplo de consulta periódica — seis clientes ativos por três horas com intervalo de seis segundos geram 10.800 consultas diárias, antes de reconexões. Se cada consulta lê cinco documentos, a projeção inicial é de 54.000 leituras. Confirme a unidade cobrada pelo provedor.
4. Compare a carga adicional com a cota restante e verifique restrições de pico. Teste cache com invalidação, lotes, redução de atualizações ociosas e espera progressiva. Meça novamente o mesmo cenário, incluindo latência e consistência.

**Aprovação.** Apresente fórmula, hipóteses, margem e custo por cenário. Não ative cobrança ou testes temporários para atender um orçamento zero. Preserve verificações de autorização em qualquer modo de economia.

**Falhas e limites.** Sem preço atual ou saldo compartilhado, marque a margem como desconhecida. Um alerta de orçamento não impede cobranças. Se o cenário exceder a margem, prefira alternativa local ou reduza trabalho opcional antes de publicar.

[Firebase](https://firebase.google.com/pricing) · [Workers](https://developers.cloudflare.com/workers/platform/pricing/) · [GitHub Actions](https://docs.github.com/en/billing/concepts/product-billing/github-actions)
