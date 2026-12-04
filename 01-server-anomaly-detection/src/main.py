import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

def main():
    print("Server Anomaly Detection")
    print("Project initialized successfully.")

    cpu_usage = [35, 42, 38, 95, 40]
    memory_usage = [60, 65, 63, 92, 62]
    network_usage = [120, 135, 128, 450, 130]

    data = {
    "CPU": cpu_usage,
    "Memory": memory_usage,
    "Network": network_usage
}

    df = pd.DataFrame(data)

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

    

