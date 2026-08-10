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

📈 RFM Analysis

RFM analysis was performed to understand customer behaviour.

Recency

Measures how recently a customer made a purchase.

Frequency

Measures how frequently a customer makes purchases.

Monetary

Measures the total amount spent by a customer.

The three RFM features were used as the basis for customer segmentation.

🤖 K-Means Clustering

K-Means Clustering was used as the main machine learning algorithm.

Before clustering, the RFM features were standardized using StandardScaler.

The Elbow Method was used to determine a suitable number of clusters.

The final model uses:

Number of Clusters = 4
📊 Visualizations

The project generates the following visualizations:

Elbow Method
Customer Clusters: Recency vs Monetary
Customer Clusters: Frequency vs Monetary
Number of Customers per Cluster
Average RFM Values by Customer Cluster
🔍 Customer Segmentation

The clustering model divides customers into four groups based on their Recency, Frequency, and Monetary values.

The characteristics of each cluster are analyzed using the cluster profile.

Customer segments can generally represent groups such as:

High-value customers
Frequent customers
Recent but low-spending customers
Inactive or less-engaged customers

The exact characteristics are determined from the calculated RFM values for each cluster.

💡 Business Recommendations

Customer segmentation can help businesses improve their marketing strategies.

High-Value Customers
Provide premium membership programs.
Offer exclusive discounts.
Give early access to new products.
Focus on customer retention.
Frequent Customers
Introduce loyalty reward programs.
Provide referral rewards.
Encourage repeat purchases.
Recent but Low-Spending Customers
Use cross-selling strategies.
Recommend related products.
Provide product bundles.
Encourage higher-value purchases.
Inactive Customers
Send personalized win-back campaigns.
Provide limited-time offers.
Use targeted email marketing.
Encourage customers to return.
📁 Project Structure
DataAnalytics-L2-CustomerSegmentation/
│
├── code.py
├── e_commerce.csv
├── customer_segments.csv
├── README.md
│
├── Elbow Method.png
├── Customer Clusters Recency Monetary.png
├── Customer Clusters Frequency Monetary.png
├── Customers per Cluster.png
└── Cluster Profile.png
📚 Skills Demonstrated
Data Cleaning
Data Preprocessing
Exploratory Data Analysis
RFM Analysis
Feature Engineering
Feature Scaling
K-Means Clustering
Elbow Method
Data Visualization
Customer Behaviour Analysis
Business Insight Generation
