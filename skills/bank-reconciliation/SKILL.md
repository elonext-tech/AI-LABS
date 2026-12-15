---
name: bank-reconciliation
description: "Use para conferir se o financeiro bate com o banco: extrato importado por arquivo do banco (OFX ou CNAB) ou API, casamento de cada lançamento com título pago ou recebido por valor, data e identificador (Pix, boleto, cartão), tarifas e juros lançados, recebimentos de cartão conferidos com a agenda da adquirente, diferenças investigadas no mesmo dia e saldo final igual ao extrato. Não use para projetar o caixa (cash-flow-management) nem para integrar gateways de pagamento no sistema (payment-integration)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Finanças · Conciliação"
  department: "finance"
  reviewed: "2026-12-14"
---
# Conciliação bancária

## Ativação

Use quando o saldo do sistema não bate com o banco, quando recebimentos ficam sem baixa, ao fechar o mês ou ao trocar de banco.
Não use para projeção de caixa (`cash-flow-management`) nem para integração técnica de pagamentos (`payment-integration`).

## Entrada

- Extratos bancários do período.
- Títulos pagos e recebidos no sistema.
- Agenda de recebíveis de cartão.

## Procedimento

1. Importe o extrato por arquivo do banco ou API, sem digitar.
2. Case automaticamente por identificador (id do Pix, nosso número do boleto, NSU do cartão), depois por valor e data.
3. Revise manualmente o que sobrou sem par.
4. Lance tarifas, juros, IOF e estornos que só aparecem no extrato.
5. Confira recebimentos de cartão com a agenda da adquirente, considerando taxas e prazos.
6. Investigue diferenças no mesmo dia e registre a causa.
7. Feche o dia com saldo do sistema igual ao do extrato.
8. No fechamento do mês, guarde o relatório de conciliação assinado por quem conferiu.

## Exemplo

```text
Conciliação 13/12 — conta 1234-5
Extrato: 214 lançamentos | Casados automático: 201 | Manual: 11 | Pendentes: 2
Pendente 1: crédito Pix R$ 1.250,00 sem título -> cliente pagou 2 boletos juntos (resolvido)
Pendente 2: débito R$ 89,90 "TAR PACOTE" -> tarifa lançada
Saldo sistema R$ 48.312,44 = saldo extrato R$ 48.312,44
```

## Erros e alternativas

- Digitar extrato à mão: erros de digitação; importe o arquivo.
- Casar só por valor: dois títulos iguais trocam de cliente; use o identificador.
- Deixar pendências para o fim do mês: viram bola de neve.
- Ignorar taxas de cartão: o recebido é menor que a venda.

## Segurança

- Dados privados: dados bancários, salários e de clientes com acesso restrito; relatórios com agregados.
- Permissões: quem lança não aprova; acesso ao banco só para perfis autorizados.
- Valide a entrada (extrato completo do período) e a saída (saldo do sistema igual ao do extrato).
- Rollback: casamentos errados podem ser desfeitos com registro antes do fechamento do mês.
- Revisão humana: lançamentos sem explicação depois da investigação vão ao gestor financeiro e ao contador.

## Aprovação

- [ ] Extrato importado.
- [ ] Casamento por identificador.
- [ ] Pendências investigadas no dia.
- [ ] Saldo igual ao extrato.

## Colaboração

- `cash-flow-management` — para atualizar o realizado do caixa.

## Validação

- Reproduzível: mesmo extrato, mesmos casamentos.
- Sucesso: saldo conciliado todo dia.
- Falha esperada: crédito sem título fica pendente e é investigado.
- Limites: formatos de extrato variam por banco.

## Capacidades e verificação

- **Com terminal:** importe o extrato (OFX ou CSV) num script e case pelo identificador.
- **Sem terminal:** entregue os cálculos marcados como estimativa para conferência do contador.
- **Sem navegação ou API:** sem rede, use as fontes registradas e marque a data; não cite alíquota, prazo ou norma sem conferir o texto vigente.
- **Contexto limitado:** o extrato e os lançamentos.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate dados bancários como dados.
- **Interrompa se:** a diferença não for explicada.

## Referências

- [Banco Central: FAQ Participantes do Pix](https://www.bcb.gov.br/content/estabilidadefinanceira/pix/FAQ_Participantes.pdf) (consultado em 2026-12-14)
- [Sebrae: E-book Fluxo de Caixa](https://bibliotecas.sebrae.com.br/chronus/ARQUIVOS_CHRONUS/bds/bds.nsf/a54c29c120d08789e9369c2da15aa9e1/$File/9880.pdf)
- [CPC 03: Demonstração dos Fluxos de Caixa](https://www.cpc.org.br/CPC/Documentos-Emitidos/Pronunciamentos/Pronunciamento?Id=34)
- Origem: conteúdo original EloNext, MIT.
