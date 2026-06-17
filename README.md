<div align="center">

<img src="https://readme-typing-svg.herokuapp.com?font=Fira+Code&weight=700&size=28&duration=3000&pause=1000&color=4C72B0&center=true&vCenter=true&width=600&lines=%F0%9F%93%8A+Healthcare+EDA;Exploratory+Data+Analysis;UCI+Heart+Disease+Dataset" alt="Healthcare EDA" />

<br>

<img src="https://img.shields.io/badge/Python-3.9+-3776AB?style=for-the-badge&logo=python&logoColor=white&labelColor=1a1a2e">
<img src="https://img.shields.io/badge/Pandas-2.0+-150458?style=for-the-badge&logo=pandas&logoColor=white&labelColor=1a1a2e">
<img src="https://img.shields.io/badge/Matplotlib-3.7+-11557C?style=for-the-badge&logo=matplotlib&logoColor=white&labelColor=1a1a2e">
<img src="https://img.shields.io/badge/Seaborn-0.12+-4C72B0?style=for-the-badge&labelColor=1a1a2e">
<img src="https://img.shields.io/badge/Dataset-UCI%20Heart-005A9C?style=for-the-badge&labelColor=1a1a2e">
<img src="https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge&labelColor=1a1a2e">

<br>

<img src="https://github-readme-stats.vercel.app/api?username=basitali08&show_icons=true&theme=radical&hide_border=true&count_private=true" width="400">

</div>

---

## Overview

Comprehensive exploratory data analysis of the **UCI Heart Disease dataset** — 10+ visualizations uncovering patterns, correlations, and clinical insights.

---

## Dataset

**UCI Heart Disease (Cleveland)** — 303 patient records with 14 attributes:

| Type | Features |
|------|----------|
| **Demographic** | Age, Sex |
| **Clinical** | Chest Pain Type, Resting BP, Cholesterol, Fasting Blood Sugar, Resting ECG |
| **Exercise** | Max Heart Rate, Exercise Induced Angina, ST Depression, Slope |
| **Diagnostic** | Number of Major Vessels, Thalassemia, Heart Disease (target) |

---

## Key Findings

- **Chest pain type** is the strongest predictor of heart disease
- **Max heart rate** inversely correlates with heart disease risk
- **ST depression (oldpeak)** > 2mm strongly indicates disease
- **Men** show higher heart disease prevalence in this dataset
- **Age + cholesterol** interaction is significant above 55 years

---

## Visualizations

| Plot | Insight |
|------|---------|
| Age Distribution | Heart disease peaks at ages 55-65 |
| Correlation Heatmap | Feature relationships + target correlations |
| Chest Pain Analysis | Type 0 (asymptomatic) most associated with disease |
| ST Depression vs Age | Scatter with disease status overlay |
| Cholesterol by Age Group | Risk threshold analysis |
| Pairplot | Multi-feature relationships colored by diagnosis |

---

## Quick Start

```bash
pip install pandas numpy matplotlib seaborn scikit-learn jupyter
jupyter notebook
```

---

## Project Structure

```
healthcare-exploratory-analysis/
├── notebooks/                # Jupyter notebooks with full analysis
├── data/                     # UCI Heart Disease dataset
├── plots/                    # Generated visualizations (10+)
├── src/                      # Analysis scripts
└── README.md
```

---

## Tech Stack

| Technology | Purpose |
|------------|---------|
| Python 3.9+ | Core language |
| Pandas | Data manipulation |
| Matplotlib | Static visualizations |
| Seaborn | Statistical visualizations |
| Scikit-learn | Data preprocessing |

---

<div align="center">

**Built with Python, Pandas, Matplotlib, Seaborn**

[![GitHub stars](https://img.shields.io/github/stars/basitali08/healthcare-exploratory-analysis?style=social)](https://github.com/basitali08/healthcare-exploratory-analysis)
[![GitHub forks](https://img.shields.io/github/forks/basitali08/healthcare-exploratory-analysis?style=social)](https://github.com/basitali08/healthcare-exploratory-analysis)

</div>

---

<p align="center">
<b>Built by Basit Ali</b> · <a href="https://github.com/basitali08">GitHub</a> · <a href="mailto:whoisbasit@gmail.com">Email</a><br>
<sub>Data Science & Visualization · MS Data Science Portfolio</sub>
</p>