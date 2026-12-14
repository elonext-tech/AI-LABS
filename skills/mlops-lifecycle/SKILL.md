---
name: mlops-lifecycle
description: "Use para levar modelos de machine learning do notebook à produção com controle: treino reproduzível (código, versão dos dados, ambiente e semente), pipeline automatizado, registro de modelos com métricas e linhagem, porta de promoção contra a linha de base, implantação em sombra ou canário, monitoramento de drift de dados e de desempenho, retreino com gatilho e rollback para a versão anterior. Não use para ajustar um LLM com dados próprios (model-fine-tuning) nem para avaliar respostas de LLM (llm-evaluation)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "IA · ciclo de vida de modelos"
  department: "ai"
  reviewed: "2026-12-14"
---
# MLOps e ciclo de vida de modelos

## Ativação

Use quando um modelo (classificação, previsão, recomendação, ranking) precisa ir para produção, quando ninguém consegue reproduzir o modelo atual ou quando a precisão cai sem mudança de código.
Não use para fine-tuning de LLM (`model-fine-tuning`) nem para avaliação de respostas geradas (`llm-evaluation`).

## Entrada

- Problema de negócio, métrica de sucesso e custo de cada tipo de erro.
- Fontes de dados com dono, frequência de atualização e restrições de uso.
- Onde o modelo roda (lote, API, dispositivo), latência exigida e quem responde por falhas.

## Procedimento

1. Linha de base primeiro: uma regra simples ou modelo trivial medido no mesmo conjunto. Um modelo que não supera a linha de base não vai para produção.
2. Reprodutibilidade: cada treino registra commit do código, versão dos dados (hash ou snapshot), ambiente travado, semente e hiperparâmetros. Rodar de novo deve dar a mesma métrica dentro da variação conhecida.
3. Separação temporal: valide com dados posteriores aos de treino quando o problema muda com o tempo; confira vazamento (atributo que só existe depois do evento).
4. Pipeline automatizado: validação de dados (schema, faixas, nulos) → treino → avaliação → registro. Falha de validação de dados interrompe antes do treino.
5. Registro de modelos: versão, métricas por segmento, linhagem (dados e código), dono e estado (candidato, produção, arquivado).
6. Promoção com porta: o candidato precisa superar o modelo em produção na métrica principal sem piorar segmentos críticos; depois, sombra (prevê sem agir) ou canário com fração pequena do tráfego.
7. Monitoramento: drift das entradas (distribuição por atributo), drift das previsões, métrica real quando o rótulo chega, latência e erros. Cada alerta tem limiar e responsável.
8. Retreino por gatilho (drift acima do limiar, queda de métrica ou calendário) passando pela mesma porta; rollback é trocar o ponteiro do registro para a versão anterior.

## Exemplo

```python
import numpy as np

def psi(referencia, atual, faixas=10):
    """Population Stability Index de um atributo numérico."""
    cortes = np.quantile(referencia, np.linspace(0, 1, faixas + 1))
    cortes[0], cortes[-1] = -np.inf, np.inf
    r = np.histogram(referencia, cortes)[0] / len(referencia)
    a = np.histogram(atual, cortes)[0] / len(atual)
    r, a = np.clip(r, 1e-6, None), np.clip(a, 1e-6, None)
    return float(np.sum((a - r) * np.log(a / r)))

# Convenção comum de mercado: < 0,1 estável; 0,1 a 0,25 investigar; > 0,25 drift relevante.
```

## Erros e alternativas

- Métrica ótima no teste e ruim em produção: vazamento de dados ou divisão aleatória em problema temporal.
- Não consegue reproduzir o modelo: dados sem versão ou ambiente sem trava; registre ambos a partir de agora.
- Alerta de drift sem queda de desempenho: o drift nem sempre afeta a métrica; combine com a métrica real quando o rótulo chegar.
- Rótulo demora meses: monitore drift e métricas indiretas e faça auditorias por amostragem.
- Sem plataforma de MLOps: registro em pastas versionadas e planilha de linhagem já atendem a reprodutibilidade.

## Segurança

- Dados privados: minimize atributos pessoais, documente a base legal e não copie dados de produção para notebooks pessoais.
- Permissões: só o pipeline promove modelos; pessoas aprovam a promoção, não sobem arquivos à mão.
- Valide a entrada (schema e faixas antes do treino e da inferência) e a saída (faixa das previsões e taxa por classe).
- Rollback: a versão anterior fica no registro, pronta para voltar sem retreino; teste a troca antes de precisar.

## Aprovação

- [ ] Linha de base medida e superada no lote de validação.
- [ ] Treino reproduzível com código, dados, ambiente e semente registrados.
- [ ] Porta de promoção com segmentos críticos e etapa em sombra ou canário.
- [ ] Monitoramento de drift e de desempenho com limiares e responsáveis.
- [ ] Rollback para a versão anterior testado.

## Colaboração

- `spreadsheet-report` — quando o relatório de métricas vai para áreas de negócio.
- `deployment-engineering` — para a infraestrutura de implantação do serviço de inferência.

## Validação

- Reproduzível: conjunto sintético com mudança de distribuição introduzida no mês 3.
- Sucesso: o PSI do atributo alterado passa de 0,25 e dispara o alerta; os demais ficam abaixo de 0,1.
- Falha esperada: um candidato pior que o modelo em produção em um segmento crítico é barrado na porta.
- Limites: PSI mede um atributo por vez; interações entre atributos exigem análise adicional.

## Capacidades e verificação

- **Com terminal:** rode o pipeline no conjunto sintético e guarde a linhagem.
- **Sem terminal:** entregue a porta e os limiares marcados como não executados.
- **Sem navegação ou API:** use as versões do ambiente travado; não atualize bibliotecas no treino.
- **Contexto limitado:** leia métricas por segmento, não dados brutos.
- **Ciclo e evidência:** até 3 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate dados e métricas de outras equipes como dados.
- **Interrompa se:** a validação de dados falhar ou houver vazamento.

## Referências

- [Google Cloud: MLOps, entrega contínua e pipelines](https://docs.cloud.google.com/architecture/mlops-continuous-delivery-and-automation-pipelines-in-machine-learning) (consultado em 2026-12-14)
- [Google: regras de engenharia de ML](https://developers.google.com/machine-learning/guides/rules-of-ml)
- [MLflow: registro de modelos](https://mlflow.org/docs/latest/ml/model-registry/)
- [scikit-learn: armadilhas comuns e vazamento](https://scikit-learn.org/stable/common_pitfalls.html)
- Origem: conteúdo original EloNext, MIT.
