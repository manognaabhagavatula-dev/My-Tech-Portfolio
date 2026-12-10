# Titanic Survival Prediction

## 📌 Project Overview

A machine learning classification project built using Python and Scikit-learn to analyze passenger survival patterns during the Titanic disaster and predict whether a passenger survived or not.

The project follows a complete machine learning workflow, starting with data preprocessing and exploratory data analysis, followed by training and comparing multiple classification algorithms to identify the best-performing model.

## 🎯 Objectives

- Understand and analyze the Titanic passenger dataset.
- Clean and preprocess passenger information.
- Perform Exploratory Data Analysis (EDA).
- Identify factors influencing passenger survival.
- Analyze survival patterns based on gender, age, passenger class, and family size.
- Build and compare multiple machine learning classification models.
- Evaluate model performance using cross-validation and ROC-AUC analysis.
- Identify important features influencing survival predictions.

## 📊 Dataset

The project uses the Titanic passenger dataset containing 891 passenger records.

The dataset includes passenger demographics, ticket information, family details, and survival status.

| Attribute | Details |
|---|---|
| Total records | 891 passengers |
| Target variable | Survived |
| Classification type | Binary Classification |
| Survival status 0 | Did not survive |
| Survival status 1 | Survived |

### Important Features

- `PassengerId` – Unique passenger identifier.
- `Survived` – Passenger survival status.
- `Pclass` – Passenger class (1st, 2nd, or 3rd).
- `Sex` – Passenger gender.
- `Age` – Passenger age.
- `SibSp` – Number of siblings or spouses aboard.
- `Parch` – Number of parents or children aboard.
- `Fare` – Passenger ticket fare.
- `Embarked` – Port of embarkation.
- `Alone` – Indicates whether the passenger was traveling alone.

**Target Variable:** `Survived`

- `0` – Did not survive.
- `1` – Survived.

## 🛠️ Technologies Used

- **Python 3.11** — Main programming language.
- **Pandas** — Data manipulation and analysis.
- **NumPy** — Numerical computing.
- **Matplotlib** — Data visualization.
- **Seaborn** — Statistical data visualization.
- **Scikit-learn** — Machine learning algorithms, preprocessing, model selection, and evaluation.
- **Jupyter Notebook** — Development and execution environment.
- **Google Colab** — Notebook-based development environment.

## 🔄 Project Workflow

### Step 1: Data Cleaning and Preprocessing

- Loaded the Titanic passenger dataset using Seaborn.
- Examined dataset structure, data types, and missing values.
- Removed unnecessary and redundant columns, including `deck`, `embark_town`, `alive`, `class`, `who`, and `adult_male`.
- Handled missing age values using median imputation.
- Handled missing embarkation values using mode imputation.
- Converted categorical gender values into numerical representations (0 for Male and 1 for Female).
- Applied One-Hot Encoding to the Embarked feature.
- Used the existing `Alone` feature to analyze family travel patterns.
- Created an `Age Group` feature for age-based analysis.

### Step 2: Exploratory Data Analysis (EDA)

Performed visual analysis to understand passenger survival patterns using:

- Survival count based on passenger class.
- Overall survival distribution.
- Survival status by embarkation point.
- Age distribution by survival status using a histogram with KDE.
- Survival comparison between passengers traveling alone and with family.
- Feature correlation heatmap.

### Step 3: Machine Learning Model Development

Implemented and compared five classification algorithms:

1. **Logistic Regression** – Predicts survival using relationships between passenger features and survival probability.
2. **Decision Tree Classifier** – Classifies passengers using a tree-like decision structure.
3. **Random Forest Classifier** – Combines multiple decision trees to improve prediction performance.
4. **Support Vector Machine (SVM)** – Separates survivors and non-survivors using an optimal decision boundary.
5. **K-Nearest Neighbors (KNN)** – Predicts survival based on similarities between passenger records.

### Step 4: Model Evaluation

- Split the dataset into training (80%) and testing (20%) sets.
- Applied 5-Fold Cross-Validation for model comparison.
- Compared mean accuracy and standard deviation.
- Evaluated model performance using ROC curves and AUC scores.
- Examined Random Forest feature importance.
- Selected the best-performing classification model.

## 📈 Model Performance

The five classification algorithms were evaluated using 5-Fold Cross-Validation on the training dataset.

| Model | Mean Cross-Validation Accuracy |
|---|---:|
| Random Forest | **82.72%** |
| Decision Tree | 80.33% |
| Logistic Regression | 79.77% |
| K-Nearest Neighbors | 70.22% |
| Support Vector Machine | 68.11% |

**Best Performing Model:** Random Forest Classifier.

Random Forest achieved the highest mean cross-validation accuracy of **82.72%** among the five classification algorithms evaluated.

### Model Evaluation Techniques

- 5-Fold Cross-Validation
- Accuracy Score
- Standard Deviation
- ROC Curve Comparison
- Area Under the Curve (AUC)
- Feature Importance Analysis

