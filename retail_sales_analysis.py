import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

print("Retail Sales Analysis Project Started!")
# Load the dataset

df = pd.read_csv(
    os.path.join(os.path.dirname(__file__), "SampleSuperstore.csv")
)
# Display first 5 rows

print(df.head())
print("Dataset Shape:", df.shape)
print("Total Rows:", df.shape[0])
print("Total Columns:", df.shape[1])
print("Column Names:")
print(df.columns.tolist())
# Check Missing Values

print("\nMissing Values in Each Column:")
print(df.isnull().sum())

print("\nTotal Missing Values:")
print(df.isnull().sum().sum())
# Check Duplicate Records

print("\nDuplicate Records:")
print(df.duplicated().sum())
# Remove Duplicate Records

df = df.drop_duplicates()

print("\nAfter Removing Duplicates:")
print("Total Rows:", df.shape[0])
print("Total Columns:", df.shape[1])

print("Remaining Duplicates:", df.duplicated().sum())
# Final Data Quality Check

print("\nFinal Dataset Quality Check:")
print("Missing Values:", df.isnull().sum().sum())
print("Duplicate Records:", df.duplicated().sum())
print("Final Dataset Shape:", df.shape)
# Descriptive Statistics

print("\nDescriptive Statistics:")
print(df.describe())
# Numerical Columns Analysis

numeric_columns = ['Sales', 'Quantity', 'Discount', 'Profit']

print("\nNumerical Columns Summary:")
print(df[numeric_columns].describe())
# Region-wise Sales and Profit Analysis

region_analysis = df.groupby('Region')[['Sales', 'Profit']].sum()

print("\nRegion-wise Sales and Profit:")
print(region_analysis)
# Category-wise Sales and Profit Analysis

category_analysis = df.groupby('Category')[['Sales', 'Profit']].sum()

print("\nCategory-wise Sales and Profit:")
print(category_analysis)
# Sub-Category-wise Sales and Profit Analysis

subcategory_analysis = df.groupby('Sub-Category')[['Sales', 'Profit']].sum()

print("\nSub-Category-wise Sales and Profit:")
print(subcategory_analysis)
# Top 5 Profitable Sub-Categories

top_5_profit = subcategory_analysis.sort_values(
    by='Profit', ascending=False
).head(5)

print("\nTop 5 Profitable Sub-Categories:")
print(top_5_profit)
# Loss-Making Sub-Categories

loss_making = subcategory_analysis[
    subcategory_analysis['Profit'] < 0
]

print("\nLoss-Making Sub-Categories:")
print(loss_making)
# Segment-wise Sales and Profit Analysis

segment_analysis = df.groupby('Segment')[['Sales', 'Profit']].sum()

print("\nSegment-wise Sales and Profit:")
print(segment_analysis)
# Ship Mode-wise Sales and Profit Analysis

shipmode_analysis = df.groupby('Ship Mode')[['Sales', 'Profit']].sum()

print("\nShip Mode-wise Sales and Profit:")
print(shipmode_analysis)
# Discount-wise Profit Analysis

discount_analysis = df.groupby('Discount')['Profit'].agg(['sum', 'mean'])

print("\nDiscount-wise Profit Analysis:")
print(discount_analysis)
# Sales by Region - Bar Chart

region_analysis['Sales'].plot(
    kind='bar',
    figsize=(8, 5),
    title='Region-wise Sales Analysis'
)

plt.xlabel('Region')
plt.ylabel('Total Sales')
plt.tight_layout()
plt.show()
# Region-wise Profit - Bar Chart

region_analysis['Profit'].plot(
    kind='bar',
    figsize=(8, 5),
    title='Region-wise Profit Analysis'
)

plt.xlabel('Region')
plt.ylabel('Total Profit')
plt.tight_layout()
plt.show()
# Category-wise Sales - Bar Chart

category_analysis['Sales'].plot(
    kind='bar',
    figsize=(8, 5),
    title='Category-wise Sales Analysis'
)

plt.xlabel('Category')
plt.ylabel('Total Sales')
plt.tight_layout()
plt.show()
# Category-wise Profit - Bar Chart

category_analysis['Profit'].plot(
    kind='bar',
    figsize=(8, 5),
    title='Category-wise Profit Analysis'
)

plt.xlabel('Category')
plt.ylabel('Total Profit')
plt.tight_layout()
plt.show()
# Sub-Category-wise Sales Chart

subcategory_analysis['Sales'].sort_values(ascending=False).plot(
    kind='bar',
    figsize=(12, 6),
    title='Sub-Category-wise Sales Analysis'
)

plt.xlabel('Sub-Category')
plt.ylabel('Total Sales')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
# Sub-Category-wise Profit Chart

subcategory_analysis['Profit'].sort_values(ascending=False).plot(
    kind='bar',
    figsize=(12, 6),
    title='Sub-Category-wise Profit Analysis'
)

plt.xlabel('Sub-Category')
plt.ylabel('Total Profit')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
# Final Python Analysis Summary

print("\n========== FINAL PROJECT SUMMARY ==========")

print("Total Records:", len(df))
print("Total Columns:", len(df.columns))
print("Total Sales:", round(df['Sales'].sum(), 2))
print("Total Profit:", round(df['Profit'].sum(), 2))
print("Total Quantity:", df['Quantity'].sum())

print("\nTop Performing Region:")
print(region_analysis['Sales'].idxmax())

print("\nTop Performing Category:")
print(category_analysis['Profit'].idxmax())

print("\nMost Profitable Sub-Category:")
print(subcategory_analysis['Profit'].idxmax())

print("\nHighest Loss Sub-Category:")
print(subcategory_analysis['Profit'].idxmin())

print("\n========== PYTHON ANALYSIS COMPLETED ==========")
# Save Cleaned Dataset for Power BI
output_path = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "SampleSuperstore_Cleaned.csv"
)

df.to_csv(output_path, index=False)
print("Cleaned dataset saved successfully!")