# Titanic Survival Prediction

## Project Overview

The Titanic Survival Prediction project uses data analysis and machine learning techniques to understand the factors that influenced passenger survival during the Titanic disaster.

The objective is to analyze passenger information such as age, gender, passenger class, fare, and family size to predict whether a passenger survived or not.

## Project Objectives

- Understand the Titanic passenger dataset.
- Perform data cleaning and preprocessing.
- Conduct Exploratory Data Analysis (EDA).
- Identify important factors influencing passenger survival.
- Build and compare multiple machine learning classification models.
- Evaluate model performance and select the best-performing model.

## Technologies Used

- **Programming Language:** Python
- **Data Analysis:** Pandas, NumPy
- **Data Visualization:** Matplotlib, Seaborn
- **Machine Learning:** Scikit-learn
- **Development Environment:** Google Colab, Jupyter Notebook

## Dataset Information

The project uses the Titanic passenger dataset containing 891 passenger records.

Important features include:

- PassengerId
- Survived
- Pclass
- Sex
- Age
- SibSp
- Parch
- Fare
- Embarked
- Alone

**Target Variable:** `Survived`

- 0 – Did not survive
- 1 – Survived

## Project Workflow

### 1. Data Cleaning and Preprocessing

- Removed redundant columns and columns with excessive missing values.
- Handled missing age values using median imputation.
- Handled missing embarkation values using mode imputation.
- Converted categorical variables into numerical representations.
- Applied one-hot encoding to the Embarked feature.
- Created additional features such as Alone and Age Group.

### 2. Exploratory Data Analysis (EDA)

Performed visual analysis to understand survival patterns using:

- Survival count based on passenger class.
- Overall survival distribution.
- Survival status by embarkation point.
- Age distribution by survival status.
- Survival comparison between passengers traveling alone and with family.
- Correlation heatmap.

### 3. Machine Learning Models

Implemented and compared five classification algorithms:

1. Logistic Regression
2. Decision Tree Classifier
3. Random Forest Classifier
4. Support Vector Machine (SVM)
5. K-Nearest Neighbors (KNN)

### 4. Model Evaluation

- Split the dataset into training (80%) and testing (20%) sets.
- Used 5-Fold Cross-Validation for model comparison.
- Evaluated accuracy scores.
- Compared ROC curves and AUC scores.
- Examined Random Forest feature importance.

## Model Performance

The Random Forest Classifier achieved the highest mean cross-validation accuracy.

| Model | Performance |
|---|---|
| Random Forest | 81.47% mean accuracy |

Random Forest was selected as the best-performing model among the five algorithms evaluated.

## Key Findings

- Gender was one of the strongest predictors of survival.
- First-class passengers had higher survival rates than passengers in lower classes.
- Children had better survival chances than many adult age groups.
- Passengers traveling with family generally had higher survival rates than those traveling alone.
- Fare and passenger class were important indicators of survival patterns.

## Project Files

- `Titanic_Project.ipynb` – Jupyter Notebook containing Python code, data analysis, visualizations, and machine learning implementation.
- `TITANIC_SURVIVAL_PROJECT_REPORT.pdf` – Detailed project report documenting the analysis, methodology, model comparison, and findings.

## How to Run the Project

1. Clone or download this repository.
2. Install the required Python libraries:

   ```bash
   pip install pandas numpy seaborn matplotlib scikit-learn
   ```

3. Open `Titanic_Project.ipynb` using Jupyter Notebook or Google Colab.
4. Run the notebook cells sequentially to explore the analysis and model implementation.

## Conclusion

This project demonstrates how data analysis and machine learning can be used to identify patterns and make predictions using historical passenger data.

The analysis highlights the influence of gender, passenger class, age, and family structure on Titanic survival outcomes.

---

**Thank you for exploring my project!**