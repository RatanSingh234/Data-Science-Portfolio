import requests
from bs4 import BeautifulSoup
import pandas as pd

print("🕵️‍♂️ Scraping Books (Ethical Mode)...")
url = "http://books.toscrape.com/"
try:
    response = requests.get(url)
    soup = BeautifulSoup(response.text, 'html.parser')
    books = soup.find_all('article', class_='product_pod')
    
    data = []
    for book in books:
        title = book.find('h3').find('a')['title']
        price = book.find('p', class_='price_color').text.replace('£', '').replace('Â', '')
        status = book.find('p', class_='instock availability').text.strip()
        data.append([title, float(price), status])
        
    df = pd.DataFrame(data, columns=['Title', 'Price_GBP', 'Status'])
    df.to_csv('scraped_books.csv', index=False)
    
    print(f"✅ Successfully scraped {len(df)} books!")
    print(df.head())

except Exception as e:
    print(f"❌ Error: {e}")