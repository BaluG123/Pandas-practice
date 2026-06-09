import pandas as pd

data = {
    'Product': ['Apple', 'Banana', 'Cherry'],
    'Price':   [1.20, 0.50, 3.00],
    'Stock':   [100, 200, 50]
}

df = pd.DataFrame(data)
print(df)
print("\nAverage price:", df['Price'].mean())