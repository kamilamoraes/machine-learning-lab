import numpy as np
import pandas as pd


def generate_dataset():
    np.random.seed(42)

    cpu_usage = np.random.normal(45, 10, 1000)
    memory_usage = np.random.normal(60, 10, 1000)
    network_usage = np.random.normal(150, 30, 1000)

    anomaly_labels = np.zeros(1000, dtype=int)
    anomaly_labels[50:60] = 1

    cpu_usage[50:60] = np.random.uniform(85, 100, 10)
    memory_usage[50:60] = np.random.uniform(85, 100, 10)
    network_usage[50:60] = np.random.uniform(350, 500, 10)

    data = {
        "CPU": cpu_usage,
        "Memory": memory_usage,
        "Network": network_usage,
        "Known_Anomaly": anomaly_labels
    }

    df = pd.DataFrame(data)

    print("\nDataset with inserted anomalies:")
    print(df.iloc[50:60])

    return df


if __name__ == "__main__":
    df = generate_dataset()

    df.to_csv("01-server-anomaly-detection/data/server_metrics.csv", index=False)

    print("\nDataset saved successfully!")

    print(df.head())
    print("\nDataset Shape:")
    print(df.shape)