# Study-Time Statistics – Week 2

## 1. Project Overview

This project explores basic mathematical and statistical concepts used in Machine Learning through a study-time dataset. It analyzes the relationship between students' daily study hours and quiz marks using Python, NumPy, and Matplotlib.


The project also demonstrates the effect of outliers, the behavior of a constant vector, and the working of gradient descent with different learning rates.

## 2. Objectives

- Calculate mean, median, population variance, sample variance, and standard deviation.
- Perform dot product calculations on two vectors.
- Calculate covariance and correlation between study hours and quiz marks.
- Study the effect of an outlier on statistical measures.
- Test a constant vector and handle undefined correlation.
- Implement gradient descent using different learning rates.
- Visualize the relationship between study hours and quiz marks and compare gradient descent loss.

## 3. Project Structure
```
Study-Time Statistics (Week 2)/
│
├── statics.py
├── gradientdescent.py
├── paired_data.csv
├── results.txt
├── loss_plot.png
├── outlier_comparison.png
├── study_hours_vs_quiz_marks.png
└── README.md
```

## 4. Technologies Used

- Python 3
- NumPy – Mathematical and statistical calculations
- Matplotlib – Data visualization
- CSV – Dataset storage

## 5. Dataset Description

The dataset contains eight paired observations:

- **Study hours:** Daily time spent studying.
- **Quiz marks:** Corresponding quiz scores.

The sample data was manually created for educational and experimental purposes. It is not collected from a real-world survey.

## 6. Implementation

### A. Statistical Analysis – `statics.py`

This program performs:

- Mean and median calculations.
- Population and sample variance calculations.
- Standard deviation calculation.
- Dot product of two vectors.
- Covariance and correlation between study hours and quiz marks.
- Outlier experiment by replacing the last study-hour value with 25.
- Constant-vector experiment to demonstrate zero standard deviation and undefined correlation.

### B. Gradient Descent – `gradientdescent.py`

This program implements gradient descent and compares three learning rates:

- 0.01
- 0.05
- 0.1

All experiments use the same initial weight and run for 50 iterations. The loss values are recorded and plotted to compare convergence.

## 7. Visualizations

The project generates the following plots:

| File                            | Description                                                     |
| ------------------------------- | --------------------------------------------------------------- |
| `loss_plot.png`                 | Compares gradient descent loss for three learning rates.        |
| `outlier_comparison.png`        | Shows the effect of an outlier on statistical measures.         |
| `study_hours_vs_quiz_marks.png` | Visualizes the relationship between study hours and quiz marks. |

## 8. How to Run the Project

### Step 1: Install Python

Install Python 3 if it is not already installed.

### Step 2: Install required libraries
```
pip install numpy matplotlib
```

### Step 3: Run statistical analysis
```
python statics.py
```

### Step 4: Run gradient descent
```
python gradientdescent.py
```

The statistical and gradient descent outputs can be checked in the terminal. The generated plots are saved in the project directory.

## 9. Results

The calculated statistical values, vector operations, outlier experiment, constant-vector test, and gradient descent comparison are documented in `results.txt`.



The generated visualizations are saved as PNG files in the project directory.

## 10. Variance Convention

- Population variance is calculated using NumPy's default `np.var()` method (`ddof=0`).
- Sample variance is calculated using `np.var(data, ddof=1)`.
- Standard deviation is calculated using NumPy's default `np.std()` method (`ddof=0`).

## 11. Observations

- An outlier can significantly affect the mean and variance.
- The median is less affected by extreme values.
- A constant vector has zero standard deviation.
- Correlation is undefined when either variable has zero standard deviation.
- In the gradient descent experiment, the learning rate affects how quickly the loss decreases.





