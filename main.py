import sqlite3
import pandas as pd

# 1. Database Connection
conn = sqlite3.connect('database.db')

# 2. Load Data from the 'Listings' table
# We will take a sample of 10,000 rows to keep the file size small for GitHub
df = pd.read_sql_query("SELECT * FROM Listings LIMIT 10000", conn)

# 3. Close Connection
conn.close()

# 4. Data Exploration
print("First 5 rows of the dataset:")
print(df.head())

print("\nDataset Information:")
print(df.info())

print("\nColumn Names:")
print(df.columns)

# 5. SAVE A SMALL VERSION FOR GITHUB
# This will create a small CSV file that you CAN upload to GitHub
df.to_csv('housing_sample.csv', index=False)
print("\nSuccess! A small sample has been saved as 'housing_sample.csv'")




# --- STEP 6: DATA CLEANING ---

# Check for missing values in each column
print("\nMissing values per column:")
print(df.isnull().sum())

# Drop columns that are completely empty or not useful (Example: links, IDs)
# Update 'column_name' with actual names from your df.columns output
cols_to_drop = ['id', 'url', 'image_url'] 
df_cleaned = df.drop(columns=[col for col in cols_to_drop if col in df.columns])

# Fill missing numeric values with the Mean (Average)
# Let's assume 'price' and 'size' are numeric
numeric_cols = df_cleaned.select_dtypes(include=['number']).columns
df_cleaned[numeric_cols] = df_cleaned[numeric_cols].fillna(df_cleaned[numeric_cols].mean())

# Remove duplicate rows
df_cleaned = df_cleaned.drop_duplicates()

print("\nData Cleaning Completed. New shape:", df_cleaned.shape)

# Save the CLEANED sample for GitHub
df_cleaned.to_csv('housing_cleaned.csv', index=False)
print("Cleaned data saved to 'housing_cleaned.csv'")