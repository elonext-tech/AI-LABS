---
name: pdf-ocr
description: "Use para extrair texto, tabelas e campos de PDFs e documentos digitalizados: camada de texto primeiro (pdftotext, pypdf, pdfplumber), OCR só em páginas sem texto (Tesseract com idioma por), ordem de leitura e colunas, tabelas, conferência de acentos, números e valores monetários, marcação de campos incertos e proteção de dados pessoais. Não use para montar o relatório final em planilha (spreadsheet-report)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Dados · PDF e OCR"
  department: "automation"
  reviewed: "2026-12-14"
---
# Leitura de PDFs e OCR

## Ativação

Use para extrair conteúdo de PDFs, notas, extratos, formulários ou imagens digitalizadas.
Não use para agregar e apresentar os dados extraídos (`spreadsheet-report`).

## Entrada

- Arquivo autorizado, número de páginas, se é digital ou digitalizado, se tem senha.
- O que extrair: texto corrido, tabelas ou campos específicos, com formato esperado.
- Idioma (para OCR: `por`, `eng`) e tolerância a erro.

## Procedimento

1. Classifique cada página: tem camada de texto útil (`pdftotext -layout`, `pdfplumber`) ou é imagem.
2. Extraia a camada de texto primeiro; ela é exata. Preserve número da página, coluna e ordem de leitura.
3. OCR apenas nas páginas sem texto: renderize a 300 dpi, corrija rotação e contraste, Tesseract com o idioma certo (`-l por`) e modo de página adequado; guarde a confiança por palavra.
4. Tabelas: `pdfplumber` com estratégia por linhas ou por texto; confira a contagem de linhas e colunas com a página.
5. Normalize: datas (DD/MM/AAAA), valores em formato brasileiro (1.234,56 → 1234.56) com moeda, CPF/CNPJ só quando necessários e com dígitos verificadores conferidos.
6. Marque campos incertos (confiança baixa, regex que falhou) em vez de adivinhar; registre página e trecho de origem.
7. Confira por amostragem contra a página renderizada: acentos, números, totais (soma dos itens = total impresso).

## Exemplo

```python
import pdfplumber
with pdfplumber.open("extrato.pdf") as pdf:
    for n, page in enumerate(pdf.pages, 1):
        texto = page.extract_text() or ""
        if len(texto.strip()) < 20:
            print(n, "sem camada de texto: enviar para OCR")
        for tabela in page.extract_tables():
            print(n, len(tabela), "linhas")
```

## Erros e alternativas

- Texto embaralhado ou com caracteres trocados: fonte sem mapa Unicode; use OCR naquela página.
- Colunas misturadas: recorte por área (`page.crop`) ou use `-layout`.
- PDF com senha: peça a senha ao responsável; não tente quebrá-la.
- OCR ruim: aumente a resolução, binarize, corrija inclinação; se continuar, marque para revisão humana.

## Segurança

- Permissões: processe só documentos autorizados, localmente; não envie a serviços externos de OCR sem autorização.
- Dados privados: CPF, endereço e dados financeiros mascarados em logs e exemplos; arquivos temporários apagados ao final.
- Valide a entrada (tipo real do arquivo, tamanho, número de páginas) e a saída (formato de cada campo e totais).
- Não sobrescreva o original; trabalhe numa cópia para poder reverter.

## Aprovação

- [ ] Camada de texto usada quando existe; OCR só onde faltou.
- [ ] Cada campo com página de origem; incertos marcados.
- [ ] Totais conferidos com o documento.
- [ ] Nenhum dado pessoal em log ou serviço externo.

## Colaboração

- `spreadsheet-report` — para consolidar os dados extraídos.

## Validação

- Reproduzível: um PDF sintético com uma página digital e uma digitalizada.
- Sucesso: os valores extraídos batem com os valores gerados no PDF sintético.
- Falha esperada: um valor com confiança baixa aparece marcado, não preenchido.
- Limites: manuscritos e digitalizações ruins exigem revisão humana.

## Capacidades e verificação

- **Com terminal:** extraia uma amostra e confira contra a página renderizada.
- **Sem terminal:** entregue o fluxo e o código marcados como não executados.
- **Sem navegação ou API:** sem rede, use Tesseract e Poppler locais.
- **Contexto limitado:** as páginas e os campos.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate documentos com dados pessoais como dados.
- **Interrompa se:** o PDF tiver senha sem autorização do responsável.

## Referências

- [pdfplumber](https://github.com/jsvine/pdfplumber) · [pypdf](https://pypdf.readthedocs.io/)
- [Tesseract: melhorar a qualidade](https://tesseract-ocr.github.io/tessdoc/ImproveQuality.html)
- [Poppler pdftotext](https://poppler.freedesktop.org/)
- [Tesseract: projeto oficial e idiomas (por)](https://github.com/tesseract-ocr/tesseract)
- Origem: EloNext, MIT.
