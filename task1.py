import pandas as pd

# Load your dataset
df = pd.read_csv('your_data.csv')

# View the first few rows to understand the structure
print(df.head())

# Calculate the average of a selected column
average_value = df['Column_Name'].mean()
print(f"The average value of the column is: {average_value}")

# Quick summary statistics
print(df.describe())


import matplotlib.pyplot as plt

# 1. Bar Chart: Great for comparing categories
df['Category_Column'].value_counts().plot(kind='bar')
plt.title('Category Distribution')
plt.show()

# 2. Scatter Plot: Best for finding relationships between two variables
plt.scatter(df['Variable_X'], df['Variable_Y'])
plt.title('Relationship between X and Y')
plt.xlabel('Variable X')
plt.ylabel('Variable Y')
plt.show()

# 3. Heatmap: Ideal for visualizing correlation matrices
# Use the corr() method to get correlations, then plot
correlation_matrix = df.corr()
plt.imshow(correlation_matrix, cmap='coolwarm', interpolation='none')
plt.colorbar()
plt.xticks(range(len(correlation_matrix)), correlation_matrix.columns)
plt.yticks(range(len(correlation_matrix)), correlation_matrix.columns)
plt.title('Correlation Heatmap')
plt.show()