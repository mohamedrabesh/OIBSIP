import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

plt.style.use('ggplot')
sns.set_style("whitegrid")
df = pd.read_csv("retail_sales_dataset.csv")

df.head()
print("Shape of Dataset:")
print(df.shape)

print("\nData Types:")
print(df.dtypes)

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDataset Information:")
df.info()
df['Date'] = pd.to_datetime(df['Date'])

df['Month'] = df['Date'].dt.month_name()

df['Quarter'] = df['Date'].dt.quarter

df['YearMonth'] = df['Date'].dt.to_period('M')
df.describe()
df.mean(numeric_only=True)
df.median(numeric_only=True)
df.mode().iloc[0]
df.std(numeric_only=True)
monthly_sales = df.groupby('YearMonth')['Total Amount'].sum()

plt.figure(figsize=(12,5))

monthly_sales.plot(marker='o')

plt.title("Monthly Sales Trend")

plt.xlabel("Month")

plt.ylabel("Sales")

plt.xticks(rotation=45)

plt.show()
quarter_sales = df.groupby('Quarter')['Total Amount'].sum()

plt.figure(figsize=(8,5))

quarter_sales.plot(marker='o')

plt.title("Quarterly Sales")

plt.xlabel("Quarter")

plt.ylabel("Sales")

plt.show()
plt.figure(figsize=(8,5))

sns.histplot(df['Age'], bins=20, kde=True)

plt.title("Customer Age Distribution")

plt.show()
plt.figure(figsize=(6,6))

df['Gender'].value_counts().plot.pie(
    autopct="%1.1f%%"
)

plt.ylabel("")

plt.title("Gender Distribution")

plt.show()
top_products = df.groupby('Product Category')['Quantity'].sum().sort_values(ascending=False).head(10)

plt.figure(figsize=(10,5))

sns.barplot(
    x=top_products.values,
    y=top_products.index
)

plt.title("Top Selling Products")

plt.xlabel("Quantity Sold")

plt.show()
category_sales = df.groupby('Product Category')['Total Amount'].sum().sort_values()

plt.figure(figsize=(10,5))

sns.barplot(
    x=category_sales.values,
    y=category_sales.index
)

plt.title("Revenue by Product Category")

plt.show()
plt.figure(figsize=(8,6))

sns.heatmap(
    df.corr(numeric_only=True),
    annot=True,
    cmap="coolwarm"
)

plt.title("Correlation Matrix")

plt.show()
bins = [0,20,30,40,50,60,100]

labels = ['<20','21-30','31-40','41-50','51-60','60+']

df['Age Group'] = pd.cut(df['Age'], bins=bins, labels=labels)

sales_age = df.groupby('Age Group')['Total Amount'].sum()

plt.figure(figsize=(8,5))

sales_age.plot(kind='bar')

plt.title("Sales by Age Group")

plt.ylabel("Revenue")

plt.show()
plt.figure(figsize=(7,5))

sns.boxplot(
    x='Gender',
    y='Total Amount',
    data=df
)

plt.title("Revenue Distribution by Gender")

plt.show()
