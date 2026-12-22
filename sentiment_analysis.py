import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import nltk
from nltk.sentiment.vader import SentimentIntensityAnalyzer

# VADER lexicon download karein (sirf pehli baar download hoga)
nltk.download('vader_lexicon', quiet=True)

# Folder paths setup
script_dir = os.path.dirname(os.path.abspath(__file__))
csv_output_path = os.path.join(script_dir, 'reviews_sentiment_results.csv')
chart_output_path = os.path.join(script_dir, 'sentiment_analys '
'is.png')

# Sample Customer Reviews Dataset (Amazon / Product Reviews style)
reviews_data = [
    {"Product": "A Light in the Attic", "Review": "Absolutely loved this book! The poems are witty, charming, and beautifully illustrated."},
    {"Product": "Tipping the Velvet", "Review": "A bit slow in the beginning, and the plot felt repetitive at times. Just okay."},
    {"Product": "Soumission", "Review": "Terrible pacing and very disappointing ending. Would not recommend buying this."},
    {"Product": "Sharp Objects", "Review": "Gripping thriller! Kept me on the edge of my seat until the very last page."},
    {"Product": "Sapiens", "Review": "An extraordinary and thought-provoking read. Changed how I look at human history!"},
    {"Product": "The Requiem Red", "Review": "The book arrived on time and the print quality is standard. Nothing special."},
    {"Product": "The Dirty Little Secrets", "Review": "Waste of money. Poorly written and lacks any real insights."},
    {"Product": "The Coming Woman", "Review": "Good historical context, though some chapters were hard to follow."},
    {"Product": "The Boys in the Boat", "Review": "Inspiring true story! Emotional, well-researched, and brilliantly narrated."},
    {"Product": "The Black Maria", "Review": "Powerful poetry collection with deep emotions and strong themes."},
    {"Product": "Starving Hearts", "Review": "Not bad, decent weekend read if you enjoy light drama."},
    {"Product": "Shakespeare's Sonnets", "Review": "Timeless masterpiece. Every literature fan must have this edition."},
    {"Product": "Set Me Free", "Review": "Boring storyline and weak character development. Really struggled to finish it."},
    {"Product": "Scott Pilgrim's Precious Little Life", "Review": "Hilarious, fast-paced, and super fun! Loved the comic style."},
    {"Product": "Rip it Up and Start Again", "Review": "Informative music history book, fairly neutral tone throughout."}
]

df = pd.DataFrame(reviews_data)

# Sentiment Analyzer initialize karein
sia = SentimentIntensityAnalyzer()

def get_sentiment(text):
    scores = sia.polarity_scores(text)
    compound = scores['compound']
    if compound >= 0.05:
        return 'Positive', compound
    elif compound <= -0.05:
        return 'Negative', compound
    else:
        return 'Neutral', compound

# Har review par sentiment classify karein
df[['Sentiment', 'Compound_Score']] = df['Review'].apply(lambda x: pd.Series(get_sentiment(x)))

print("--- SENTIMENT ANALYSIS RESULTS ---")
print(df[['Product', 'Sentiment', 'Compound_Score']])

print("\n--- SENTIMENT DISTRIBUTION ---")
print(df['Sentiment'].value_counts())

# Results ko CSV mein save karein
df.to_csv(csv_output_path, index=False, encoding='utf-8-sig')
print(f"\nResults saved to '{csv_output_path}'")

# Visualization Chart banayein
plt.figure(figsize=(10, 5))

# Chart 1: Sentiment Count Bar Chart
plt.subplot(1, 2, 1)
sns.countplot(
    x='Sentiment',
    data=df,
    order=['Positive', 'Neutral', 'Negative'],
    hue='Sentiment',
    palette={'Positive': '#2ecc71', 'Neutral': '#95a5a6', 'Negative': '#e74c3c'},
    legend=False
)
plt.title('Review Sentiment Distribution')
plt.xlabel('Sentiment Category')
plt.ylabel('Number of Reviews')

# Chart 2: Compound Score Distribution
plt.subplot(1, 2, 2)
sns.histplot(df['Compound_Score'], bins=8, kde=True, color='#3498db')
plt.axvline(0.05, color='green', linestyle='--', label='Positive Threshold')
plt.axvline(-0.05, color='red', linestyle='--', label='Negative Threshold')
plt.title('Sentiment Polarity Score Spread')
plt.xlabel('Compound Score (-1 to +1)')
plt.ylabel('Frequency')
plt.legend()

plt.tight_layout()
plt.savefig(chart_output_path, dpi=300)
print(f"Chart saved to '{chart_output_path}'")
plt.show()
