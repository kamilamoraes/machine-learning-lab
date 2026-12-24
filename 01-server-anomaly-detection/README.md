Server Anomaly Detection
Overview
This project focuses on detecting anomalous behavior in server
performance metrics using Machine Learning techniques.

The goal is to analyze CPU, memory, and network usage to identify
unusual patterns that may indicate performance issues or abnormal
activity.
Objectives
- Analyze server performance metrics.
- Explore CPU, memory, and network usage.
- Generate a synthetic dataset containing normal and anomalous
  records.
- Apply Machine Learning techniques for anomaly detection.
- Evaluate model predictions using classification metrics.
- Visualize and interpret the results.
Machine Learning Approach
The project uses the Isolation Forest algorithm from Scikit-learn to
identify unusual patterns in server metrics.

The model analyzes CPU, memory, and network usage to classify
observations as normal or anomalous.

The dataset also includes a Known_Anomaly column, which allows model
predictions to be compared against the artificially assigned labels.
Dataset
A synthetic dataset was generated using NumPy and Pandas.

It contains: - 1,000 observations. - CPU usage. - Memory usage. -
Network usage. - 10 artificially inserted anomalies.

The anomalous records were created with unusually high resource usage to
simulate abnormal server behavior.
Model Evaluation
The model was evaluated using:
- Confusion Matrix.
- Precision.
- Recall.
- F1-score.
- Accuracy.
The model achieved 100% accuracy on this synthetic dataset, correctly
identifying all 10 artificially inserted anomalies.

Note: These results refer only to the generated dataset. They do not
represent expected performance on real-world server data. The model was
evaluated on the same dataset used for fitting, so further testing with
independent and real-world data would be necessary.
Technologies
- Python
- NumPy
- Pandas
- Matplotlib
- Scikit-learn
Project Structure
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
How to Run
From the repository root directory:
1. Generate the synthetic dataset:
python 01-server-anomaly-detection/src/generate_dataset.py
2. Run the anomaly detection project:
python 01-server-anomaly-detection/src/main.py
Make sure the required Python libraries are installed before running the
scripts.
Development Status
Completed.
Learning Goals
This project is part of the Machine Learning Lab, a collection of
practical projects developed to explore Machine Learning concepts, data
analysis, model development, and experimentation.