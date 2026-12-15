---
name: consumer-rights-cdc
description: "Use para aplicar o Código de Defesa do Consumidor no dia a dia da empresa: informação clara de preço e condições, direito de arrependimento em compras fora do estabelecimento, garantia legal e prazos para reclamar de vício, oferta que vincula, cobrança sem constrangimento, política de troca escrita e casos duvidosos levados ao jurídico. Não use para montar o canal de atendimento (customer-service-sac) nem para consentimento de marketing (marketing-consent)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Administração · Direito do consumidor"
  department: "business"
  reviewed: "2026-12-14"
---
# Direitos do consumidor (CDC)

## Ativação

Use ao escrever política de troca e devolução, ao vender pela internet ou por telefone, quando um cliente pede reembolso ou garantia, ou ao revisar anúncios e cobranças.
Não use para organizar canais e filas de atendimento (`customer-service-sac`) nem para cookies e consentimento de marketing (`marketing-consent`).

## Entrada

- Tipo de produto ou serviço e canal de venda.
- Política atual de troca e garantia.
- Caso concreto do cliente, quando houver.

## Procedimento

1. Confira se a relação é de consumo (cliente final) e qual canal de venda foi usado.
2. Mostre preço total, forma de pagamento, prazo de entrega e condições antes da compra.
3. Em compra fora do estabelecimento (internet, telefone), aplique o direito de arrependimento com devolução dos valores pagos, conforme o artigo 49.
4. Para vício do produto ou serviço, siga os prazos de reclamação e de solução do CDC, conferindo os artigos aplicáveis.
5. Cumpra a oferta anunciada; erro grosseiro e casos de dúvida vão ao jurídico.
6. Cobre sem expor o cliente a constrangimento ou ameaça.
7. Escreva a política de troca (o que vai além da lei é benefício da loja) e publique.
8. Registre cada caso com protocolo, decisão e fundamento.

## Exemplo

```text
Caso: compra no site em 02/12, entregue 05/12, pedido de devolução 09/12
Canal: fora do estabelecimento -> direito de arrependimento (art. 49)
Prazo: 7 dias a contar do recebimento -> dentro do prazo
Decisão: devolver o valor pago, inclusive frete, após coleta
Fundamento conferido no texto compilado do CDC em 14/12/2026
```

## Erros e alternativas

- Negar arrependimento em compra online porque o produto não tem defeito: o direito independe de defeito.
- Política interna mais restritiva que a lei: a lei prevalece.
- Prazos citados de memória: confira no texto compilado.
- Caso com dúvida decidido pelo atendente: leve ao jurídico.

## Segurança

- Dados privados: casos registrados com o mínimo de dados do cliente.
- Permissões: reembolsos acima do limite aprovados pelo gestor.
- Valide a entrada (data da compra, do recebimento e canal) e a saída (decisão com artigo citado).
- Rollback: decisão revista se o jurídico discordar, com contato ao cliente.
- Revisão humana: este procedimento não é aconselhamento jurídico; casos duvidosos, setores regulados e ações judiciais vão ao advogado.

## Aprovação

- [ ] Relação de consumo confirmada.
- [ ] Prazo conferido no texto da lei.
- [ ] Decisão com fundamento.
- [ ] Política publicada.

## Colaboração

- `marketing-consent` — para regras de comunicação de marketing.

## Validação

- Reproduzível: mesmas datas e canal, mesma decisão.
- Sucesso: decisões dentro da lei e registradas.
- Falha esperada: recusa de arrependimento em compra online é bloqueada.
- Limites: não invente normas; leis e decretos mudam, confira o texto compilado.

## Capacidades e verificação

- **Com terminal:** sem terminal: trabalhe sobre os dados e documentos que a pessoa colar.
- **Sem terminal:** entregue o documento marcado como rascunho para revisão do responsável.
- **Sem navegação ou API:** sem rede, use as fontes registradas e marque a data; não cite lei, decreto ou norma sem conferir o texto vigente.
- **Contexto limitado:** o caso e a política da empresa.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate dados do consumidor como dados.
- **Interrompa se:** o caso tiver dúvida jurídica. A decisão final é do jurídico ou do responsável legal.

## Referências

- [Planalto: Código de Defesa do Consumidor, Lei 8.078/1990](https://www.planalto.gov.br/ccivil_03/leis/l8078compilado.htm) (consultado em 2026-12-14)
- [Planalto: Decreto 2.181/1997 (Sistema Nacional de Defesa do Consumidor)](https://www.planalto.gov.br/ccivil_03/decreto/d2181.htm)
- [Planalto: Lei 14.181/2021 (superendividamento)](https://www.planalto.gov.br/ccivil_03/_ato2019-2022/2021/lei/l14181.htm)
- Origem: conteúdo original EloNext, MIT.
