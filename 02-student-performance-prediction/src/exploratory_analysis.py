import pandas as pd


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

if __name__ == "__main__":
    main()