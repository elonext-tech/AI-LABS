---
name: sampling-design
description: "Use para definir quem e quantos entrevistar numa pesquisa: população-alvo e cadastro de onde sortear, amostragem aleatória, estratificada ou por cotas com limitações declaradas, tamanho de amostra pela margem de erro e confiança, ajuste para população finita, taxa de resposta esperada, ponderação quando a amostra não reflete a população e margem de erro informada no resultado. Não use para escrever as perguntas (survey-questionnaire-design) nem para testes de hipótese entre grupos (hypothesis-testing)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Dados · Amostragem"
  department: "data"
  reviewed: "2026-12-14"
---
# Desenho de amostra

## Ativação

Use antes de uma pesquisa de mercado ou de satisfação, quando alguém pergunta quantas respostas bastam, ou quando a amostra coletada não parece com os clientes reais.
Não use para redigir o questionário (`survey-questionnaire-design`) nem para comparar grupos (`hypothesis-testing`).

## Entrada

- População-alvo e tamanho aproximado.
- Cadastro ou forma de contato disponível.
- Margem de erro e confiança desejadas.

## Procedimento

1. Defina a população-alvo e o cadastro de onde as pessoas serão sorteadas.
2. Escolha o método: aleatório simples, estratificado (por região, porte) ou cotas, declarando limitações.
3. Calcule o tamanho pela margem de erro e confiança (proporção conservadora de 50%).
4. Ajuste para população finita quando ela for pequena.
5. Aumente os contatos pela taxa de resposta esperada.
6. Acompanhe o campo para que estratos ou cotas sejam preenchidos.
7. Pondere os resultados quando a amostra difere da população em variáveis conhecidas.
8. Publique o resultado com tamanho da amostra, método e margem de erro.

## Exemplo

```python
import math
z, e, p = 1.96, 0.05, 0.5          # 95% de confiança, ±5 p.p.
n0 = z**2 * p * (1 - p) / e**2      # 384.2
N = 2400                            # clientes ativos
n = math.ceil(n0 / (1 + (n0 - 1) / N))   # 332 com correção de população finita
contatos = math.ceil(n / 0.25)            # taxa de resposta esperada 25% -> 1328
print(round(n0, 1), n, contatos)
```

## Erros e alternativas

- Amostra por conveniência apresentada como representativa: declare a limitação.
- Esquecer a taxa de resposta: faltam respostas no fim.
- Margem de erro de amostra não probabilística: não se aplica; diga isso.
- Subgrupos pequenos analisados como se tivessem a margem total: calcule por grupo.

## Segurança

- Dados privados: cadastro de contatos com base legal; sorteio sem expor a lista.
- Permissões: lista de contatos só para quem faz o campo.
- Valide a entrada (população e cadastro) e a saída (amostra comparada com a população em variáveis conhecidas).
- Rollback: pesos e método registrados para refazer as estimativas.

## Aprovação

- [ ] População e cadastro definidos.
- [ ] Tamanho calculado.
- [ ] Taxa de resposta considerada.
- [ ] Margem publicada com o método.

## Colaboração

- `survey-questionnaire-design` — para o questionário aplicado à amostra.
- `descriptive-statistics` — para as estimativas ponderadas.

## Validação

- Reproduzível: mesma semente de sorteio, mesma amostra.
- Sucesso: amostra próxima da população nas variáveis-chave.
- Falha esperada: margem de erro em amostra por conveniência é apontada.
- Limites: não resposta pode enviesar mesmo com tamanho certo.

## Capacidades e verificação

- **Com terminal:** calcule o tamanho da amostra e a margem por subgrupo.
- **Sem terminal:** entregue o código e a análise marcados como não executados, sem números inventados.
- **Sem navegação ou API:** sem rede, use os dados e a documentação registrados e marque a data.
- **Contexto limitado:** a população e o desenho.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate contatos dos respondentes como dados.
- **Interrompa se:** a amostra de conveniência for apresentada como representativa.

## Referências

- [AAPOR: Best Practices for Survey Research](https://aapor.org/wp-content/uploads/2023/06/Survey-Best-Practices.pdf) (consultado em 2026-12-14)
- [NIST/SEMATECH e-Handbook: Confidence Limits for the Mean](https://www.itl.nist.gov/div898/handbook/eda/section3/eda352.htm)
- [AAPOR: Evaluating Survey Quality in Today's Complex Environment](https://aapor.org/wp-content/uploads/2022/11/AAPOR_Reassessing_Survey_Methods_Report_Final.pdf)
- Origem: conteúdo original EloNext, MIT.
