import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from textblob import TextBlob
import plotly.express as px
apps = pd.read_csv("googleplaystore.csv")
reviews = pd.read_csv("reviews.csv")

print(apps.head())
print(reviews.head())
apps = apps[['App','Category','Rating','Reviews','Size',
             'Installs','Type','Price']]

reviews = reviews[['appId','content']]
reviews.rename(columns={
    'appId':'App',
    'content':'Translated_Review'
}, inplace=True)

# Remove duplicates
apps.drop_duplicates(inplace=True)
reviews.drop_duplicates(inplace=True)

# Remove null values
apps.dropna(inplace=True)
reviews.dropna(inplace=True)

# Convert Installs
# Remove the corrupted row(s)
apps = apps[apps["Installs"] != "Free"]

# Clean Installs column
apps["Installs"] = apps["Installs"].astype(str)
apps["Installs"] = apps["Installs"].str.replace("+", "", regex=False)
apps["Installs"] = apps["Installs"].str.replace(",", "", regex=False)

# Convert to numeric safely
apps["Installs"] = pd.to_numeric(apps["Installs"], errors="coerce")

# Remove rows where conversion failed
apps.dropna(subset=["Installs"], inplace=True)

apps["Installs"] = apps["Installs"].astype(int)

# Convert Reviews
apps['Reviews'] = pd.to_numeric(apps['Reviews'])

# Convert Price
apps['Price'] = apps['Price'].str.replace('$','',regex=False)
apps['Price'] = apps['Price'].astype(float)

# Convert Size
# Clean Size column
apps["Size"] = apps["Size"].astype(str)

apps["Size"] = apps["Size"].str.replace("M", "", regex=False)
apps["Size"] = apps["Size"].str.replace("k", "", regex=False)

apps["Size"] = apps["Size"].replace("Varies with device", np.nan)

apps["Size"] = pd.to_numeric(apps["Size"], errors="coerce")

apps["Size"].fillna(apps["Size"].median(), inplace=True)
print(apps.info())
plt.figure(figsize=(12,6))
sns.countplot(y='Category',data=apps,
              order=apps['Category'].value_counts().index)
plt.title("Apps by Category")
plt.show()
plt.figure(figsize=(8,5))
sns.histplot(apps['Rating'],bins=20,kde=True)
plt.title("Distribution of Ratings")
plt.show()
avg = apps.groupby("Category")["Rating"].mean().sort_values()

plt.figure(figsize=(12,6))
avg.plot(kind='barh')
plt.title("Average Rating by Category")
plt.show()
plt.figure(figsize=(8,6))
sns.scatterplot(data=apps,
                x='Size',
                y='Installs')
plt.title("Size vs Installs")
plt.show()

print("Correlation")
print(apps[['Size','Installs']].corr())
plt.figure(figsize=(5,5))
apps['Type'].value_counts().plot(kind='pie',autopct='%1.1f%%')
plt.ylabel("")
plt.title("Free vs Paid Apps")
plt.show()
paid = apps[apps['Type']=='Paid']

plt.figure(figsize=(8,5))
sns.histplot(paid['Price'],bins=20)
plt.title("Price Distribution")
plt.show()
paid['Revenue'] = paid['Price'] * paid['Installs']

revenue = paid.groupby('Category')['Revenue'].sum().sort_values(ascending=False)

plt.figure(figsize=(12,6))
revenue.plot(kind='bar')
plt.title("Estimated Revenue by Category")
plt.ylabel("Revenue")
plt.show()
def sentiment(review):
    score = TextBlob(str(review)).sentiment.polarity

    if score > 0:
        return "Positive"
    elif score < 0:
        return "Negative"
    else:
        return "Neutral"

reviews["Sentiment"] = reviews["Translated_Review"].apply(sentiment)

print(reviews["Sentiment"].value_counts())
merged = pd.merge(
    apps,
    reviews,
    left_on="App",
    right_on="App",
    how="inner"
)

sent = merged.groupby(["Category","Sentiment"]).size().unstack(fill_value=0)

sent.plot(kind="bar",figsize=(14,6))
plt.title("Sentiment by Category")
plt.show()
fig = px.scatter(
    apps,
    x="Size",
    y="Installs",
    color="Category",
    hover_name="App",
    title="Interactive Size vs Installs"
)

fig.show()
apps.to_csv("cleaned_googleplaystore.csv",index=False)