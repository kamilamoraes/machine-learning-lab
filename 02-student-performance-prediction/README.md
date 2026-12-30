# Student Performance Prediction

A Machine Learning project focused on analyzing student academic performance and predicting final grades using educational data and Linear Regression.

## About the Project

This project uses Machine Learning techniques to analyze student academic performance and predict final grades based on study hours, attendance, and previous academic grades.

The prediction task is performed using a Linear Regression model.

## Dataset

The dataset contains 30 synthetic student records generated using Python and NumPy.

It includes the following features:

- `study_hours`: Number of hours spent studying.
- `attendance`: Student attendance percentage.
- `previous_grade`: Previous academic grade.
- `final_grade`: Final academic grade (target variable).

## Exploratory Data Analysis

The dataset was explored using Pandas and Matplotlib to better understand the distribution and relationships between the variables.

The analysis includes:

- Dataset information and descriptive statistics.
- Missing values and duplicate records verification.
- Correlation analysis between numerical features.
- Final grade distribution histogram.
- Scatter plots to explore relationships between features and final grades.
- Correlation heatmap.

## Model Training

A Linear Regression model was implemented using Scikit-learn to predict students' final grades.

The dataset was divided into:

- 80% for training.
- 20% for testing.

The model uses the following features to predict the target variable:

- Study hours.
- Attendance.
- Previous grade.

## Model Evaluation

The model was evaluated using the following regression metrics:

- **MAE (Mean Absolute Error):** 4.25
- **MSE (Mean Squared Error):** 24.02
- **RMSE (Root Mean Squared Error):** 4.90
- **R² Score:** 0.7765

The model achieved an R² score of approximately 0.78, indicating that it explains about 77.65% of the variance in the test set.

## Limitations

- The dataset contains only 30 synthetic records.
- The model evaluation is based on a small test set.
- The results are intended for educational purposes and do not represent real-world student performance.

## How to Run

Install the required dependencies:

```bash
pip install -r 02-student-performance-prediction/requirements.txt
```

Generate the dataset:

```bash
python 02-student-performance-prediction/src/generate_dataset.py
```

Run the exploratory data analysis:

```bash
python 02-student-performance-prediction/src/exploratory_analysis.py
```

Train and evaluate the model:

```bash
python 02-student-performance-prediction/src/model_training.py
```