import pandas as pd
import matplotlib.pyplot as plt


def main():
    df = pd.read_csv(
        "02-student-performance-prediction/data/student_performance.csv"
    )

    print("Student Performance Dataset")
    print("\nFirst 5 Records:")
    print(df.head())

    print("\nDataset Information:")
    df.info()

    print("\nDataset Shape:")
    print(df.shape)

    print("\nData Types:")
    print(df.dtypes)

    print("\nMissing Values:")
    print(df.isnull().sum())

    print("\nDuplicated Rows:")
    print(df.duplicated().sum())

    print("\nStatistical Summary:")
    print(df.describe())

    print("\nCorrelation Matrix:")
    print(df.corr())

    plt.figure(figsize=(8, 5))

    plt.hist(df["final_grade"], bins=10, edgecolor="black")

    plt.title("Distribution of Final Grades")
    plt.xlabel("Final Grade")
    plt.ylabel("Number of Students")

    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    main()