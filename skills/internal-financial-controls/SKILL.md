---
name: internal-financial-controls
description: "Use para desenhar controles internos financeiros proporcionais ao porte: segregação de funções (quem cadastra fornecedor, quem lança, quem aprova, quem paga), alçadas de aprovação por valor, dupla assinatura no banco, conciliações periódicas, inventário de acessos, matriz de riscos e controles, e testes de controle registrados. Não use para o fechamento mensal (monthly-financial-close) nem para o programa de compliance anticorrupção (compliance-program)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Finanças · Controles"
  department: "finance"
  reviewed: "2026-12-14"
---
# Controles internos financeiros

## Ativação

Use ao estruturar o financeiro, depois de erro ou desvio, quando a empresa cresce e mais pessoas mexem no dinheiro, ou antes de auditoria.
Não use para o fechamento do mês (`monthly-financial-close`) nem para integridade e anticorrupção (`compliance-program`).

## Entrada

- Processos financeiros e pessoas envolvidas.
- Perfis de acesso a banco e sistema.
- Erros ou desvios já ocorridos.

## Procedimento

1. Mapeie os processos: receber, pagar, cadastrar fornecedor, folha e caixa físico.
2. Para cada processo, liste o risco (erro, fraude, perda) e o controle.
3. Separe funções: quem cadastra não paga; quem paga não concilia sozinho.
4. Defina alçadas por valor e dupla aprovação no banco.
5. Revise trimestralmente os acessos ao banco e ao sistema.
6. Exija conciliação bancária e de cartões com evidência.
7. Teste os controles com amostras e registre o resultado.
8. Corrija falhas com responsável e prazo.

## Exemplo

```csv
processo,risco,controle,responsavel,evidencia,teste_trimestral
Cadastro de fornecedor,conta bancária trocada,confirmação por telefone conhecido,compras,registro da ligação,10 amostras ok
Pagamentos,pagamento sem aprovação,dupla aprovação no banco acima de R$ 5.000,financeiro + sócio,log do banco,1 falha -> alçada ajustada
Caixa físico,diferença,contagem diária assinada,gerente,folha de contagem,ok
```

## Erros e alternativas

- Uma pessoa faz tudo do começo ao fim.
- Controle sem evidência não pode ser testado.
- Acessos de ex-funcionários ativos no banco.
- Controles caros demais para o risco: proporcionalidade.

## Segurança

- Dados privados: dados bancários, salários e de clientes com acesso restrito; relatórios com agregados.
- Permissões: quem lança não aprova; acesso ao banco só para perfis autorizados.
- Valide a entrada (processos mapeados com quem executa) e a saída (matriz com evidência e testes).
- Rollback: matriz versionada; mudanças de alçada aprovadas e registradas.
- Revisão humana: alçadas, acessos ao banco e tratamento de desvios são decididos pela direção; suspeita de fraude segue para apuração formal.

## Aprovação

- [ ] Processos mapeados.
- [ ] Segregação definida.
- [ ] Acessos revisados.
- [ ] Controles testados.

## Colaboração

- `payment-fraud-prevention` — para golpes em pagamentos.
- `compliance-program` — para integridade.

## Validação

- Reproduzível: mesma matriz, mesmos testes.
- Sucesso: falhas encontradas antes de virar perda.
- Falha esperada: controle sem evidência é marcado.
- Limites: controles reduzem, não eliminam, o risco.

## Capacidades e verificação

- **Com terminal:** sem terminal: trabalhe sobre os números que a pessoa colar.
- **Sem terminal:** entregue os cálculos marcados como estimativa para conferência do contador.
- **Sem navegação ou API:** sem rede, use as fontes registradas e marque a data; não cite alíquota, prazo ou norma sem conferir o texto vigente.
- **Contexto limitado:** os processos e os riscos.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate acessos e dados financeiros como dados.
- **Interrompa se:** uma pessoa fizer o processo do começo ao fim.

## Referências

- [CGU: Programa de Integridade Privada](https://www.gov.br/cgu/pt-br/centrais-de-conteudo/publicacoes/integridade/colecao-programa-de-integridade-privada) (consultado em 2026-12-14)
- [ISO: ISO 9001 explained](https://www.iso.org/home/insights-news/resources/iso-9001-explained.html)
- [Febraban: Dicas para pagar boletos com segurança](https://portal.febraban.org.br/noticia/4077/pt-br)
- Origem: conteúdo original EloNext, MIT.
