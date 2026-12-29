import numpy as np
import pandas as pd

def generate_dataset():
    np.random.seed(42)

    study_hours = np.random.uniform(1, 10, 30)
    attendance = np.random.uniform(60, 100, 30)
    previous_grade = np.random.uniform(40, 100, 30)

    final_grade = (
        study_hours * 3 +
        attendance * 0.2 +
        previous_grade * 0.5 +
        np.random.normal(0, 5, 30)
    )

    final_grade = np.clip(final_grade, 0, 100)

    data = {
        "study_hours": study_hours,
        "attendance": attendance,
        "previous_grade": previous_grade,
        "final_grade": final_grade
    }

    df = pd.DataFrame(data)

    return df

if __name__ == "__main__":
    df = generate_dataset()

    df.to_csv(
        "02-student-performance-prediction/data/student_performance.csv",
        index=False
    )

    print("Dataset generated successfully!")
    print(df.head())
    print("\nDataset Shape:")
    print(df.shape)