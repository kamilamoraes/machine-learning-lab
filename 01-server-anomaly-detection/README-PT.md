Detecção de Anomalias em Servidores
Visão Geral
Este projeto tem como objetivo detectar comportamentos anômalos em
métricas de desempenho de servidores utilizando técnicas de Machine
Learning.

A proposta é analisar o uso de recursos do servidor e identificar
padrões incomuns que possam indicar problemas de desempenho ou
atividades fora do comportamento esperado.
Objetivos
- Analisar métricas de desempenho de servidores.
- Explorar o uso de CPU, memória e rede.
- Identificar comportamentos incomuns e possíveis anomalias.
- Aplicar técnicas de Machine Learning para detecção de anomalias.
- Visualizar e interpretar os resultados obtidos.
Abordagem de Machine Learning
O projeto utiliza o algoritmo Isolation Forest, uma técnica de
aprendizado não supervisionado utilizada para identificar observações
que apresentam comportamentos diferentes do padrão geral dos dados.

O modelo analisa as métricas de CPU, memória e rede para classificar as
observações como normais ou anômalas.
Conjunto de Dados
Foi desenvolvido um conjunto de dados sintético com 1.000
observações, contendo as seguintes métricas:
- CPU
- Memória
- Rede
Foram inseridas artificialmente 10 anomalias para permitir a avaliação
das previsões do modelo. A coluna Known_Anomaly identifica essas
anomalias previamente definidas e é utilizada apenas para comparar os
resultados, não como entrada do modelo.

Como os dados são sintéticos, eles não representam medições reais de
servidores.
Avaliação do Modelo
O desempenho do modelo foi analisado utilizando:
- Matriz de confusão (Confusion Matrix).
- Precisão (Precision).
- Revocação (Recall).
- F1-score.
- Acurácia (Accuracy).
Nos testes realizados com o conjunto de dados sintético, o modelo
identificou as 10 anomalias artificiais e obteve 100% de acurácia.

Esse resultado se aplica somente ao conjunto sintético utilizado. Como o
modelo foi ajustado e avaliado nos mesmos dados, o resultado não
representa necessariamente seu desempenho em dados reais. Uma avaliação
mais robusta exigiria dados independentes e, idealmente, métricas reais
de servidores.
Tecnologias
- Python
- NumPy
- Pandas
- Matplotlib
- Scikit-learn
Estrutura do Projeto
01-server-anomaly-detection/
│
├── data/
│   └── server_metrics.csv
│
├── src/
│   ├── generate_dataset.py
│   └── main.py
│
└── README.md
Como Executar
Execute os comandos a partir da pasta raiz do repositório:
python 01-server-anomaly-detection/src/generate_dataset.py
python 01-server-anomaly-detection/src/main.py
O primeiro comando gera e salva o conjunto de dados sintético. O segundo
executa a análise e o modelo de detecção de anomalias.
Status do Desenvolvimento
Concluído.
Objetivos de Aprendizagem
Este projeto faz parte do Machine Learning Lab, uma coleção de
projetos práticos desenvolvidos para explorar conceitos de Machine
Learning, análise de dados, desenvolvimento de modelos e experimentação.