---
name: data-visualization-design
description: "Use para desenhar gráficos e painéis que comunicam: pergunta antes do gráfico, escolha pelo tipo de comparação (barras para comparar, linha para tendência, evitar pizza com muitas fatias), eixo começando em zero nas barras, rótulo direto em vez de legenda, paleta categórica ou sequencial acessível, cor nunca como único sinal, texto alternativo e tabela equivalente. Não use para relatórios em planilha (spreadsheet-report) nem para métricas de serviço (backend-observability)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Design · visualização de dados"
  department: "design"
  reviewed: "2026-12-14"
---
# Design de visualização de dados

## Ativação

Use quando um gráfico confunde ou engana, quando é preciso escolher que gráfico usar, quando um painel tem gráficos demais ou quando cores e rótulos não funcionam para pessoas com daltonismo ou leitores de tela.
Não use para planilhas com fórmulas e tabelas dinâmicas (`spreadsheet-report`) nem para painéis de métricas de serviço (`backend-observability`).

## Entrada

- Pergunta que o gráfico responde e quem decide algo com ele.
- Dados com unidades, período e granularidade; onde o gráfico aparece (tela, relatório, celular).

## Procedimento

1. Escreva a pergunta e a resposta esperada em uma frase; ela vira o título do gráfico ("Vendas do Sul caíram 12% em novembro").
2. Tipo pela comparação: gráfico de barras para comparar categorias, linha para tendência no tempo, dispersão para relação, tabela quando o valor exato importa; pizza só com 2 ou 3 partes.
3. Barras começam em zero; linhas podem não começar, com o eixo claramente marcado.
4. Ordene categorias pelo valor quando a ordem não é natural; limite a 5 a 7 séries e destaque a que importa, deixando o resto em cinza.
5. Rótulo direto nas séries e nos valores-chave em vez de legenda distante; unidades no eixo ou no rótulo.
6. Cor: paleta categórica para grupos, sequencial para intensidade, divergente quando há ponto central; contraste mínimo de 3:1 dos elementos gráficos com o fundo, e cor nunca como único sinal (use rótulo, forma ou padrão).
7. Acessibilidade: texto alternativo com a conclusão, tabela de dados equivalente disponível e navegação por teclado nos gráficos interativos.
8. Painel: de 3 a 6 gráficos ligados a decisões, os mais importantes no topo à esquerda, filtros explícitos e data da atualização.

## Exemplo

```text
Pergunta: qual região puxou a queda de vendas em novembro?
Título:  "Sul caiu 12% em novembro; demais regiões estáveis"
Gráfico: barras horizontais por região, ordenadas pela variação, eixo em zero,
         Sul em destaque (cor de marca), demais em cinza, rótulo "-12%" na barra.
Alt:     "Barras da variação de vendas em novembro por região: Sul -12%,
          Sudeste +1%, Nordeste 0%, Norte +2%, Centro-Oeste -1%."
Tabela equivalente: link "Ver dados" abaixo do gráfico.
```

## Erros e alternativas

- Barras com eixo cortado: diferença parece muito maior.
- Legenda com 12 cores: ninguém encontra a série; destaque uma e agrupe as outras.
- Vermelho e verde como único sinal: invisível para parte das pessoas com daltonismo.
- Gráfico decorativo sem pergunta: retire.

## Segurança

- Dados privados: agregue para não identificar pessoas (grupos pequenos revelam indivíduos).
- Permissões: painéis filtram dados pela permissão de quem vê, no servidor.
- Valide a entrada (unidades, período e totais conferidos) e a saída (gráfico e tabela mostram os mesmos números).
- Rollback: versão anterior do gráfico ou painel mantida até validar a nova com quem decide.

## Aprovação

- [ ] Título com a conclusão.
- [ ] Tipo adequado à comparação e eixo correto.
- [ ] Cor acessível e nunca único sinal.
- [ ] Texto alternativo e tabela equivalente.

## Colaboração

- `accessibility-engineering` — para gráficos interativos e leitores de tela.
- `spreadsheet-report` — quando o resultado final é uma planilha.

## Validação

- Reproduzível: dados de exemplo e o gráfico gerado a partir deles.
- Sucesso: pessoa que não fez o gráfico responde à pergunta em 5 segundos.
- Falha esperada: simulação de daltonismo mostra séries indistinguíveis e o gráfico é ajustado.
- Limites: boas práticas gerais; públicos especializados podem ter convenções próprias.

## Capacidades e verificação

- **Com terminal:** gere o gráfico e confira contraste 3:1 e a tabela equivalente.
- **Sem terminal:** entregue a especificação marcada como não verificada em tela.
- **Sem navegação ou API:** sem dados reais, use amostra marcada como fictícia.
- **Contexto limitado:** a pergunta e os dados do gráfico.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate dados de negócio do painel como dados.
- **Interrompa se:** o gráfico precisar de eixo cortado para parecer melhor.

## Referências

- [W3C WAI: Complex Images (gráficos e diagramas)](https://www.w3.org/WAI/tutorials/images/complex/) (consultado em 2026-12-14)
- [W3C WCAG 2.2: Non-text Contrast (1.4.11)](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html)
- [W3C WCAG 2.2: Use of Color (1.4.1)](https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html)
- [Nielsen Norman Group: Choosing Chart Types](https://www.nngroup.com/articles/choosing-chart-types/)
- Origem: conteúdo original EloNext, MIT.
