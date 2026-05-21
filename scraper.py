import requests
from bs4 import BeautifulSoup
import pandas as pd

url = 'http://books.toscrape.com/'
print(f"Starting scraping process for: {url}")

response = requests.get(url)

if response.status_code == 200:
    soup = BeautifulSoup(response.content, 'html.parser')
    all_books = soup.find_all('article', class_='product_pod')
    
    data_list = []
    
    for book in all_books:
        title = book.h3.a['title']
        price = book.find('p', class_='price_color').text
        stock = book.find('p', class_='instock availability').text.strip()

        if 'In stock' == stock:
            
            data_list.append({
                'Book Title': title,
                'Price': price,
                'Availability': stock
            })
            print(f"Found: {title}")

    df = pd.DataFrame(data_list)
    output_file = 'books_data.xlsx'
    df.to_excel(output_file, index=False)
    
    print("-" * 30)
    print(f"Success! Data extracted and saved to '{output_file}'.")
else:
    print("Error! Could not access the website.")