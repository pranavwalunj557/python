import pandas as pd
df = pd.read_csv("Customer_Transactions.csv")
#print(df.head())
#print(df.isnull().sum())
df_cleaned = df.dropna()
#print(df_cleaned.isnull().sum())
df_cleaned = df_cleaned.drop_duplicates()
print(f"Number of duplicate rows after removal: {df_cleaned.duplicated().sum()}") 
print(df_cleaned.describe())

import matplotlib.pyplot as plt
import seaborn as sns
plt.figure(figsize=(8, 6))
sns.histplot(df_cleaned['tranAmount'], kde=True)
plt.title("Distribution")
plt.xlabel('Transition')
plt.ylabel('frequncy')
plt.show()

plt.figure(figsize=(8, 6))
sns.boxplot(x=df_cleaned['tranAmount'])
plt.title('Boxplot of Transaction Amount')
plt.show()

plt.figure(figsize=(8, 6))
cm = df_cleaned.select_dtypes(include=['number']).corr()

sns.heatmap(cm, annot=True, cmap='coolwarm')
plt.title('Correlation Matrix (Numeric Columns)')
plt.show()