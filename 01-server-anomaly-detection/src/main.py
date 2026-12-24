import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.ensemble import IsolationForest
from sklearn.metrics import confusion_matrix
from sklearn.metrics import classification_report

def main():
    print("Server Anomaly Detection")
    print("Project initialized successfully.")

    df = pd.read_csv("01-server-anomaly-detection/data/server_metrics.csv")

    features = df[["CPU", "Memory", "Network"]]

    model = IsolationForest(
        contamination=0.01,
        random_state=42
    )

    model.fit(features)

    predictions = model.predict(features)

    df["Predicted_Anomaly"] = predictions

    predicted_labels = (predictions == -1).astype(int)

    cm = confusion_matrix(df["Known_Anomaly"], predicted_labels)

    print("\nConfusion Matrix:")
    print(cm)

    print("\nClassification Report:")
    print(classification_report(
    df["Known_Anomaly"],
    predicted_labels,
    target_names=["Normal", "Anomaly"]
    ))

    print("\nDataset Shape:")
    print(df.shape)

    print("\nFirst 5 Records:")
    print(df.head())

    print("\nMissing Values:")
    print(df.isnull().sum())

    print("\nDuplicated Rows:")
    print(df.duplicated().sum())

    print("\nData Types:")
    print(df.dtypes)

    print("\nMaximum Values:")
    print(df.max())

    print("\nMinimum Values:")
    print(df.min())

    high_cpu = df[df["CPU"] > 80]

    print("\nHigh CPU Usage:")
    print(high_cpu)

    high_memory = df[df["Memory"] > 80]

    print("\nHigh Memory Usage:")
    print(high_memory)

    high_network = df[df["Network"] > 200]

    print("\nHigh Network Usage:")
    print(high_network)

    multiple_anomalies = df[
        (df["CPU"] > 80) &
        (df["Memory"] > 80) &
        (df["Network"] > 200)
    ]

    print("\nMultiple High Metrics:")
    print(multiple_anomalies)

    print(df)

    print("\nDataset Information:")
    print(df.info())

    print("\nStatistical Summary:")
    print(df.describe())

    print("\nDataset Shape:")
    print(df.shape)

    plt.figure(figsize=(10, 6))

    plt.subplot(3, 1, 1)
    plt.plot(df["CPU"])
    plt.title("CPU Usage")
    plt.ylabel("Usage (%)")

    plt.subplot(3, 1, 2)
    plt.plot(df["Memory"])
    plt.title("Memory Usage")
    plt.ylabel("Usage (%)")

    plt.subplot(3, 1, 3)
    plt.plot(df["Network"])
    plt.title("Network Usage")
    plt.ylabel("Usage (MB/s)")
    plt.xlabel("Observation")

    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    main()

    

