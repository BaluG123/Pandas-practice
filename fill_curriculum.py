#!/usr/bin/env python3
"""
Script to fill in missing content for Pandas curriculum
"""

import json
import os

def save_notebook(path, content):
    """Save notebook content to file"""
    with open(path, 'w') as f:
        json.dump(content, f, indent=1)
    print(f"Created: {path}")

# Module 03 - Exercises
module_03_exercises = {
 "cells": [
  {"cell_type": "markdown", "metadata": {}, "source": ["# Module 3 Exercises: Indexing and Filtering\n"]},
  {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": ["import pandas as pd\nimport numpy as np\n\n# Sample DataFrame\ndf = pd.DataFrame({\n    'Name': ['Alice', 'Bob', 'Charlie', 'David', 'Eve', 'Frank', 'Grace', 'Henry'],\n    'Age': [25, 30, 35, 40, 45, 50, 28, 33],\n    'City': ['NYC', 'LA', 'NYC', 'Chicago', 'LA', 'NYC', 'Chicago', 'LA'],\n    'Salary': [50000, 60000, 75000, 80000, 90000, 95000, 55000, 65000],\n    'Department': ['IT', 'HR', 'IT', 'Finance', 'HR', 'IT', 'Finance', 'IT']\n})\n"]},
  {"cell_type": "markdown", "metadata": {}, "source": ["### Exercise 1: Select row at index 0 using .loc\n"]},
  {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": ["# Your code here\n"]},
  {"cell_type": "markdown", "metadata": {}, "source": ["### Exercise 2: Select rows 1-3 using .loc\n"]},
  {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": ["# Your code here\n"]},
  {"cell_type": "markdown", "metadata": {}, "source": ["### Exercise 3: Select 'Name' and 'Salary' columns for rows 0-2 using .loc\n"]},
  {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": ["# Your code here\n"]},
  {"cell_type": "markdown", "metadata": {}, "source": ["### Exercise 4: Select first row using .iloc\n"]},
  {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": ["# Your code here\n"]},
  {"cell_type": "markdown", "metadata": {}, "source": ["### Exercise 5: Select first 3 rows and first 2 columns using .iloc\n"]},
  {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": ["# Your code here\n"]},
  {"cell_type": "markdown", "metadata": {}, "source": ["### Exercise 6: Filter rows where Age > 35\n"]},
  {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": ["# Your code here\n"]},
  {"cell_type": "markdown", "metadata": {}, "source": ["### Exercise 7: Filter rows where City is 'NYC'\n"]},
  {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": ["# Your code here\n"]},
  {"cell_type": "markdown", "metadata": {}, "source": ["### Exercise 8: Filter rows where Age > 30 AND City is 'NYC'\n"]},
  {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": ["# Your code here\n"]},
  {"cell_type": "markdown", "metadata": {}, "source": ["### Exercise 9: Filter rows where Age > 40 OR Salary > 85000\n"]},
  {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": ["# Your code here\n"]},
  {"cell_type": "markdown", "metadata": {}, "source": ["### Exercise 10: Filter rows where City is either 'NYC' or 'LA' using .isin()\n"]},
  {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": ["# Your code here\n"]},
  {"cell_type": "markdown", "metadata": {}, "source": ["### Exercise 11: Filter rows where Name contains the letter 'e' (case insensitive)\n"]},
  {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": ["# Your code here\n"]},
  {"cell_type": "markdown", "metadata": {}, "source": ["### Exercise 12: Set Age to 99 for the first row using .loc\n"]},
  {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": ["# Your code here\n"]},
  {"cell_type": "markdown", "metadata": {}, "source": ["### Exercise 13: Increase Salary by 10% for all IT department employees\n"]},
  {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": ["# Your code here\n"]},
  {"cell_type": "markdown", "metadata": {}, "source": ["### Exercise 14: Use query() to filter Age > 35\n"]},
  {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": ["# Your code here\n"]},
  {"cell_type": "markdown", "metadata": {}, "source": ["### Exercise 15: Use query() to filter employees from NYC with Salary > 70000\n"]},
  {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": ["# Your code here\n"]}
 ],
 "metadata": {"kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"}, "language_info": {"codemirror_mode": {"name": "ipython", "version": 3}, "file_extension": ".py", "mimetype": "text/x-python", "name": "python", "nbconvert_exporter": "python", "pygments_lexer": "ipython3", "version": "3.8.0"}},
 "nbformat": 4,
 "nbformat_minor": 4
}

# Module 03 - Solutions
module_03_solutions = {
 "cells": [
  {"cell_type": "markdown", "metadata": {}, "source": ["# Module 3 Solutions\n"]},
  {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": ["import pandas as pd\nimport numpy as np\n\ndf = pd.DataFrame({\n    'Name': ['Alice', 'Bob', 'Charlie', 'David', 'Eve', 'Frank', 'Grace', 'Henry'],\n    'Age': [25, 30, 35, 40, 45, 50, 28, 33],\n    'City': ['NYC', 'LA', 'NYC', 'Chicago', 'LA', 'NYC', 'Chicago', 'LA'],\n    'Salary': [50000, 60000, 75000, 80000, 90000, 95000, 55000, 65000],\n    'Department': ['IT', 'HR', 'IT', 'Finance', 'HR', 'IT', 'Finance', 'IT']\n})\n"]},
  {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": ["# Ex 1\ndf.loc[0]\n"]},
  {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": ["# Ex 2\ndf.loc[1:3]\n"]},
  {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": ["# Ex 3\ndf.loc[0:2, ['Name', 'Salary']]\n"]},
  {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": ["# Ex 4\ndf.iloc[0]\n"]},
  {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": ["# Ex 5\ndf.iloc[0:3, 0:2]\n"]},
  {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": ["# Ex 6\ndf[df['Age'] > 35]\n"]},
  {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": ["# Ex 7\ndf[df['City'] == 'NYC']\n"]},
  {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": ["# Ex 8\ndf[(df['Age'] > 30) & (df['City'] == 'NYC')]\n"]},
  {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": ["# Ex 9\ndf[(df['Age'] > 40) | (df['Salary'] > 85000)]\n"]},
  {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": ["# Ex 10\ndf[df['City'].isin(['NYC', 'LA'])]\n"]},
  {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": ["# Ex 11\ndf[df['Name'].str.contains('e', case=False)]\n"]},
  {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": ["# Ex 12\ndf.loc[0, 'Age'] = 99\n"]},
  {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": ["# Ex 13\ndf.loc[df['Department'] == 'IT', 'Salary'] = df.loc[df['Department'] == 'IT', 'Salary'] * 1.1\n"]},
  {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": ["# Ex 14\ndf.query('Age > 35')\n"]},
  {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": ["# Ex 15\ndf.query('City == \"NYC\" and Salary > 70000')\n"]}
 ],
 "metadata": {"kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"}, "language_info": {"codemirror_mode": {"name": "ipython", "version": 3}, "file_extension": ".py", "mimetype": "text/x-python", "name": "python", "nbconvert_exporter": "python", "pygments_lexer": "ipython3", "version": "3.8.0"}},
 "nbformat": 4,
 "nbformat_minor": 4
}

# Save Module 03
base_path = "/Users/apple/Desktop/Project/Pandas"
save_notebook(f"{base_path}/Module_03_Indexing_and_Filtering/02_Exercises.ipynb", module_03_exercises)
save_notebook(f"{base_path}/Module_03_Indexing_and_Filtering/03_Solutions.ipynb", module_03_solutions)

print("\n✓ Module 03 completed!")
