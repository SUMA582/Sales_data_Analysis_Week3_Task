import pandas as pd

# Step 1: Load dataset
df = pd.read_csv("sales_data.csv")

# Step 2: Display first 5 rows
print("First 5 rows:")
print(df.head())

# Step 3: Dataset information
print("\nDataset Info:")
print(df.info())

# Step 4: Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Step 5: Handle missing values
df.fillna(0, inplace=True)

# Step 6: Basic statistics
print("\nBasic Statistics:")
print(df.describe())

# Step 7: Total sales
total_sales = df['Total_Sales'].sum()
print(f"\nTotal Sales: {total_sales:.2f}")

# Step 8: Best-selling product
best_product = df.groupby('Product')['Total_Sales'].sum().idxmax()
print(f"Best Selling Product: {best_product}")

# Step 9: Average sales
average_sales = df['Total_Sales'].mean()
print(f"Average Sales: {average_sales:.2f}")

print("\nAnalysis Completed Successfully!")
