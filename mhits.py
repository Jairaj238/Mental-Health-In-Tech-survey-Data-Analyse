import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

filename = "your_file.csv"
df = pd.read_csv(filename)

print("First 5 rows:\n", df.head())

print("\nInfo:")
print(df.info())

print("\nMissing values:")
print(df.isnull().sum())

print("\nSummary Stats:")
print(df.describe(include='all'))

plt.figure(figsize=(10,5))
sns.histplot(df['Age'], bins=30, kde=True, color='skyblue')
plt.title("Age Distribution")
plt.xlabel("Age")
plt.ylabel("Count")
plt.grid(True)
plt.show()

plt.figure(figsize=(8,5))
sns.countplot(y='Gender', data=df, order=df['Gender'].value_counts().index, palette='Set2')
plt.title("Gender Distribution")
plt.xlabel("Count")
plt.ylabel("Gender")
plt.grid(True)
plt.show()

plt.figure(figsize=(6,4))
sns.countplot(x='treatment', data=df, palette='Set1')
plt.title("Sought Mental Health Treatment?")
plt.xlabel("Treatment")
plt.ylabel("Count")
plt.grid(True)
plt.show()

plt.figure(figsize=(12,6))
top_countries = df['Country'].value_counts().head(10)
sns.barplot(x=top_countries.index, y=top_countries.values, palette='coolwarm')
plt.title("Top 10 Countries by Responses")
plt.ylabel("Responses")
plt.xticks(rotation=45)
plt.grid(True)
plt.show()

plt.figure(figsize=(7,4))
sns.countplot(x='work_interfere', data=df, palette='pastel')
plt.title("Does Mental Health Interfere with Work?")
plt.xlabel("Work Interference")
plt.ylabel("Count")
plt.grid(True)
plt.show()
