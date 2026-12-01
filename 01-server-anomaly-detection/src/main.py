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

    print(df)

    print("\nDataset Information:")
    print(df.info())

    print("\nStatistical Summary:")
    print(df.describe())

    print("\nDataset Shape:")
    print(df.shape)

if __name__ == "__main__":
    main()

    

