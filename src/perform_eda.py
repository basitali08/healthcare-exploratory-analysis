import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os
from datetime import datetime

# Ensure directories exist
os.makedirs('data', exist_ok=True)
os.makedirs('notebooks', exist_ok=True)
os.makedirs('src', exist_ok=True)

print('Heart Disease Exploratory Data Analysis')
print(f'Analysis started at: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}')

# Load the dataset
df = pd.read_csv('data/raw/heart_disease.csv')
print(f'\nDataset loaded successfully with shape: {df.shape}')

# 1. Basic Information
print('\n=== 1. DATASET OVERVIEW ===')
print(df.info())

print('\n=== 2. FIRST FEW ROWS ===')
print(df.head())

print('\n=== 3. BASIC STATISTICS ===')
print(df.describe())

# 2. Missing Values Analysis
print('\n=== 4. MISSING VALUES ANALYSIS ===')
missing_values = df.isnull().sum()
missing_percentage = (df.isnull().sum() / len(df)) * 100
missing_df = pd.DataFrame({
    'Missing Count': missing_values,
    'Missing Percentage': missing_percentage
})
print(missing_df[missing_df['Missing Count'] > 0])

# 3. Target Variable Analysis
print('\n=== 5. TARGET VARIABLE ANALYSIS ===')
print('Target distribution:')
target_counts = df['target'].value_counts().sort_index()
print(target_counts)
print(f'\nTarget percentage:')
print((target_counts / len(df) * 100).round(2))

# 4. Univariate Analysis
print('\n=== 6. UNIVARIATE ANALYSIS ===')

# Numerical columns
numerical_cols = df.select_dtypes(include=[np.number]).columns.tolist()
print(f'Numerical columns: {numerical_cols}')

# Categorical columns (based on domain knowledge)
categorical_cols = ['sex', 'cp', 'fbs', 'restecg', 'exang', 'slope', 'ca', 'thal']
print(f'Categorical columns: {categorical_cols}')

# 5. Correlation Analysis
print('\n=== 7. CORRELATION ANALYSIS ===')
correlation_matrix = df[numerical_cols].corr()
print('Correlation with target:')
target_corr = correlation_matrix['target'].sort_values(key=abs, ascending=False)
print(target_corr)

# 6. Save insights to file
print('\n=== 8. SAVING INSIGHTS ===')
with open('data/eda_insights.txt', 'w') as f:
    f.write('Heart Disease EDA Insights\n')
    f.write('='*30 + '\n\n')
    f.write(f'Analysis Date: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}\n')
    f.write(f'Dataset Shape: {df.shape}\n\n')
    
    f.write('1. Dataset Overview:\n')
    f.write(f'   - Total samples: {len(df)}\n')
    f.write(f'   - Features: {len(df.columns)}\n')
    f.write(f'   - Missing values: {df.isnull().sum().sum()}\n\n')
    
    f.write('2. Target Distribution:\n')
    for val, count in target_counts.items():
        pct = (count / len(df)) * 100
        f.write(f'   - Target {val}: {count} samples ({pct:.1f}%)\n')
    f.write('\n')
    
    f.write('3. Missing Values:\n')
    for col in missing_df[missing_df['Missing Count'] > 0].index:
        missing_count = missing_df.loc[col, 'Missing Count']
        missing_pct = missing_df.loc[col, 'Missing Percentage']
        f.write(f'   - {col}: {missing_count} missing ({missing_pct:.1f}%)\n')
    f.write('\n')
    
    f.write('4. Top 5 Features Correlated with Target:\n')
    for feature, corr in target_corr.head().items():
        if feature != 'target':
            f.write(f'   - {feature}: {corr:.3f}\n')

print('EDA insights saved to data/eda_insights.txt')

# 7. Create visualizations
print('\n=== 9. CREATING VISUALIZATIONS ===')

# Set up the plotting area
fig = plt.figure(figsize=(20, 15))

