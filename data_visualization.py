import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Folder paths setup
script_dir = os.path.dirname(os.path.abspath(__file__))
csv_path = os.path.join(script_dir, 'scraped_books_data.csv')
dashboard_path = os.path.join(script_dir, 'books_dashboard.png')

# Dataset load aur clean karein
df = pd.read_csv(csv_path)
df['Price_Numeric'] = df['Price'].str.replace('£', '').astype(float)
rating_map = {'One': 1, 'Two': 2, 'Three': 3, 'Four': 4, 'Five': 5}
df['Rating_Num'] = df['Rating'].map(rating_map)

# Price categories banayein (Budget, Mid-Range, Premium)
df['Price_Category'] = pd.cut(
    df['Price_Numeric'],
    bins=[0, 25, 45, 100],
    labels=['Budget (<£25)', 'Mid-Range (£25-£45)', 'Premium (>£45)']
)

# Visual style set karein
sns.set_theme(style="whitegrid")
fig, axes = plt.subplots(2, 2, figsize=(15, 10))
fig.suptitle('Books Market Data Visualization Dashboard', fontsize=18, fontweight='bold', y=0.98)

# 1. Boxplot: Price Distribution across Star Ratings
sns.boxplot(
    ax=axes[0, 0],
    x='Rating',
    y='Price_Numeric',
    data=df,
    order=['One', 'Two', 'Three', 'Four', 'Five'],
    hue='Rating',
    palette='coolwarm',
    legend=False
)
axes[0, 0].set_title('1. Price Spread by Star Rating', fontsize=13, fontweight='bold')
axes[0, 0].set_xlabel('Star Rating')
axes[0, 0].set_ylabel('Price (£)')

# 2. Pie Chart: Share of Books by Price Category
category_counts = df['Price_Category'].value_counts()
axes[0, 1].pie(
    category_counts,
    labels=category_counts.index,
    autopct='%1.1f%%',
    startangle=140,
    colors=['#66b3ff', '#99ff99', '#ff9999']
)
axes[0, 1].set_title('2. Book Share by Price Segment', fontsize=13, fontweight='bold')

# 3. Horizontal Bar Chart: Top 7 Most Expensive Books
top_books = df.nlargest(7, 'Price_Numeric')
sns.barplot(
    ax=axes[1, 0],
    x='Price_Numeric',
    y='Title',
    data=top_books,
    hue='Title',
    palette='magma',
    legend=False
)
axes[1, 0].set_title('3. Top 7 Most Expensive Books', fontsize=13, fontweight='bold')
axes[1, 0].set_xlabel('Price (£)')
axes[1, 0].set_ylabel('')

# 4. Bar Chart: Average Book Price per Rating
avg_price = df.groupby('Rating', observed=False)['Price_Numeric'].mean().reindex(['One', 'Two', 'Three', 'Four', 'Five']).reset_index()
sns.barplot(
    ax=axes[1, 1],
    x='Rating',
    y='Price_Numeric',
    data=avg_price,
    hue='Rating',
    palette='viridis',
    legend=False
)
axes[1, 1].set_title('4. Average Price by Star Rating', fontsize=13, fontweight='bold')
axes[1, 1].set_xlabel('Star Rating')
axes[1, 1].set_ylabel('Average Price (£)')

plt.tight_layout(rect=[0, 0, 1, 0.95])
plt.savefig(dashboard_path, dpi=300)
print("Dashboard successfully saved as 'books_dashboard.png'!")
plt.show()
