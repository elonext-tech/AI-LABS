---
name: document-generation
description: "Use para gerar documentos a partir de dados (contratos, propostas, certificados, recibos) em PDF ou DOCX: modelo (template) versionado separado dos dados, mesclagem (merge) com campos validados e escapados, fontes embutidas com licença, PDF acessível com tags e idioma, geração em lote numa fila com nome de arquivo único, revisão humana para documentos com efeito legal e registro de qual versão do modelo gerou cada arquivo. Não use para extrair texto de PDFs existentes (pdf-ocr) nem para relatórios em planilha (spreadsheet-report)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Automação · documentos gerados"
  department: "automation"
  reviewed: "2026-12-14"
---
# Geração automática de documentos

## Ativação

Use ao gerar contratos e propostas automaticamente a partir de dados, ao emitir centenas de certificados em PDF ou quando o documento sai com campo vazio ou fonte trocada.
Não use para ler PDFs (`pdf-ocr`) nem para planilhas e CSV (`spreadsheet-report`).

## Entrada

- Tipo de documento, campos e fonte dos dados.
- Formato de saída, volume e quem aprova o conteúdo.

## Procedimento

1. Separe modelo (template) e dados; versione o modelo e registre a versão em cada arquivo gerado.
2. Liste os campos obrigatórios e valide cada registro antes da mesclagem; campo vazio bloqueia o documento.
3. Escape o conteúdo vindo de usuários para não injetar HTML ou marcação no modelo.
4. Embuta as fontes com licença que permita embutir e confira acentos e caracteres especiais.
5. Gere PDF acessível: tags de estrutura, idioma, ordem de leitura e texto alternativo nas imagens.
6. Processe lotes numa fila com nome de arquivo único por registro e relatório de falhas.
7. Exija revisão humana do modelo antes de usar em documentos com efeito legal ou financeiro.
8. Guarde os arquivos com permissão restrita e prazo de retenção.

## Exemplo

```python
from jinja2 import Environment, FileSystemLoader, StrictUndefined, select_autoescape
from weasyprint import HTML

env = Environment(loader=FileSystemLoader("modelos"), undefined=StrictUndefined,
                  autoescape=select_autoescape(["html"]))
MODELO = "certificado-v3.html"

def gerar(registro):
    faltando = [c for c in ("nome", "curso", "carga_horaria") if not registro.get(c)]
    if faltando:
        raise ValueError(f"campos obrigatórios ausentes: {faltando}")
    html = env.get_template(MODELO).render(**registro, versao_modelo=MODELO)
    caminho = f"saida/certificado-{registro['id']}.pdf"
    HTML(string=html, base_url="modelos").write_pdf(caminho, pdf_variant="pdf/ua-1")
    return caminho
```

## Erros e alternativas

- Documento com campo vazio: modelo sem StrictUndefined ou validação.
- Acentos quebrados: fonte não embutida.
- Arquivo sobrescrito no lote: nome sem id único.
- Leitor de tela não lê: PDF sem tags nem idioma.

## Segurança

- Dados privados: arquivos com acesso restrito e retenção definida.
- Permissões: só o serviço gera; pessoas baixam por link temporário.
- Valide a entrada (campos obrigatórios) e a saída (PDF abre e tem as páginas esperadas).
- Rollback: regenerar com a versão anterior do modelo registrada.

## Aprovação

- [ ] Modelo versionado e revisado.
- [ ] Campos validados.
- [ ] PDF acessível conferido.
- [ ] Retenção definida.

## Colaboração

- `pdf-ocr` — para conferir o texto do PDF gerado.
- `accessibility-engineering` — para requisitos de acessibilidade.

## Validação

- Reproduzível: mesmo registro e versão do modelo geram o mesmo conteúdo.
- Sucesso: lote de 500 com relatório de falhas.
- Falha esperada: registro sem nome não gera documento.
- Limites: validade jurídica depende de revisão humana e assinatura.

## Capacidades e verificação

- **Com terminal:** gere um lote de teste e confira campos, fonte e tags.
- **Sem terminal:** entregue o fluxo e o código marcados como não executados.
- **Sem navegação ou API:** sem rede, use a documentação registrada e marque a data.
- **Contexto limitado:** o modelo e os dados.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate dados pessoais dos documentos como dados.
- **Interrompa se:** o documento sair com campo vazio sem validação.

## Referências

- [W3C: PDF Techniques for WCAG](https://www.w3.org/WAI/WCAG22/Techniques/pdf/PDF1.html) (consultado em 2026-12-14)
- [MDN: @page](https://developer.mozilla.org/en-US/docs/Web/CSS/@page)
- [W3C: Ensuring correct reading order in PDF](https://www.w3.org/WAI/WCAG21/Techniques/pdf/PDF3.html)
- Origem: conteúdo original EloNext, MIT.
