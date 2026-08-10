# Google Play Store Data Analysis

## 📌 Project Overview

This project performs data cleaning, exploratory data analysis, and visualization on Google Play Store application data.

The objective is to analyze app categories, ratings, reviews, installations, pricing, size, and estimated revenue to identify useful patterns and business insights.

The project also uses Google Play Store user review data for review-related analysis.

## 🎯 Objectives

- Load and inspect Google Play Store datasets.
- Clean and preprocess application data.
- Handle missing and inconsistent values.
- Analyze app categories.
- Study app ratings and reviews.
- Compare free and paid applications.
- Analyze app prices.
- Examine app size and installation trends.
- Estimate revenue by app category.
- Generate meaningful visualizations.
- Identify useful business insights from the data.

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn

## 📂 Datasets

The project uses two datasets:

### 1. Google Play Store Dataset

`googleplaystore.csv`

Contains information such as:

- App name
- Category
- Rating
- Reviews
- Size
- Installs
- Type
- Price

### 2. Google Play Store Reviews Dataset

`reviews.csv`

Contains user review information that can be used to analyze customer feedback and sentiment.

## 🧹 Data Cleaning

The following preprocessing steps were performed:

- Removed unnecessary or duplicate records.
- Handled missing values.
- Converted numerical columns into appropriate data types.
- Cleaned the `Reviews` column.
- Cleaned the `Price` column by removing the `$` symbol.
- Converted price values to numerical format.
- Cleaned the `Size` column.
- Converted app size values into numerical values.
- Handled `Varies with device` values.
- Prepared the dataset for analysis and visualization.

## 📊 Analysis Performed

### 1. Apps by Category

The number of applications in each category was analyzed to identify categories with the largest number of apps.

### 2. Average Rating by Category

Average application ratings were calculated for different categories to compare user satisfaction.

### 3. Distribution of Ratings

The distribution of application ratings was analyzed to understand the overall rating pattern.

### 4. Free vs Paid Apps

Applications were compared based on whether they are free or paid.

### 5. Price Distribution

The prices of paid applications were analyzed to understand pricing patterns.

### 6. Size vs Installs

The relationship between application size and number of installations was visualized.

### 7. Estimated Revenue by Category

Estimated revenue was analyzed across different app categories to identify potentially profitable categories.

## 📈 Visualizations

The project includes the following visualizations:

- Apps by Category
- Average Rating by Category
- Distribution of Ratings
- Estimated Revenue by Category
- Free vs Paid Apps
- Price Distribution
- Size vs Installs

## 🔍 Key Insights

The analysis helps understand:

- Which categories contain the highest number of applications.
- How application ratings vary across categories.
- The distribution of user ratings.
- The proportion of free and paid applications.
- Pricing patterns of paid applications.
- The relationship between app size and installations.
- Categories with higher estimated revenue potential.

## 💡 Business Recommendations

Based on the analysis, businesses and app developers can:

1. Focus on categories with strong installation and revenue potential.
2. Monitor user ratings to improve app quality and customer satisfaction.
3. Use competitive pricing strategies for paid applications.
4. Optimize application size without negatively affecting functionality.
5. Study successful categories before launching new applications.
6. Use customer reviews to identify areas for product improvement.

## 📁 Project Structure

```text
DataAnalytics-Task4-GooglePlayStoreAnalysis/
│
├── README.md
├── code.py
├── googleplaystore.csv
├── reviews.csv
│
├── Apps By Category.png
├── Average rating by category.png
├── Distribution Of Ratings.png
├── Estimated Revenue By Category.png
├── Free Vs Paid.png
├── Price Distribution.png
└── Size Vs Installs.png