# Plot 1: Target distribution
plt.subplot(3, 4, 1)
df['target'].value_counts().sort_index().plot(kind='bar', color=['skyblue', 'lightcoral'])
plt.title('Target Distribution')
plt.xlabel('Heart Disease (0 = No, 1 = Yes)')
plt.ylabel('Count')
plt.xticks(rotation=0)

# Plot 2: Age distribution
plt.subplot(3, 4, 2)
plt.hist(df['age'], bins=20, edgecolor='black', alpha=0.7)
plt.title('Age Distribution')
plt.xlabel('Age')
plt.ylabel('Frequency')

# Plot 3: Cholesterol distribution
plt.subplot(3, 4, 3)
plt.hist(df['chol'], bins=20, edgecolor='black', alpha=0.7, color='green')
plt.title('Cholesterol Distribution')
plt.xlabel('Cholesterol (mg/dl)')
plt.ylabel('Frequency')

# Plot 4: Max heart rate distribution
plt.subplot(3, 4, 4)
plt.hist(df['thalach'], bins=20, edgecolor='black', alpha=0.7, color='orange')
plt.title('Max Heart Rate Distribution')
plt.xlabel('Max Heart Rate')
plt.ylabel('Frequency')

# Plot 5: Sex vs Target
plt.subplot(3, 4, 5)
sex_target = pd.crosstab(df['sex'], df['target'])
sex_target.plot(kind='bar', stacked=True, color=['skyblue', 'lightcoral'])
plt.title('Sex vs Heart Disease')
plt.xlabel('Sex (0 = Female, 1 = Male)')
plt.ylabel('Count')
plt.legend(['No Disease', 'Disease'])
plt.xticks(rotation=0)

# Plot 6: Chest pain type vs Target
plt.subplot(3, 4, 6)
cp_target = pd.crosstab(df['cp'], df['target'])
cp_target.plot(kind='bar', stacked=True, colormap='Set2')
plt.title('Chest Pain Type vs Heart Disease')
plt.xlabel('Chest Pain Type')
plt.ylabel('Count')
plt.legend(['No Disease', 'Disease'])
plt.xticks(rotation=0)

# Plot 7: Correlation heatmap
plt.subplot(3, 4, 7)
sns.heatmap(df[numerical_cols].corr(), annot=True, fmt='.2f', cmap='coolwarm', center=0)
plt.title('Correlation Heatmap')

# Plot 8: Boxplot for age by target
plt.subplot(3, 4, 8)
df.boxplot(column='age', by='target', grid=False)
plt.title('Age Distribution by Heart Disease')
plt.suptitle('')  # Remove default suptitle
plt.xlabel('Heart Disease (0 = No, 1 = Yes)')
plt.ylabel('Age')

# Plot 9: Boxplot for cholesterol by target
plt.subplot(3, 4, 9)
df.boxplot(column='chol', by='target', grid=False)
plt.title('Cholesterol by Heart Disease')
plt.suptitle('')
plt.xlabel('Heart Disease (0 = No, 1 = Yes)')
plt.ylabel('Cholesterol (mg/dl)')

# Plot 10: Missing values visualization
plt.subplot(3, 4, 10)
missing_data = df.isnull().sum()
missing_data = missing_data[missing_data > 0]
if len(missing_data) > 0:
    missing_data.plot(kind='bar', color='red', alpha=0.7)
    plt.title('Missing Values by Feature')
    plt.ylabel('Count Missing')
    plt.xticks(rotation=45)
else:
    plt.text(0.5, 0.5, 'No Missing Values', ha='center', va='center')
    plt.title('Missing Values by Feature')

plt.tight_layout()
plt.savefig('data/eda_visualizations.png', dpi=300, bbox_inches='tight')
print('Visualizations saved to data/eda_visualizations.png')

print('\n=== EDA COMPLETE ===')
print('Summary of files created:')
print('- data/raw/heart_disease.csv (raw dataset)')
print('- data/eda_insights.txt (textual insights)')
print('- data/eda_visualizations.png (visualizations)')
print('\nNext steps:')
print('1. Commit and push these results to GitHub')
print('2. Consider building a predictive model next')
print('3. Document your process for scholarship applications')