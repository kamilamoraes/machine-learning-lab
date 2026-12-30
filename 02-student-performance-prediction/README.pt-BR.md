# Previsão de Desempenho Acadêmico

Um projeto de Machine Learning voltado à análise do desempenho acadêmico de estudantes e à previsão de notas finais utilizando dados educacionais e Regressão Linear.

## Sobre o Projeto

Este projeto utiliza técnicas de Machine Learning para analisar o desempenho acadêmico de estudantes e prever suas notas finais com base nas horas de estudo, frequência e notas acadêmicas anteriores.

A tarefa de previsão é realizada utilizando um modelo de Regressão Linear.

## Dataset

O conjunto de dados contém 30 registros sintéticos de estudantes, gerados utilizando Python e NumPy.

Ele inclui as seguintes variáveis:

- `study_hours`: Quantidade de horas dedicadas aos estudos.
- `attendance`: Percentual de frequência do estudante.
- `previous_grade`: Nota acadêmica anterior.
- `final_grade`: Nota acadêmica final (variável-alvo).

## Análise Exploratória dos Dados

O conjunto de dados foi explorado utilizando Pandas e Matplotlib para compreender melhor a distribuição e as relações entre as variáveis.

A análise inclui:

- Informações do dataset e estatísticas descritivas.
- Verificação de valores ausentes e registros duplicados.
- Análise de correlação entre variáveis numéricas.
- Histograma da distribuição das notas finais.
- Gráficos de dispersão para explorar as relações entre as variáveis e as notas finais.
- Mapa de calor da matriz de correlação.

## Treinamento do Modelo

Um modelo de Regressão Linear foi implementado utilizando Scikit-learn para prever as notas finais dos estudantes.

O conjunto de dados foi dividido em:

- 80% para treinamento.
- 20% para teste.

O modelo utiliza as seguintes variáveis para prever a variável-alvo:

- Horas de estudo.
- Frequência.
- Nota anterior.

## Avaliação do Modelo

O modelo foi avaliado utilizando as seguintes métricas de regressão:

- **MAE (Erro Absoluto Médio):** 4.25
- **MSE (Erro Quadrático Médio):** 24.02
- **RMSE (Raiz do Erro Quadrático Médio):** 4.90
- **R² Score:** 0.7765

O modelo alcançou um R² de aproximadamente 0.78, indicando que explica cerca de 77.65% da variância dos dados no conjunto de teste.

## Limitações

- O dataset contém apenas 30 registros sintéticos.
- A avaliação do modelo é baseada em um conjunto de teste pequeno.
- Os resultados têm finalidade educacional e não representam o desempenho real de estudantes.

## Como Executar

Instale as dependências necessárias:

```bash
pip install -r 02-student-performance-prediction/requirements.txt
```

Gere o dataset:

```bash
python 02-student-performance-prediction/src/generate_dataset.py
```

Execute a análise exploratória dos dados:

```bash
python 02-student-performance-prediction/src/exploratory_analysis.py
```

Treine e avalie o modelo:

```bash
python 02-student-performance-prediction/src/model_training.py
```