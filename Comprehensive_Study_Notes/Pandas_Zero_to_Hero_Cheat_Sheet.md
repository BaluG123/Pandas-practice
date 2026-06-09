# Pandas Zero to Hero: Comprehensive Notes

## 1. Fundamentals
- **Series**: 1D labeled array. `pd.Series([1, 2, 3], index=['a', 'b', 'c'])`
- **DataFrame**: 2D tabular data. `pd.DataFrame({'A': [1,2], 'B': [3,4]})`

## 2. Ingesting & Inspecting Data
- `df = pd.read_csv('file.csv')`
- `df.head(n)` / `df.tail(n)`: First/last n rows
- `df.info()`: Schema, null counts, datatypes
- `df.describe()`: Statistical summary
- `df.shape`: Tuple of (rows, columns)

## 3. Selecting & Filtering
- **Columns**: `df['col_name']` or `df[['col1', 'col2']]`
- **`loc` (Label-based)**: `df.loc[row_label, col_label]`
- **`iloc` (Index-based)**: `df.iloc[row_idx, col_idx]`
- **Filtering**: `df[df['Age'] > 30]`
- **Multiple Conditions**: `df[(df['Age'] > 30) & (df['City'] == 'NY')]`

## 4. Cleaning Data
- **Missing Values**:
  - `df.isna().sum()`: Count nulls
  - `df.dropna()`: Drop rows with nulls
  - `df.fillna(value)`: Fill nulls with value
- **Duplicates**:
  - `df.duplicated()`
  - `df.drop_duplicates()`

## 5. Aggregation & GroupBy
- `df['col'].mean()` / `.sum()` / `.max()`
- `df.groupby('category_col')['numeric_col'].mean()`
- `df.pivot_table(values='Sales', index='Region', columns='Year', aggfunc='sum')`

## 6. Combining Data
- `pd.concat([df1, df2], axis=0)`: Stack vertically
- `pd.concat([df1, df2], axis=1)`: Stack horizontally
- `pd.merge(df1, df2, on='Key_Column', how='inner')`: SQL-like joins (inner, outer, left, right)

## 7. Time Series
- Convert to datetime: `df['Date'] = pd.to_datetime(df['Date'])`
- Set as index: `df.set_index('Date', inplace=True)`
- Resampling (e.g., Monthly avg): `df.resample('M').mean()`
- Rolling Window (e.g., 7-day moving avg): `df['Col'].rolling(window=7).mean()`

> **Tip to generate a PDF:** Open this Markdown file in VSCode, right-click, and select "Markdown PDF: Export (pdf)" if you have the extension installed, or simply use `Ctrl/Cmd + P` to print via browser.
