# ==========================================================
# CUSTOMER SEGMENTATION ANALYSIS USING K-MEANS CLUSTERING
# OIBSIP - Data Analytics
# ==========================================================

# Import Libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
import warnings

warnings.filterwarnings("ignore")

# ----------------------------------------------------------
# 1. LOAD DATASET
# ----------------------------------------------------------

df = pd.read_csv("e_commerce.csv", encoding="latin1")

print("Dataset Shape:", df.shape)

print("\nFirst 5 Rows")
print(df.head())

print("\nData Types")
print(df.dtypes)

print("\nMissing Values")
print(df.isnull().sum())

# ----------------------------------------------------------
# 2. DATA CLEANING
# ----------------------------------------------------------

# Remove rows with missing CustomerID
df = df.dropna(subset=["CustomerID"])

# Remove cancelled invoices
df = df[~df["InvoiceNo"].astype(str).str.startswith("C")]

# Remove negative or zero quantity
df = df[df["Quantity"] > 0]

# Remove negative or zero prices
df = df[df["UnitPrice"] > 0]

print("\nDataset Shape after Cleaning:", df.shape)

# Convert InvoiceDate to datetime
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

# Calculate total amount
df["TotalAmount"] = df["Quantity"] * df["UnitPrice"]

# ----------------------------------------------------------
# 3. RFM ANALYSIS
# ----------------------------------------------------------

# Snapshot date
snapshot_date = df["InvoiceDate"].max() + pd.Timedelta(days=1)

# Calculate Recency, Frequency and Monetary Value
rfm = df.groupby("CustomerID").agg({
    "InvoiceDate": lambda x: (snapshot_date - x.max()).days,
    "InvoiceNo": "nunique",
    "TotalAmount": "sum"
})

# Rename columns
rfm.columns = ["Recency", "Frequency", "Monetary"]

print("\nRFM Data")
print(rfm.head())

# ----------------------------------------------------------
# 4. DESCRIPTIVE STATISTICS
# ----------------------------------------------------------

print("\nDescriptive Statistics")
print(rfm.describe())

print("\nAverage Customer Monetary Value:")
print(rfm["Monetary"].mean())

print("\nAverage Purchase Frequency:")
print(rfm["Frequency"].mean())

# ----------------------------------------------------------
# 5. STANDARDIZATION
# ----------------------------------------------------------

scaler = StandardScaler()

rfm_scaled = scaler.fit_transform(rfm)

# ----------------------------------------------------------
# 6. ELBOW METHOD
# ----------------------------------------------------------

wcss = []

for i in range(1, 11):

    kmeans = KMeans(
        n_clusters=i,
        random_state=42,
        n_init=10
    )

    kmeans.fit(rfm_scaled)

    # Correct attribute
    wcss.append(kmeans.inertia_)

# Plot Elbow Method
plt.figure(figsize=(8, 5))

plt.plot(
    range(1, 11),
    wcss,
    marker="o"
)

plt.title("Elbow Method for Optimal Number of Clusters")
plt.xlabel("Number of Clusters")
plt.ylabel("WCSS")
plt.grid(True)

plt.tight_layout()
plt.savefig("Elbow Method.png", dpi=300)
plt.show()

# ----------------------------------------------------------
# 7. K-MEANS CLUSTERING
# ----------------------------------------------------------

kmeans = KMeans(
    n_clusters=4,
    random_state=42,
    n_init=10
)

rfm["Cluster"] = kmeans.fit_predict(rfm_scaled)

print("\nCustomer Data with Clusters")
print(rfm.head())

# ----------------------------------------------------------
# 8. CLUSTER PROFILE
# ----------------------------------------------------------

cluster_profile = rfm.groupby("Cluster")[[
    "Recency",
    "Frequency",
    "Monetary"
]].mean()

print("\nCluster Profile")
print(cluster_profile)

# ----------------------------------------------------------
# 9. RECENCY VS MONETARY
# ----------------------------------------------------------

plt.figure(figsize=(8, 6))

sns.scatterplot(
    data=rfm,
    x="Recency",
    y="Monetary",
    hue="Cluster",
    palette="Set2",
    s=80
)

plt.title("Customer Clusters - Recency vs Monetary")
plt.xlabel("Recency")
plt.ylabel("Monetary Value")
plt.tight_layout()

plt.savefig("Customer Clusters Recency Monetary.png", dpi=300)
plt.show()

# ----------------------------------------------------------
# 10. FREQUENCY VS MONETARY
# ----------------------------------------------------------

plt.figure(figsize=(8, 6))

sns.scatterplot(
    data=rfm,
    x="Frequency",
    y="Monetary",
    hue="Cluster",
    palette="Set1",
    s=80
)

plt.title("Customer Clusters - Frequency vs Monetary")
plt.xlabel("Purchase Frequency")
plt.ylabel("Monetary Value")
plt.tight_layout()

plt.savefig("Customer Clusters Frequency Monetary.png", dpi=300)
plt.show()

# ----------------------------------------------------------
# 11. CUSTOMERS PER CLUSTER
# ----------------------------------------------------------

plt.figure(figsize=(7, 5))

sns.countplot(
    x="Cluster",
    data=rfm,
    hue="Cluster",
    palette="viridis",
    legend=False
)

plt.title("Number of Customers per Cluster")
plt.xlabel("Cluster")
plt.ylabel("Number of Customers")
plt.tight_layout()

plt.savefig("Customers per Cluster.png", dpi=300)
plt.show()

# ----------------------------------------------------------
# 12. CLUSTER PROFILE VISUALIZATION
# ----------------------------------------------------------

cluster_profile.plot(
    kind="bar",
    figsize=(10, 6)
)

plt.title("Average RFM Values by Customer Cluster")
plt.xlabel("Cluster")
plt.ylabel("Average Value")
plt.xticks(rotation=0)
plt.legend(title="RFM Features")

plt.tight_layout()
plt.savefig("Cluster Profile.png", dpi=300)
plt.show()

# ----------------------------------------------------------
# 13. CUSTOMER COUNT
# ----------------------------------------------------------

cluster_counts = rfm["Cluster"].value_counts().sort_index()

print("\nNumber of Customers in Each Cluster")
print(cluster_counts)

# ----------------------------------------------------------
# 14. MARKETING RECOMMENDATIONS
# ----------------------------------------------------------

print("\n" + "=" * 60)
print("MARKETING RECOMMENDATIONS")
print("=" * 60)

print("""
Customer segmentation can help businesses develop targeted
marketing strategies for different customer groups.

1. High-value customers
   - Provide premium membership programs.
   - Offer exclusive discounts and early access to products.
   - Focus on customer retention.

2. Frequent customers
   - Introduce loyalty reward programs.
   - Provide referral rewards.
   - Encourage repeat purchases.

3. Recent but low-spending customers
   - Use cross-selling strategies.
   - Recommend related products.
   - Offer product bundles.

4. Inactive customers
   - Send personalized win-back campaigns.
   - Provide limited-time offers.
   - Use targeted email campaigns.
""")

# ----------------------------------------------------------
# 15. SAVE FINAL DATASET
# ----------------------------------------------------------

rfm.to_csv("customer_segments.csv")

print("\nCustomer segmentation completed successfully!")
print("Results saved to customer_segments.csv")