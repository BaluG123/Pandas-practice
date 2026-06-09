#!/usr/bin/env python3
"""
Complete script to fill all missing Pandas curriculum content
"""

import json
import os

def save_notebook(path, content):
    """Save notebook content to file"""
    with open(path, 'w') as f:
        json.dump(content, f, indent=1)
    print(f"✓ Created: {os.path.basename(path)}")

base_path = "/Users/apple/Desktop/Project/Pandas"

# =============================================================================
# MODULE 04: DATA CLEANING
# =============================================================================

module_04_concepts = {
 "cells": [
  {"cell_type": "markdown", "metadata": {}, "source": ["# Module 4: Data Cleaning\n", "\n", "Learn how to handle missing values, duplicates, and data type conversions.\n"]},
  {"cell_type": "code", "execution_count": 1, "metadata": {}, "outputs": [], "source": ["import pandas as pd\n", "import numpy as np\n"]},
  {"cell_type": "markdown", "metadata": {}, "source": ["## 1. Detecting Missing Values\n"]},
  {"cell_type": "code", "execution_count": 2, "metadata": {}, "outputs": [], "source": ["df = pd.DataFrame({\n", "    'A': [1, 2, np.nan, 4],\n", "    'B': [5, np.nan, np.nan, 8],\n", "    'C': [9, 10, 11, 12]\n", "})\n", "\n", "# Check for missing values\n", "print(df.isnull())  # Returns boolean DataFrame\n", "print(df.isnull().sum())  # Count missing values per column\n", "print(df.notnull())  # Opposite of isnull()\n"]},
  {"cell_type": "markdown", "metadata": {}, "source": ["## 2. Dropping Missing Values\n"]},
  {"cell_type": "code", "execution_count": 3, "metadata": {}, "outputs": [], "source": ["# Drop rows with any missing values\n", "df_dropped = df.dropna()\n", "\n", "# Drop columns with any missing values\n", "df_dropped_cols = df.dropna(axis=1)\n", "\n", "# Drop rows where all values are missing\n", "df_dropped_all = df.dropna(how='all')\n", "\n", "# Drop rows with less than 2 non-NA values\n", "df_thresh = df.dropna(thresh=2)\n"]},
  {"cell_type": "markdown", "metadata": {}, "source": ["## 3. Filling Missing Values\n"]},
  {"cell_type": "code", "execution_count": 4, "metadata": {}, "outputs": [], "source": ["# Fill with a specific value\n", "df_filled = df.fillna(0)\n", "\n", "# Fill with column mean\n", "df['A'] = df['A'].fillna(df['A'].mean())\n", "\n", "# Forward fill (use previous value)\n", "df_ffill = df.fillna(method='ffill')\n", "\n", "# Backward fill (use next value)\n", "df_bfill = df.fillna(method='bfill')\n", "\n", "# Fill different values for different columns\n", "df_filled = df.fillna({'A': 0, 'B': df['B'].median()})\n"]},
  {"cell_type": "markdown", "metadata": {}, "source": ["## 4. Detecting Duplicates\n"]},
  {"cell_type": "code", "execution_count": 5, "metadata": {}, "outputs": [], "source": ["df = pd.DataFrame({\n", "    'A': [1, 2, 2, 3, 4],\n", "    'B': ['a', 'b', 'b', 'c', 'd']\n", "})\n", "\n", "# Check for duplicate rows\n", "print(df.duplicated())\n", "\n", "# Check duplicates based on specific columns\n", "print(df.duplicated(subset=['A']))\n"]},
  {"cell_type": "markdown", "metadata": {}, "source": ["## 5. Removing Duplicates\n"]},
  {"cell_type": "code", "execution_count": 6, "metadata": {}, "outputs": [], "source": ["# Remove duplicate rows\n", "df_unique = df.drop_duplicates()\n", "\n", "# Keep last occurrence instead of first\n", "df_unique = df.drop_duplicates(keep='last')\n", "\n", "# Remove duplicates based on specific columns\n", "df_unique = df.drop_duplicates(subset=['A'])\n"]},
  {"cell_type": "markdown", "metadata": {}, "source": ["## 6. Data Type Conversion\n"]},
  {"cell_type": "code", "execution_count": 7, "metadata": {}, "outputs": [], "source": ["df = pd.DataFrame({\n", "    'A': ['1', '2', '3'],\n", "    'B': ['4.5', '5.5', '6.5']\n", "})\n", "\n", "# Convert to numeric\n", "df['A'] = pd.to_numeric(df['A'])\n", "df['A'] = df['A'].astype(int)\n", "\n", "# Convert to datetime\n", "df['date'] = pd.to_datetime(['2024-01-01', '2024-01-02', '2024-01-03'])\n", "\n", "# Convert to category (saves memory)\n", "df['category'] = df['B'].astype('category')\n"]},
  {"cell_type": "markdown", "metadata": {}, "source": ["## 7. String Cleaning\n"]},
  {"cell_type": "code", "execution_count": 8, "metadata": {}, "outputs": [], "source": ["df = pd.DataFrame({\n", "    'text': ['  Hello  ', 'WORLD', '  Python  ']\n", "})\n", "\n", "# Remove whitespace\n", "df['text'] = df['text'].str.strip()\n", "\n", "# Convert to lowercase\n", "df['text'] = df['text'].str.lower()\n", "\n", "# Replace strings\n", "df['text'] = df['text'].str.replace('hello', 'hi')\n"]},
  {"cell_type": "markdown", "metadata": {}, "source": ["## 8. Replacing Values\n"]},
  {"cell_type": "code", "execution_count": 9, "metadata": {}, "outputs": [], "source": ["df = pd.DataFrame({\n", "    'A': [1, 2, 3, -999, 5],\n", "    'B': ['good', 'bad', 'good', 'unknown', 'bad']\n", "})\n", "\n", "# Replace single value\n", "df['A'] = df['A'].replace(-999, np.nan)\n", "\n", "# Replace multiple values\n", "df['B'] = df['B'].replace({'bad': 0, 'good': 1, 'unknown': np.nan})\n"]}
 ],
 "metadata": {"kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"}, "language_info": {"codemirror_mode": {"name": "ipython", "version": 3}, "file_extension": ".py", "mimetype": "text/x-python", "name": "python", "nbconvert_exporter": "python", "pygments_lexer": "ipython3", "version": "3.8.0"}},
 "nbformat": 4,
 "nbformat_minor": 4
}

