import requests
from bs4 import BeautifulSoup
import pandas as pd

domain = "books" + ".toscrape" + ".com"
path = "/catalogue/page-"

books_data = []

for page in range(1, 4):
    url = f"http://{domain}{path}{page}.html"
    response = requests.get(url)
    
    if response.status_code == 200:
        response.encoding = 'utf-8'
        soup = BeautifulSoup(response.text, 'html.parser')
        books = soup.find_all('article', class_='product_pod')
        
        for book in books:
            title = book.h3.a['title']
            price = book.find('p', class_='price_color').text.strip()
            availability = book.find('p', class_='instock availability').text.strip()
            rating = book.p['class'][1]
            
            books_data.append({
                'Title': title,
                'Price': price,
                'Availability': availability,
                'Rating': rating
            })
        print(f"Page {page} scraped successfully!")
    else:
        print(f"Failed to retrieve page {page}")

df = pd.DataFrame(books_data)
df.to_csv('scraped_books_data.csv', index=False)

print("\nScraping Complete! Total books saved:", len(df))
print(df.head())
