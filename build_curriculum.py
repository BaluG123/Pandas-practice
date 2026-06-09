import os
import json

def create_notebook(cells, filename):
    notebook = {
        "cells": cells,
        "metadata": {
            "kernelspec": {
                "display_name": "Python 3",
                "language": "python",
                "name": "python3"
            },
            "language_info": {
                "codemirror_mode": {
                    "name": "ipython",
                    "version": 3
                },
                "file_extension": ".py",
                "mimetype": "text/x-python",
                "name": "python",
                "nbconvert_exporter": "python",
                "pygments_lexer": "ipython3",
                "version": "3.8.0"
            }
        },
        "nbformat": 4,
        "nbformat_minor": 4
    }
    
    os.makedirs(os.path.dirname(filename), exist_ok=True)
    with open(filename, 'w') as f:
        json.dump(notebook, f, indent=1)

def md_cell(source):
    return {
        "cell_type": "markdown",
        "metadata": {},
        "source": [s + '\n' for s in source.split('\n')]
    }

def code_cell(source):
    return {
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": [s + '\n' for s in source.split('\n')]
    }

# ---------------------------------------------------------
# MODULE 1: PANDAS FUNDAMENTALS
# ---------------------------------------------------------
mod1_concepts = [
    md_cell("# Module 1: Pandas Fundamentals\n\nWelcome to Pandas! In this module, we will learn about the core building blocks of Pandas: `Series` and `DataFrame`."),
    md_cell("## 1. Importing Pandas\nBy convention, we import pandas as `pd`."),
    code_cell("import pandas as pd\nimport numpy as np"),
    md_cell("## 2. Pandas Series\nA Series is a 1D labeled array capable of holding any data type."),
    code_cell("s = pd.Series([10, 20, 30, 40], index=['a', 'b', 'c', 'd'])\nprint(s)"),
    md_cell("## 3. Pandas DataFrame\nA DataFrame is a 2D labeled data structure with columns of potentially different types."),
    code_cell("data = {'Name': ['Alice', 'Bob', 'Charlie'], 'Age': [25, 30, 35]}\ndf = pd.DataFrame(data)\ndf")
]

mod1_exercises = [
    md_cell("# Module 1 Exercises: Pandas Fundamentals\n\nSolve the following 15+ exercises to master Series and DataFrames."),
    md_cell("### Exercise 1: Import Pandas as `pd`"),
    code_cell("# Your code here"),
    md_cell("### Exercise 2: Create a Series from a Python list `[5, 10, 15, 20]`"),
    code_cell("# Your code here"),
    md_cell("### Exercise 3: Create a Series from a dictionary `{'A': 100, 'B': 200, 'C': 300}`"),
    code_cell("# Your code here"),
    md_cell("### Exercise 4: Create a DataFrame from a dictionary of lists (Name, Age, City)"),
    code_cell("# Your code here"),
    md_cell("### Exercise 5: Create a DataFrame from a list of dictionaries"),
    code_cell("# Your code here"),
    md_cell("### Exercise 6: Set a custom index for the DataFrame created in Ex 4"),
    code_cell("# Your code here"),
    md_cell("### Exercise 7: Check the shape of your DataFrame"),
    code_cell("# Your code here"),
    md_cell("### Exercise 8: View the first 2 rows of your DataFrame using `.head()`"),
    code_cell("# Your code here"),
    md_cell("### Exercise 9: View the last 2 rows of your DataFrame using `.tail()`"),
    code_cell("# Your code here"),
    md_cell("### Exercise 10: Print the column names of your DataFrame"),
    code_cell("# Your code here"),
    md_cell("### Exercise 11: Print the index of your DataFrame"),
    code_cell("# Your code here"),
    md_cell("### Exercise 12: Get the summary information of your DataFrame using `.info()`"),
    code_cell("# Your code here"),
    md_cell("### Exercise 13: Get statistical summary using `.describe()`"),
    code_cell("# Your code here"),
    md_cell("### Exercise 14: Extract a single column as a Series"),
    code_cell("# Your code here"),
    md_cell("### Exercise 15: Create an empty DataFrame"),
    code_cell("# Your code here")
]

