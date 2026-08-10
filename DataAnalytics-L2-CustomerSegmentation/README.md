# Customer Segmentation using K-Means Clustering

## 📌 Project Overview

This project focuses on Customer Segmentation using Exploratory Data Analysis (EDA), RFM Analysis, and K-Means Clustering.

The objective is to group customers based on their purchasing behaviour and identify different customer segments. These segments can help businesses develop targeted marketing strategies, improve customer retention, and increase revenue.

## 🎯 Objectives

- Analyze the retail customer dataset.
- Clean and preprocess the data.
- Handle missing customer information.
- Remove cancelled transactions and invalid quantities/prices.
- Perform RFM (Recency, Frequency, Monetary) analysis.
- Standardize customer features.
- Determine the optimal number of clusters using the Elbow Method.
- Apply K-Means Clustering.
- Visualize customer segments.
- Analyze the characteristics of each customer cluster.
- Generate business and marketing recommendations.

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn

## 📊 Dataset

The project uses an e-commerce/retail transactions dataset containing information such as:

- Invoice Number
- Stock Code
- Product Description
- Quantity
- Invoice Date
- Unit Price
- Customer ID
- Country

### Dataset Information

Initial dataset size:

**541,909 rows × 8 columns**

After data cleaning:

**397,884 rows × 8 columns**

The cleaned dataset was used for customer-level RFM analysis.

## 🧹 Data Cleaning

The following preprocessing steps were performed:

1. Removed records with missing `CustomerID`.
2. Removed cancelled invoices.
3. Removed transactions with negative or zero quantities.
4. Removed transactions with negative or zero unit prices.
5. Converted `InvoiceDate` into datetime format.
6. Created a new `TotalAmount` feature.

The total transaction amount was calculated using:

```text
TotalAmount = Quantity × UnitPrice
