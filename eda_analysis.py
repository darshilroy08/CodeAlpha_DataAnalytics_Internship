import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Dataset Load Karein
df = pd.read_csv('scraped_books_data.csv')

print("--- 1. DATASET OVERVIEW ---")
print(f"Total Rows & Columns: {df.shape}")
print("\nData Types & Null Values:")
print(df.info())
print("\nMissing Values Count:")
print(df.isnull().sum())

# 2. Data Cleaning (Price se '£' hatakar number banayein aur Rating ko number mein convert karein)
df['Price_Numeric'] = df['Price'].str.replace('£', '').astype(float)

rating_map = {'One': 1, 'Two': 2, 'Three': 3, 'Four': 4, 'Five': 5}
df['Rating_Numeric'] = df['Rating'].map(rating_map)

print("\n--- 2. STATISTICAL SUMMARY ---")
print(df[['Price_Numeric', 'Rating_Numeric']].describe())

# 3. Key Insights (Questions & Answers)
print("\n--- 3. KEY INSIGHTS ---")
print(f"Average Book Price: £{df['Price_Numeric'].mean():.2f}")
print(f"Most Expensive Book: {df.loc[df['Price_Numeric'].idxmax(), 'Title']} (£{df['Price_Numeric'].max()})")
print(f"Cheapest Book: {df.loc[df['Price_Numeric'].idxmin(), 'Title']} (£{df['Price_Numeric'].min()})")
print("\nBooks Count by Rating:")
print(df['Rating'].value_counts())

# 4. Visualizations (Charts save honge)
plt.figure(figsize=(12, 5))

# Chart 1: Price Distribution
plt.subplot(1, 2, 1)
sns.histplot(df['Price_Numeric'], bins=10, kde=True, color='skyblue')
plt.title('Distribution of Book Prices (£)')
plt.xlabel('Price (£)')
plt.ylabel('Number of Books')

# Chart 2: Book Count by Rating
plt.subplot(1, 2, 2)
sns.countplot(x='Rating', data=df, order=['One', 'Two', 'Three', 'Four', 'Five'], palette='viridis')
plt.title('Number of Books by Star Rating')
plt.xlabel('Star Rating')
plt.ylabel('Count')

plt.tight_layout()
plt.savefig('eda_visualizations.png')
print("\nCharts saved as 'eda_visualizations.png'!")
plt.show()
