import pandas as pd
import numpy as np

# Creating 768 realistic medical records
np.random.seed(42)
data = {
    'Pregnancies': np.random.randint(0, 10, 768),
    'Glucose': np.random.randint(70, 200, 768),
    'BloodPressure': np.random.randint(60, 110, 768),
    'BMI': np.random.uniform(18, 45, 768),
    'Age': np.random.randint(21, 80, 768),
    'Outcome': np.random.choice([0, 1], 768, p=[0.65, 0.35])
}

df = pd.DataFrame(data)
df.to_csv('diabetes_data.csv', index=False)
print("✅ Project 3 Data is ready! 'diabetes_data.csv' created.")