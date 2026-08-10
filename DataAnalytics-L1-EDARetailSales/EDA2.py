

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


plt.style.use('ggplot')
sns.set_style('whitegrid')



df = pd.read_csv("retail_sales_dataset.csv")


df['Date'] = pd.to_datetime(df['Date'])


df['YearMonth'] = df['Date'].dt.to_period('M')



monthly_sales = df.groupby('YearMonth')['Total Amount'].sum()

plt.figure(figsize=(12,6))

plt.plot(
    monthly_sales.index.astype(str),
    monthly_sales.values,
    marker='o',
    linewidth=3
)

plt.title("Monthly Sales Trend", fontsize=16)
plt.xlabel("Month")
plt.ylabel("Total Sales")
plt.xticks(rotation=45)
plt.grid(True)

plt.tight_layout()
plt.show()


category_sales = (
    df.groupby('Product Category')['Total Amount']
      .sum()
      .sort_values(ascending=True)
)

plt.figure(figsize=(10,6))

sns.barplot(
    x=category_sales.values,
    y=category_sales.index
)

plt.title("Revenue by Product Category", fontsize=16)
plt.xlabel("Revenue")
plt.ylabel("Product Category")

plt.tight_layout()
plt.show()



plt.figure(figsize=(8,6))

numeric_data = df.select_dtypes(include='number')

sns.heatmap(
    numeric_data.corr(),
    annot=True,
    cmap='coolwarm',
    linewidths=0.5
)

plt.title("Correlation Heatmap", fontsize=16)

plt.tight_layout()
plt.show()