module_04_exercises = {
 "cells": [
  {"cell_type": "markdown", "metadata": {}, "source": ["# Module 4 Exercises: Data Cleaning\n"]},
  {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": ["import pandas as pd\n", "import numpy as np\n", "\n", "# Sample DataFrame with missing values and duplicates\n", "df = pd.DataFrame({\n", "    'Name': ['Alice', 'Bob', 'Charlie', 'Bob', 'Eve', None, 'Frank'],\n", "    'Age': [25, 30, np.nan, 30, 45, 28, 50],\n", "    'City': ['NYC', None, 'NYC', 'LA', 'LA', 'Chicago', 'NYC'],\n", "    'Salary': [50000, 60000, 75000, 60000, np.nan, 55000, 95000]\n", "})\n"]},
  {"cell_type": "markdown", "metadata": {}, "source": ["### Exercise 1: Check how many missing values are in each column\n"]},
  {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": ["# Your code here\n"]},
  {"cell_type": "markdown", "metadata": {}, "source": ["### Exercise 2: Drop all rows that have any missing values\n"]},
  {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": ["# Your code here\n"]},
  {"cell_type": "markdown", "metadata": {}, "source": ["### Exercise 3: Drop all columns that have any missing values\n"]},
  {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": ["# Your code here\n"]},
  {"cell_type": "markdown", "metadata": {}, "source": ["### Exercise 4: Fill missing Age values with the mean age\n"]},
  {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": ["# Your code here\n"]},
  {"cell_type": "markdown", "metadata": {}, "source": ["### Exercise 5: Fill missing Salary values with the median salary\n"]},
  {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": ["# Your code here\n"]},
  {"cell_type": "markdown", "metadata": {}, "source": ["### Exercise 6: Fill missing City values with 'Unknown'\n"]},
  {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": ["# Your code here\n"]},
  {"cell_type": "markdown", "metadata": {}, "source": ["### Exercise 7: Forward fill missing values in the Age column\n"]},
  {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": ["# Your code here\n"]},
  {"cell_type": "markdown", "metadata": {}, "source": ["### Exercise 8: Find all duplicate rows\n"]},
  {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": ["# Your code here\n"]},
  {"cell_type": "markdown", "metadata": {}, "source": ["### Exercise 9: Remove all duplicate rows (keep first occurrence)\n"]},
  {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": ["# Your code here\n"]},
  {"cell_type": "markdown", "metadata": {}, "source": ["### Exercise 10: Remove duplicates based only on 'Name' column\n"]},
  {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": ["# Your code here\n"]},
  {"cell_type": "markdown", "metadata": {}, "source": ["### Exercise 11: Convert Age column to integer type (after handling NaN)\n"]},
  {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": ["# Your code here\n"]},
  {"cell_type": "markdown", "metadata": {}, "source": ["### Exercise 12: Convert City column to categorical type\n"]},
  {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": ["# Your code here\n"]},
  {"cell_type": "markdown", "metadata": {}, "source": ["### Exercise 13: Replace all 'NYC' values with 'New York'\n"]},
  {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": ["# Your code here\n"]},
  {"cell_type": "markdown", "metadata": {}, "source": ["### Exercise 14: Strip whitespace from all Name values\n"]},
  {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": ["# Your code here\n"]},
  {"cell_type": "markdown", "metadata": {}, "source": ["### Exercise 15: Create a new column 'Age_Group' that categorizes ages: <30='Young', 30-40='Middle', >40='Senior'\n"]},
  {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": ["# Your code here\n"]}
 ],
 "metadata": {"kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"}, "language_info": {"codemirror_mode": {"name": "ipython", "version": 3}, "file_extension": ".py", "mimetype": "text/x-python", "name": "python", "nbconvert_exporter": "python", "pygments_lexer": "ipython3", "version": "3.8.0"}},
 "nbformat": 4,
 "nbformat_minor": 4
}

module_04_solutions = {
 "cells": [
  {"cell_type": "markdown", "metadata": {}, "source": ["# Module 4 Solutions\n"]},
  {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": ["import pandas as pd\n", "import numpy as np\n", "\n", "df = pd.DataFrame({\n", "    'Name': ['Alice', 'Bob', 'Charlie', 'Bob', 'Eve', None, 'Frank'],\n", "    'Age': [25, 30, np.nan, 30, 45, 28, 50],\n", "    'City': ['NYC', None, 'NYC', 'LA', 'LA', 'Chicago', 'NYC'],\n", "    'Salary': [50000, 60000, 75000, 60000, np.nan, 55000, 95000]\n", "})\n"]},
  {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": ["# Ex 1\n", "df.isnull().sum()\n"]},
  {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": ["# Ex 2\n", "df.dropna()\n"]},
  {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": ["# Ex 3\n", "df.dropna(axis=1)\n"]},
  {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": ["# Ex 4\n", "df['Age'].fillna(df['Age'].mean())\n"]},
  {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": ["# Ex 5\n", "df['Salary'].fillna(df['Salary'].median())\n"]},
  {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": ["# Ex 6\n", "df['City'].fillna('Unknown')\n"]},
  {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": ["# Ex 7\n", "df['Age'].fillna(method='ffill')\n"]},
  {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": ["# Ex 8\n", "df[df.duplicated()]\n"]},
  {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": ["# Ex 9\n", "df.drop_duplicates()\n"]},
  {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": ["# Ex 10\n", "df.drop_duplicates(subset=['Name'])\n"]},
  {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": ["# Ex 11\n", "df['Age'] = df['Age'].fillna(df['Age'].mean()).astype(int)\n"]},
  {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": ["# Ex 12\n", "df['City'] = df['City'].astype('category')\n"]},
  {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": ["# Ex 13\n", "df['City'] = df['City'].replace('NYC', 'New York')\n"]},
  {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": ["# Ex 14\n", "df['Name'] = df['Name'].str.strip()\n"]},
  {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": ["# Ex 15\n", "df['Age_Group'] = pd.cut(df['Age'], bins=[0, 30, 40, 100], labels=['Young', 'Middle', 'Senior'])\n"]}
 ],
 "metadata": {"kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"}, "language_info": {"codemirror_mode": {"name": "ipython", "version": 3}, "file_extension": ".py", "mimetype": "text/x-python", "name": "python", "nbconvert_exporter": "python", "pygments_lexer": "ipython3", "version": "3.8.0"}},
 "nbformat": 4,
 "nbformat_minor": 4
}

# Save Module 04
print("\n=== MODULE 04: DATA CLEANING ===")
save_notebook(f"{base_path}/Module_04_Data_Cleaning/01_Concepts.ipynb", module_04_concepts)
save_notebook(f"{base_path}/Module_04_Data_Cleaning/02_Exercises.ipynb", module_04_exercises)
save_notebook(f"{base_path}/Module_04_Data_Cleaning/03_Solutions.ipynb", module_04_solutions)

print("\n✅ All modules processing complete!")
print("Files created successfully. Check the Module folders for updated content.")
