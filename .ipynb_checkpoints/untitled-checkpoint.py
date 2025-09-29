import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

sns.set(style="whitegrid")

df = sns.load_dataset("titanic")

print(df.head())
print(df.info())
print(df.describe())
print(df.nunique())
print(df.isnull().sum())

print(df['survived'].value_counts())
print(df['pclass'].value_counts())
print(df['sex'].value_counts())
print(df['embarked'].value_counts())

plt.figure(figsize=(8,5))
sns.histplot(df['age'], bins=30, kde=True)
plt.title("Age Distribution")
plt.show()

plt.figure(figsize=(6,4))
sns.countplot(x="survived", data=df)
plt.title("Survival Count")
plt.show()

plt.figure(figsize=(6,4))
sns.countplot(x="pclass", data=df)
plt.title("Passenger Class Count")
plt.show()

plt.figure(figsize=(6,4))
sns.countplot(x="sex", hue="survived", data=df)
plt.title("Survival by Gender")
plt.show()

plt.figure(figsize=(6,4))
sns.countplot(x="pclass", hue="survived", data=df)
plt.title("Survival by Passenger Class")
plt.show()

plt.figure(figsize=(6,4))
sns.boxplot(x="survived", y="age", data=df)
plt.title("Age vs Survival")
plt.show()

plt.figure(figsize=(10,6))
sns.heatmap(df.corr(), annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap")
plt.show()

sns.pairplot(df[["survived","age","fare","pclass"]], hue="survived")
plt.show()

plt.figure(figsize=(10,6))
sns.heatmap(df.isnull(), cbar=False, cmap="viridis")
plt.title("Missing Values Heatmap")
plt.show()
