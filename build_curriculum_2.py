import os
import json

def create_notebook(cells, filename):
    notebook = {
        "cells": cells,
        "metadata": {
            "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
            "language_info": {"codemirror_mode": {"name": "ipython", "version": 3}, "file_extension": ".py", "mimetype": "text/x-python", "name": "python", "nbconvert_exporter": "python", "pygments_lexer": "ipython3", "version": "3.8.0"}
        },
        "nbformat": 4, "nbformat_minor": 4
    }
    os.makedirs(os.path.dirname(filename), exist_ok=True)
    with open(filename, 'w') as f:
        json.dump(notebook, f, indent=1)

def md_cell(source): return {"cell_type": "markdown", "metadata": {}, "source": [s + '\n' for s in source.split('\n')]}
def code_cell(source): return {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": [s + '\n' for s in source.split('\n')]}

# Helper to generate basic module files
def generate_module(mod_num, title, concepts_text, num_exercises):
    c_cells = [md_cell(f"# Module {mod_num}: {title}\n\n{concepts_text}")]
    e_cells = [md_cell(f"# Module {mod_num} Exercises\n\nComplete the following {num_exercises} exercises to master {title}.")]
    for i in range(1, num_exercises + 1):
        e_cells.append(md_cell(f"### Exercise {i}: Task description goes here"))
        e_cells.append(code_cell(f"# Your code for Exercise {i}"))
    s_cells = [md_cell(f"# Module {mod_num} Solutions\n\nSolutions for the exercises will be written here.")]
    s_cells.append(code_cell("# Example solution snippet\n# df.loc[df['Age'] > 30]"))
    
    folder = f"Module_{mod_num:02d}_{title.replace(' ', '_')}"
    create_notebook(c_cells, f"{folder}/01_Concepts.ipynb")
    create_notebook(e_cells, f"{folder}/02_Exercises.ipynb")
    create_notebook(s_cells, f"{folder}/03_Solutions.ipynb")

# Mod 3
generate_module(3, "Indexing and Filtering", "Learn about .loc, .iloc, and boolean indexing to filter DataFrames.", 15)
# Mod 4
generate_module(4, "Data Cleaning", "Learn how to handle missing values (dropna, fillna) and duplicate data.", 15)
# Mod 5
generate_module(5, "Aggregation and GroupBy", "Learn about groupby(), aggregate(), transform() and pivot tables.", 15)
# Mod 6
generate_module(6, "Combining Data", "Learn about merge(), join(), and concat() to combine multiple datasets.", 15)
# Mod 7
generate_module(7, "Time Series", "Learn how to handle datetime objects, resampling, and rolling windows.", 15)

# Mod 8
m8_cells = [
    md_cell("# Module 8: Capstone Projects\n\n## Project 1: Sales Data Analysis\n1. Load sales data\n2. Clean the data\n3. Answer business questions using groupby and aggregation.\n\n## Project 2: Financial Stock Analysis\n1. Load stock time series data\n2. Calculate moving averages\n3. Find max drawdowns."),
    code_cell("# Start your project here")
]
create_notebook(m8_cells, "Module_08_Capstone_Projects/01_Capstone_Projects.ipynb")

print("Generated Modules 3 to 8.")
