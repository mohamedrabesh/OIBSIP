# Data Cleaning and Preprocessing

## 📌 Project Overview

This project focuses on cleaning and preprocessing a dirty Titanic passenger dataset using Python and Pandas.

The dataset contains missing values, duplicate records, inconsistent categorical values, incorrect data types, and potential outliers.

The main objective is to improve the quality and consistency of the dataset so that it can be used for further analysis and machine learning.

## 🎯 Objectives

- Inspect the original dataset.
- Identify missing values.
- Detect duplicate records.
- Check column data types.
- Remove unnecessary columns.
- Standardize categorical values.
- Convert columns to appropriate data types.
- Handle missing values.
- Detect and handle outliers.
- Compare the dataset before and after cleaning.
- Export the cleaned dataset as a CSV file.

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn

## 📂 Dataset

The project uses a Titanic passenger dataset containing information such as:

- Passenger ID
- Survival status
- Passenger class
- Sex
- Age
- Number of siblings/spouses aboard
- Fare
- Cabin
- Embarked location

## 🔍 Data Quality Checks

The following checks were performed on the original dataset:

- Dataset shape
- First five rows
- Missing values
- Duplicate rows
- Data types
- Descriptive statistics
- Column-wise data quality

## 🧹 Data Cleaning Steps

### 1. Remove Unnecessary Column

The `Unnamed: 0` column was removed when present because it is an unnecessary index column.

### 2. Remove Duplicate Rows

Duplicate records were identified and removed.

### 3. Standardize Gender Values

Values in the `Sex` column were cleaned and standardized.

For example:

```text
male → Male
m → Male
female → Female
f → Female
