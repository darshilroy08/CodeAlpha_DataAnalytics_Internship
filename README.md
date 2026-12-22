CodeAlpha - Data Analytics Internship Portfolio

This repository contains all four completed tasks for my Data Analytics Internship at CodeAlpha, demonstrating an end-to-end data analytics workflow—from automated web scraping and exploratory data analysis (EDA) to multi-panel visual dashboards and NLP sentiment classification.

📂 Project Files & Tasks Overview


Task	Script & Output Files	Description	Tech Stack
Task 1: Web Scraping
	web_scraper.py
scraped_books_data.csv	Automated multi-page scraper extracting book titles, prices, ratings, and stock availability into a structured CSV dataset.	Python, Requests, BeautifulSoup4, Pandas
Task 2: Exploratory Data Analysis
	eda_analysis.py
eda_visualizations.png	Data cleaning, statistical aggregation, and distribution analysis of book prices and star ratings.	Python, Pandas, Matplotlib, Seaborn
Task 3: Data Visualization
	data_visualization.py
books_dashboard.png	Multi-panel visual dashboard analyzing price segments, rating spreads, and top-priced titles.	Python, Pandas, Matplotlib, Seaborn
Task 4: Sentiment Analysis
	sentiment_analysis.py
reviews_sentiment_results.csv
sentiment_analysis.png	NLP sentiment classification of customer reviews into Positive, Neutral, and Negative categories with polarity scores.	Python, NLTK (VADER), Pandas, Seaborn

📂 Project Files & Tasks OverviewExport to Sheets

📊 Visual Outputs Summary

• Exploratory Data Analysis (eda_visualizations.png): Price distribution histogram and star rating frequency chart.
• Market Dashboard (books_dashboard.png): 4-panel visual dashboard featuring a Boxplot, Pie Chart, Horizontal Bar Chart, and Average Price by Rating.
• Sentiment Analysis (sentiment_analysis.png): Sentiment category breakdown and VADER compound polarity score distribution.

🚀 Setup & How to Run

1. Install required libraries:bash
pip install requests beautifulsoup4 pandas matplotlib seaborn nltk
Use code with caution.
2. Run the scripts in order:bash
python web_scraper.py
python eda_analysis.py
python data_visualization.py
python sentiment_analysis.py
Use code with caution.