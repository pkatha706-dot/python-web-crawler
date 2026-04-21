import requests
from bs4 import BeautifulSoup
import csv
import time

def scrape_page(url):
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")

    book_elements = soup.select('article.product_pod')

    page_data = []

    for book in book_elements:
        title = book.select_one('h3 a').get('title')
        price = book.select_one('p.price_color').get_text()

        rating_classes = book.select_one('p.star-rating').get('class')
        rating = rating_classes[1]

        page_data.append({'Title': title, 'Price' : price, 'Rating': rating })

    next_button = soup.select_one('li.next a')
    next_url = None
    if next_button:
        next_url = "http://books.toscrape.com/catalogue" + next_button.get('href')

    return page_data, next_url

def main():
    start_url = "http://books.toscrape.com/catalogue/page-1.html"
    output_file = "my_scraped_books.csv"
    all_books = []
    pages_to_scrape = 10
    current_url = start_url

    print(f"Starting scraper. ")
    for i in range(pages_to_scrape):
        if not current_url:
            print("No pages avaliable")
            break

        print(f"Reading Page {i+1}...")

        books, next_link = scrape_page(current_url)
        all_books.extend(books)

        current_url = next_link

        time.sleep(1)

    if all_books:
        keys = all_books[0].keys()
        with open(output_file, 'w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=keys)
            writer.writeheader()
            writer.writerows(all_books)

        print(f"Success! {len(all_books)} books saved to {output_file}")

if __name__ == "__main__":
    main() 
    


    



