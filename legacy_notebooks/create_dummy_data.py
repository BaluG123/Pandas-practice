import pandas as pd
import sqlite3

df = pd.DataFrame({'Name': ['Alice', 'Bob', 'Charlie'], 'Age': [25, 30, 35], 'City': ['New York', 'Los Angeles', 'Chicago']})

# Create SQLite
conn = sqlite3.connect('data.db')
df.to_sql('users', conn, if_exists='replace', index=False)
conn.close()

# Create Pickle
df.to_pickle('data.pkl')

try:
    df.to_excel('data.xlsx', index=False)
except Exception as e:
    print(f"Excel failed: {e}")

try:
    df.to_parquet('data.parquet', index=False)
except Exception as e:
    print(f"Parquet failed: {e}")

print("Files created successfully.")
