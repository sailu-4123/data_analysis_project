# data_analysis.py

import pandas as pd
import matplotlib.pyplot as plt

# STEP 1: Load Dataset
try:
    df = pd.read_csv("employee.csv")   # Make sure your CSV file name is data.csv
    print("Dataset Loaded Successfully!\n")
except FileNotFoundError:
    print("Error: CSV file not found!")
    exit()

# STEP 2: Display Basic Info
print("----- First 5 Rows -----")
print(df.head())

print("\n----- Dataset Info -----")
print(df.info())

print("\n----- Missing Values -----")
print(df.isnull().sum())

# STEP 3: Data Cleaning
# Remove duplicate rows
df.drop_duplicates(inplace=True)

# Fill missing values (example)
df.fillna(method='ffill', inplace=True)

print("\nData cleaned successfully!\n")

# STEP 4: Filtering Example
# Example: Filter rows where salary > 50000 (if column exists)
if "Salary" in df.columns:
    high_salary = df[df["Salary"] > 50000]
    print("Employees with Salary > 50000:")
    print(high_salary)

# STEP 5: Grouping Example
# Example: Group by Department and get average salary
if "Department" in df.columns and "Salary" in df.columns:
    dept_summary = df.groupby("Department")["Salary"].mean()
    print("\nAverage Salary by Department:")
    print(dept_summary)

# STEP 6: Summary Statistics
print("\n----- Summary Statistics -----")
print(df.describe())

# STEP 7: Visualization (Optional Graph)
try:
    if "Department" in df.columns and "Salary" in df.columns:
        df.groupby("Department")["Salary"].mean().plot(kind='bar')
        plt.title("Average Salary by Department")
        plt.xlabel("Department")
        plt.ylabel("Salary")
        plt.show()
except:
    print("Graph could not be generated")

print("\nAnalysis Completed Successfully!")