mod1_solutions = [
    md_cell("# Module 1 Solutions"),
    code_cell("import pandas as pd\nimport numpy as np"),
    code_cell("# Ex 2\npd.Series([5, 10, 15, 20])"),
    code_cell("# Ex 3\npd.Series({'A': 100, 'B': 200, 'C': 300})"),
    code_cell("# Ex 4\ndata = {'Name':['A','B'], 'Age':[20,30], 'City':['NY','LA']}\ndf = pd.DataFrame(data)"),
    code_cell("# Ex 5\ndata2 = [{'A': 1, 'B': 2}, {'A': 5, 'B': 10, 'C': 20}]\ndf2 = pd.DataFrame(data2)"),
    code_cell("# Ex 6\ndf.index = ['idx1', 'idx2']"),
    code_cell("# Ex 7\ndf.shape"),
    code_cell("# Ex 8\ndf.head(2)"),
    code_cell("# Ex 9\ndf.tail(2)"),
    code_cell("# Ex 10\ndf.columns"),
    code_cell("# Ex 11\ndf.index"),
    code_cell("# Ex 12\ndf.info()"),
    code_cell("# Ex 13\ndf.describe()"),
    code_cell("# Ex 14\ndf['Name']"),
    code_cell("# Ex 15\npd.DataFrame()")
]

# Generate Mod 1
create_notebook(mod1_concepts, "Module_01_Pandas_Fundamentals/01_Concepts.ipynb")
create_notebook(mod1_exercises, "Module_01_Pandas_Fundamentals/02_Exercises.ipynb")
create_notebook(mod1_solutions, "Module_01_Pandas_Fundamentals/03_Solutions.ipynb")

# ---------------------------------------------------------
# MODULE 2: DATA INGESTION AND INSPECTION
# ---------------------------------------------------------
mod2_concepts = [
    md_cell("# Module 2: Data Ingestion and Inspection"),
    md_cell("## Reading Data\nPandas can read from many formats: CSV, Excel, JSON, SQL, Parquet."),
    code_cell("# df = pd.read_csv('assets/data/data.csv')\n# df = pd.read_excel('assets/data/data.xlsx')")
]
mod2_exercises = [
    md_cell("# Module 2 Exercises"),
    md_cell("### Exercise 1: Read `data.csv` from `assets/data/`"),
    code_cell("# Your code here"),
    md_cell("### Exercise 2: Read `data.json` from `assets/data/`"),
    code_cell("# Your code here"),
    md_cell("### Exercise 3: Read `data.xlsx` from `assets/data/`"),
    code_cell("# Your code here"),
    md_cell("### Exercise 4: Read `data.parquet` from `assets/data/`"),
    code_cell("# Your code here"),
    md_cell("### Exercise 5: Export a DataFrame to `test_output.csv` without the index"),
    code_cell("# Your code here"),
    md_cell("### Exercise 6: Export a DataFrame to JSON"),
    code_cell("# Your code here"),
    md_cell("### Exercise 7: Read a CSV but only load the first 10 rows (`nrows=10`)"),
    code_cell("# Your code here"),
    md_cell("### Exercise 8: Read a CSV and set a specific column as the index (`index_col`)"),
    code_cell("# Your code here"),
    md_cell("### Exercise 9: Read a CSV and specify column names (`names=...`)"),
    code_cell("# Your code here"),
    md_cell("### Exercise 10: Read a CSV and skip the first 5 rows (`skiprows=5`)"),
    code_cell("# Your code here"),
    md_cell("### Exercise 11: Check the memory usage of a DataFrame (`.memory_usage(deep=True)`)"),
    code_cell("# Your code here"),
    md_cell("### Exercise 12: Find the number of unique values in a column (`.nunique()`)"),
    code_cell("# Your code here"),
    md_cell("### Exercise 13: Get the value counts of a categorical column (`.value_counts()`)"),
    code_cell("# Your code here"),
    md_cell("### Exercise 14: Sort a DataFrame by a specific column (`.sort_values()`)"),
    code_cell("# Your code here"),
    md_cell("### Exercise 15: Sort a DataFrame by index (`.sort_index()`)"),
    code_cell("# Your code here")
]
mod2_solutions = [
    md_cell("# Module 2 Solutions"),
    code_cell("import pandas as pd\n# Assuming df is created"),
    code_cell("# Ex 1\ndf = pd.read_csv('../assets/data/data.csv')"),
    code_cell("# Ex 5\ndf.to_csv('test_output.csv', index=False)")
]
create_notebook(mod2_concepts, "Module_02_Data_Ingestion/01_Concepts.ipynb")
create_notebook(mod2_exercises, "Module_02_Data_Ingestion/02_Exercises.ipynb")
create_notebook(mod2_solutions, "Module_02_Data_Ingestion/03_Solutions.ipynb")

print("Generated Module 1 and 2.")
