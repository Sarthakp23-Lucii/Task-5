# 🛳 Titanic Dataset Exploratory Data Analysis (EDA)

## 📌 Project Overview
This project performs **Exploratory Data Analysis (EDA)** on the Titanic dataset using Python.  
The analysis explores passenger demographics, survival patterns, and relationships between features like **age, gender, class, and fare**.



## 🔧 Steps Performed

### **a. Basic Exploration**
- Used `.info()`, `.describe()`, `.value_counts()` to understand the dataset.
- Checked for missing values and unique counts.

### **b. Histograms**
- Visualized **Age Distribution** to identify the most common passenger ages.

### **c. Boxplots**
- Analyzed **Age vs Survival** trends.

### **d. Scatterplots**
- Plotted **Fare vs Age** with survival highlighted.

### **e. Relationships & Trends**
- **Pairplot**: Compared `age`, `fare`, `pclass`, and `survived`.
- **Heatmap**: Showed correlations between numeric variables.

### **f. Summary of Findings**
- Most passengers were **20–40 years old**.
- **Females** had higher survival rates than males.
- **First-class passengers** had the highest survival, **third-class the lowest**.
- **Higher fares** (wealthier passengers) correlated with survival.
- **Children** had better survival chances, while elderly had lower.



## 📊 Visualizations
- Histogram (Age distribution)  
- Boxplot (Age vs Survival)  
- Scatterplot (Fare vs Age, colored by survival)  
- Countplots (Survival by gender, class)  
- Pairplot (selected numeric features)  
- Correlation Heatmap  
- Missing Values Heatmap  



## 🚀 Tech Stack
- **Python 3**
- **pandas**
- **seaborn**
- **matplotlib**
- **Jupyter Notebook**



## 📁 How to Run
1. Clone the repo:
   ```bash
   git clone https://github.com/<your-username>/titanic-eda.git
   cd titanic-eda
