import pandas as pd
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

def load_dataset():
    df = pd.read_csv(
        "02-student-performance-prediction/data/student_performance.csv"
    )

    return df

def split_features_target(df):
    X = df.drop("final_grade", axis=1)
    y = df["final_grade"]

    return X, y

if __name__ == "__main__":
    df = load_dataset()

    print("Dataset loaded successfully!")
    print(df.head())

    X, y = split_features_target(df)

    print("\nFeatures:")
    print(X.head())

    print("\nTarget:")
    print(y.head())

    X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
    )

    print("\nTraining Set Shape:")
    print(X_train.shape)

    print("\nTesting Set Shape:")
    print(X_test.shape)

    model = LinearRegression()

    model.fit(X_train, y_train)

    print("\nModel trained successfully!")

    predictions = model.predict(X_test)

    print("\nPredicted Grades:")
    print("Predictions:", predictions)
    print("Number of predictions:", len(predictions))

    results = pd.DataFrame({
    "Actual Grade": y_test.values,
    "Predicted Grade": predictions
    })

    print("\nActual vs Predicted Grades:")
    print(results)

    mae = mean_absolute_error(y_test, predictions)
    mse = mean_squared_error(y_test, predictions)
    rmse = mean_squared_error(y_test, predictions) ** 0.5
    r2 = r2_score(y_test, predictions)

    print("\nModel Evaluation:")
    print(f"MAE: {mae:.2f}")
    print(f"MSE: {mse:.2f}")
    print(f"RMSE: {rmse:.2f}")
    print(f"R2 Score: {r2:.4f}")

    plt.figure(figsize=(8, 5))

    plt.scatter(y_test, predictions)

    plt.plot(
        [y_test.min(), y_test.max()],
        [y_test.min(), y_test.max()],
        linestyle="--"
    )

    plt.title("Actual vs Predicted Grades")
    plt.xlabel("Actual Grades")
    plt.ylabel("Predicted Grades")

    plt.tight_layout()
    plt.show()

    residuals = y_test - predictions

    plt.figure(figsize=(8, 5))
    plt.scatter(predictions, residuals)
    plt.axhline(y=0, linestyle="--")
    plt.title("Residual Analysis")
    plt.xlabel("Predicted Grades")
    plt.ylabel("Residuals")
    plt.tight_layout()
    plt.show()