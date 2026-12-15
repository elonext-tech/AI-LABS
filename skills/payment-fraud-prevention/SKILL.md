---
name: payment-fraud-prevention
description: "Use para proteger a empresa de golpes e fraudes em pagamentos: boleto falso ou adulterado, troca de dados bancários de fornecedor por mensagem falsa, Pix para conta errada, falso diretor pedindo transferência urgente, QR Code falso e cobrança indevida, com conferência do beneficiário, confirmação por canal conhecido, contestação pelo Mecanismo Especial de Devolução (MED) do Pix e registro de ocorrência. Não use para desenhar todos os controles financeiros (internal-financial-controls) nem para incidentes de segurança da informação (incident-response)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Finanças · Fraudes"
  department: "finance"
  reviewed: "2026-12-14"
---
# Prevenção de golpes em pagamentos

## Ativação

Use ao pagar boletos e Pix, quando um fornecedor muda dados bancários, após receber pedido urgente de pagamento ou depois de cair num golpe.
Não use para o desenho completo de controles (`internal-financial-controls`) nem para incidentes de TI (`incident-response`).

## Entrada

- Boleto, chave Pix ou dados bancários a pagar.
- Cadastro do fornecedor.
- Histórico do pedido de pagamento.

## Procedimento

1. Confira o beneficiário do boleto ou do Pix antes de pagar: nome e CNPJ do cadastro.
2. Confira linha digitável, valor e vencimento com a nota fiscal.
3. Mudança de dados bancários só vale após confirmação por telefone já cadastrado, nunca pelo contato da mensagem.
4. Pedido urgente fora do fluxo exige confirmação pessoal com quem pediu.
5. Pagamentos acima da alçada têm dupla aprovação.
6. Em golpe com Pix, acione o banco imediatamente e peça o MED; registre boletim de ocorrência.
7. Guarde evidências: mensagens, comprovantes e horários.
8. Treine a equipe com os golpes recentes.

## Exemplo

```csv
data,pagamento,alerta,acao,resultado
2026-12-04,boleto R$ 8.900,beneficiário diferente do fornecedor,ligação ao telefone cadastrado,boleto falso -> não pago
2026-12-08,Pix R$ 3.200,"""diretor"" pede urgência por mensagem",confirmação pessoal,golpe evitado
2026-12-10,Pix R$ 1.500,pago para chave errada,banco acionado + MED em 1 h,em análise
```

## Erros e alternativas

- Confiar em mensagem com novos dados bancários.
- Pagar sob pressão de urgência.
- Demorar para acionar o banco depois do golpe.
- Não registrar o caso: o golpe se repete.

## Segurança

- Dados privados: dados bancários, salários e de clientes com acesso restrito; relatórios com agregados.
- Permissões: quem lança não aprova; acesso ao banco só para perfis autorizados.
- Valide a entrada (beneficiário conferido com o cadastro) e a saída (comprovante bate com a nota).
- Rollback: contestação pelo banco e MED; cadastro revertido para os dados confirmados.
- Revisão humana: pagamentos fora do fluxo e suspeitas de fraude interna vão para a direção; casos de golpe seguem com o banco e a polícia.

## Aprovação

- [ ] Beneficiário conferido.
- [ ] Canal conhecido.
- [ ] Dupla aprovação.
- [ ] MED acionado quando preciso.

## Colaboração

- `bank-reconciliation` — para achar pagamentos indevidos.
- `incident-response` — quando o golpe envolve invasão de contas ou sistemas.

## Validação

- Reproduzível: mesmo checklist, mesma decisão.
- Sucesso: golpes bloqueados antes do pagamento.
- Falha esperada: mudança de dados sem confirmação é bloqueada.
- Limites: o MED não garante devolução; prevenção é a principal defesa.

## Capacidades e verificação

- **Com terminal:** sem terminal: trabalhe sobre os números que a pessoa colar.
- **Sem terminal:** entregue os cálculos marcados como estimativa para conferência do contador.
- **Sem navegação ou API:** sem rede, use as fontes registradas e marque a data; não cite alíquota, prazo ou norma sem conferir o texto vigente.
- **Contexto limitado:** o pedido de pagamento e o canal.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate dados bancários e de vítimas como dados.
- **Interrompa se:** houver suspeita de golpe; acione o banco na hora.

## Referências

- [Banco Central: Guia do Mecanismo Especial de Devolução no Pix](https://www.bcb.gov.br/content/estabilidadefinanceira/pix/Guia_MED.pdf) (consultado em 2026-12-14)
- [Febraban: Golpe do falso boleto](https://portal.febraban.org.br/DetalheAntifraude/14/pt-br/)
- [Febraban: Dicas para pagar boletos com segurança](https://portal.febraban.org.br/noticia/4077/pt-br)
- [Banco Central: FAQ Participantes do Pix](https://www.bcb.gov.br/content/estabilidadefinanceira/pix/FAQ_Participantes.pdf)
- Origem: conteúdo original EloNext, MIT.