## 🔍 Key Findings

The following findings were identified through exploratory data analysis and feature importance analysis.

- **Gender:** Female passengers had significantly higher survival rates than male passengers.
- **Passenger Class:** First-class passengers had better survival chances than second- and third-class passengers.
- **Age:** Children had higher survival rates than many adult age groups.
- **Family Status:** Passengers traveling with family generally had better survival rates than those traveling alone.
- **Fare:** Passengers who paid higher ticket fares generally had better survival outcomes.
- **Embarkation Point:** Passengers boarding at Cherbourg had a higher survival percentage in the analyzed dataset.

### Feature Importance

The Random Forest model identified the following features as important predictors of passenger survival:

1. Sex
2. Fare
3. Age
4. Passenger Class (Pclass)
5. SibSp
6. Parch
7. Embarked
8. Alone

## 🤖 Prediction Examples

The trained Random Forest model was used to predict survival outcomes for two sample passenger profiles.

### Example 1: High Survival Probability

| Attribute | Value |
|---|---|
| Passenger Class | 1st Class |
| Gender | Female |
| Age | 22 |
| Fare | £150 |
| Family | Traveling with 1 sibling |

**Model Prediction:** Survived

**Estimated Survival Probability:** 88.30%

### Example 2: Low Survival Probability

| Attribute | Value |
|---|---|
| Passenger Class | 3rd Class |
| Gender | Male |
| Age | 30 |
| Fare | £8 |
| Family | Traveling alone |

**Model Prediction:** Did Not Survive

**Estimated Death Probability:** 86.02%

*Note: These are statistical estimates based on historical dataset patterns, not definitive predictions of individual outcomes.*

## 📁 Project Structure

```text
Titanic-Survival-Prediction/
│
├── README.md
├── requirements.txt
├── Titanic_Project.ipynb
└── TITANIC_SURVIVAL_PROJECT_REPORT.pdf
```

### Project Files

| File | Description |
|---|---|
| `README.md` | Project overview, workflow, results, and instructions. |
| `requirements.txt` | List of required Python libraries. |
| `Titanic_Project.ipynb` | Jupyter Notebook containing data preprocessing, EDA, visualizations, and machine learning implementation. |
| `TITANIC_SURVIVAL_PROJECT_REPORT.pdf` | Detailed project report documenting methodology, analysis, model comparison, and findings. |

## ⚙️ Installation and Usage

### Prerequisites

- Anaconda or Miniconda
- Python 3.11
- Git
- Jupyter Notebook
- Internet connection for downloading the Seaborn dataset if it is not already cached locally.

### 1. Clone the Repository

```bash
git clone https://github.com/manognaabhagavatula-dev/My-Tech-Portfolio.git
```

### 2. Navigate to the Project Folder

```bash
cd My-Tech-Portfolio/Titanic-Survival-Prediction
```

### 3. Create a Conda Environment

```bash
conda create -n titanic-env python=3.11 -y
```

### 4. Activate the Environment

```bash
conda activate titanic-env
```

### 5. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 6. Register the Jupyter Kernel

```bash
python -m ipykernel install --user --name titanic-env --display-name "Python (Titanic)"
```

### 7. Launch Jupyter Notebook

```bash
jupyter notebook
```

### 8. Run the Project

- Open `Titanic_Project.ipynb` in Jupyter Notebook.
- Select the **Python (Titanic)** kernel.
- Execute the notebook cells sequentially to perform data preprocessing, exploratory data analysis, model training, and evaluation.
- Refer to `TITANIC_SURVIVAL_PROJECT_REPORT.pdf` for detailed project documentation and findings.

## 🚀 Future Improvements

- Develop an interactive web application using Streamlit.
- Allow users to enter passenger details and obtain survival predictions.
- Experiment with hyperparameter tuning to improve model performance.
- Explore additional feature engineering techniques.
- Improve model evaluation using additional classification metrics.
- Deploy the trained machine learning model as a web application.

## 🎓 Skills Demonstrated

- Python Programming
- Data Cleaning and Preprocessing
- Data Manipulation using Pandas
- Exploratory Data Analysis
- Statistical Data Visualization
- Feature Engineering
- Classification Algorithms
- Model Training and Evaluation
- Cross-Validation
- ROC-AUC Analysis
- Feature Importance Analysis
- Machine Learning Workflow

## 📝 Conclusion

The Titanic Survival Prediction project demonstrates how data analysis and machine learning techniques can be used to identify meaningful patterns and make predictions using historical passenger data.

The analysis highlights the influence of gender, passenger class, age, fare, and family structure on survival outcomes.

By implementing and comparing five classification algorithms, the Random Forest Classifier emerged as the best-performing model, achieving **82.72% mean cross-validation accuracy**.

The project provides practical experience in data preprocessing, exploratory data analysis, classification modeling, and model evaluation.

---

**Thank you for exploring my project!**
