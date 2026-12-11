import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error
import matplotlib.pyplot as plt


data = {
    'Student_ID': [f'S{i:02d}' for i in range(1, 19)],
    'Study_Hours': [1.5, 2.0, 2.5, 3.0, 3.5, 4.0, 4.5, 5.0,
                    5.5, 6.0, 6.5, 7.0, 7.5, 8.0, 8.5, 9.0, 9.5, 10.0],
    'Exam_Score': [50.2, 50.4, 56.3, 62.6, 58.3, 61.1, 71.1, 70.6,
                   68.4, 75.2, 73.9, 76.6, 82.2, 76.3, 79.9, 87.3, 88.2, 96.3]
}
df = pd.DataFrame(data)
print(df.head())
