import pandas as pd

# Read CSV file
df = pd.read_csv('your_data.csv')

# View DataFrame
df.head()              # View the first few rows
df.info()              # Get a summary of the DataFrame
df.describe()          # Get descriptive statistics for numerical columns

# Handling missing values
df.isnull().sum()      # Check for missing values
df.fillna(value=0, inplace=True)   # Fill missing values with a specific value
df.dropna(inplace=True)            # Drop rows or columns with missing values

# Filtering data
filtered_df = df[df['column_name'] > 10]

# Selecting specific columns
selected_columns = df[['col1', 'col2']]

# Example: Pivoting data
pivot_table = df.pivot_table(index='Category', columns='Year', values='Sales')

# Merging two DataFrames
# If you have two separate DataFrames you want to merge, replace the
# following definitions of df1 and df2 with the actual DataFrames.
if 'common_column' not in df.columns:
	raise KeyError("Column 'common_column' not found in the DataFrame."
				   " Update the column name or add the column to the CSV.")

# For now we'll create two DataFrame views (or copies) to demonstrate merging.
df1 = df.copy()
df2 = df.copy()

merged_df = pd.merge(df1, df2, on='common_column', how='inner', suffixes=("_left", "_right"))

print('\nMerged DataFrame (first 5 rows):')
print(merged_df.head())