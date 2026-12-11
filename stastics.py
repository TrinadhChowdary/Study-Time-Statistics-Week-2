import numpy as np

# study hours
study_hours = np.array([1.0, 1.5, 2.0, 2.5, 3.0, 3.5, 4.0, 5.0])

# quiz marks
quiz_marks = np.array([42, 48, 55, 62, 68, 74, 81, 88])

mean_value = np.mean(study_hours)
median_value = np.median(study_hours)

print("Mean:", mean_value)
print("Median:", median_value)

population_variance = np.var(study_hours)
sample_variance = np.var(study_hours, ddof=1)

standard_deviation = np.std(study_hours)

print("Population Variance:", population_variance)
print("Sample Variance:", sample_variance)
print("Standard Deviation:", standard_deviation)

vector1 = np.array([2, 3, 4])
vector2 = np.array([5, 6, 7])

dot_product = np.dot(vector1, vector2)

print("Dot Product:", dot_product)

covariance = np.cov(study_hours, quiz_marks)[0, 1]

correlation = np.corrcoef(study_hours, quiz_marks)[0, 1]

print("Covariance:", covariance)
print("Correlation:", correlation)


# Outlier Experiment

outlier_data = study_hours.copy()

# Replace the last value (5.0) with 25.0
outlier_data[-1] = 25.0

print("\nOutlier Experiment")

print("Original Mean:", np.mean(study_hours))
print("New Mean:", np.mean(outlier_data))

print("Original Median:", np.median(study_hours))
print("New Median:", np.median(outlier_data))

print("Original Variance:", np.var(study_hours))
print("New Variance:", np.var(outlier_data))



# Constant Vector Test

constant_data = np.array([5, 5, 5, 5, 5, 5, 5, 5])

print("\nConstant Vector Test")
print("Standard Deviation:", np.std(constant_data))

if np.std(constant_data) == 0:
    print("Correlation: Undefined (zero standard deviation)")
else:
    print("Correlation:", np.corrcoef(constant_data, quiz_marks)[0, 1])


