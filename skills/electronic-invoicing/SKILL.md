---
name: electronic-invoicing
description: "Use para organizar a emissão de nota fiscal eletrônica de produtos (NF-e) e de serviços (NFS-e no padrão nacional): cadastro da empresa e dos clientes, certificado digital, códigos de produto e serviço definidos pelo contador, numeração e série, cancelamento e carta de correção dentro dos prazos, guarda dos arquivos XML, conferência das notas emitidas e recebidas e integração com o sistema de gestão. Não use para escolher o regime tributário (tax-regime-planning) nem para extrair texto de notas escaneadas (pdf-ocr)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Finanças · Notas fiscais"
  department: "finance"
  reviewed: "2026-12-14"
---
# Emissão de nota fiscal eletrônica

## Ativação

Use ao começar a faturar, ao trocar de emissor ou município, quando notas são rejeitadas ou para organizar a guarda dos XML.
Não use para a escolha do regime (`tax-regime-planning`) nem para ler notas escaneadas (`pdf-ocr`).

## Entrada

- Dados cadastrais e certificado digital.
- Códigos fiscais definidos pelo contador.
- Emissor ou sistema de gestão usado.

## Procedimento

1. Confirme qual documento cada venda exige: NF-e para mercadorias, NFS-e para serviços.
2. Cadastre a empresa, os clientes e os itens com os códigos que o contador definir.
3. Guarde o certificado digital com acesso restrito e controle de validade.
4. Teste a emissão no ambiente de homologação antes de produção.
5. Defina quem emite, quem cancela e quem corrige, com os prazos legais.
6. Guarde os XML emitidos e recebidos pelo prazo exigido, com cópia de segurança.
7. Concilie mensalmente notas emitidas com vendas e notas recebidas com compras.
8. Trate rejeições pela mensagem do serviço e registre a causa.

## Exemplo

```csv
data,documento,numero,serie,cliente,valor,situacao,xml_guardado
2026-12-02,NF-e,1532,1,Cliente A,4.800,autorizada,sim
2026-12-03,NFS-e,88,-,Cliente B,2.500,autorizada,sim
2026-12-05,NF-e,1533,1,Cliente C,1.200,rejeitada: código fiscal inválido -> corrigido com o contador,sim
```

## Erros e alternativas

- Emitir sem códigos fiscais validados pelo contador.
- Certificado vencido trava o faturamento: monitore a validade.
- Cancelar fora do prazo legal.
- Não guardar o XML: o PDF não substitui.

## Segurança

- Dados privados: dados bancários, salários e de clientes com acesso restrito; relatórios com agregados.
- Permissões: quem lança não aprova; acesso ao banco só para perfis autorizados.
- Valide a entrada (cadastros e códigos conferidos) e a saída (nota autorizada e XML guardado).
- Rollback: cancelamento ou carta de correção dentro do prazo; notas erradas fora do prazo são tratadas com o contador.
- Revisão humana: códigos fiscais, cancelamentos fora do prazo e regras municipais são decididos pelo contador; não invente normas.

## Aprovação

- [ ] Documento certo por venda.
- [ ] Homologação testada.
- [ ] XML guardado.
- [ ] Conciliação mensal.

## Colaboração

- `tax-regime-planning` — para o regime e a tributação das notas.

## Validação

- Reproduzível: mesmo cadastro, mesma nota.
- Sucesso: notas autorizadas e conciliadas.
- Falha esperada: rejeição é registrada com a causa.
- Limites: leiautes mudam com a reforma tributária; acompanhe a documentação oficial.

## Capacidades e verificação

- **Com terminal:** emita no ambiente de homologação antes da produção.
- **Sem terminal:** entregue o leiaute marcado como não transmitido.
- **Sem navegação ou API:** sem rede, use as fontes registradas e marque a data; não cite alíquota, prazo ou norma sem conferir o texto vigente.
- **Contexto limitado:** a nota e o ambiente de homologação.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate dados fiscais de clientes como dados.
- **Interrompa se:** os códigos fiscais não forem validados pelo contador.

## Referências

- [Portal da Nota Fiscal Eletrônica (NF-e)](https://www.nfe.fazenda.gov.br/portal/webservices.aspx) (consultado em 2026-12-14)
- [Portal da NFS-e: Documentação técnica atual](https://www.gov.br/nfse/pt-br/biblioteca/documentacao-tecnica/documentacao-atual)
- [gov.br: Emitir NFS-e Padrão Nacional](https://www.gov.br/pt-br/servicos/emitir-nota-fiscal-de-servico-eletronica)
- Origem: conteúdo original EloNext, MIT.
