import pandas as pd
import numpy as np

print('Creating sample Heart Disease Dataset...')
np.random.seed(42)
n_samples = 303

data = {
    'age': np.random.randint(29, 77, n_samples),
    'sex': np.random.randint(0, 2, n_samples),
    'cp': np.random.randint(0, 4, n_samples),
    'trestbps': np.random.randint(94, 200, n_samples),
    'chol': np.random.randint(126, 564, n_samples),
    'fbs': np.random.randint(0, 2, n_samples),
    'restecg': np.random.randint(0, 3, n_samples),
    'thalach': np.random.randint(71, 202, n_samples),
    'exang': np.random.randint(0, 2, n_samples),
    'oldpeak': np.round(np.random.uniform(0, 6.2, n_samples), 1),
    'slope': np.random.randint(0, 3, n_samples),
    'ca': np.random.randint(0, 4, n_samples),
    'thal': np.random.randint(0, 3, n_samples),
    'target': np.random.randint(0, 2, n_samples)
}

df = pd.DataFrame(data)
# Add some missing values
for col in ['ca', 'thal']:
    mask = np.random.random(n_samples) < 0.05
    df.loc[mask, col] = np.nan

df.to_csv('data/raw/heart_disease.csv', index=False)
print(f'Dataset created with shape: {df.shape}')
print('Saved to data/raw/heart_disease.csv')