import requests
from bs4 import BeautifulSoup
import pandas as pd

def scrape_books():
    try:
        url = "http://books.toscrape.com/"
        response = requests.get(url)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")

        titles = []
        prices = []

        books = soup.find_all("article", class_="product_pod")

        for book in books:
            titles.append(book.h3.a["title"])
            prices.append(book.find("p", class_="price_color").text)

        df = pd.DataFrame({
            "Title": titles,
            "Price": prices
        })

        df.to_csv("books.csv", index=False)
        print("Data saved successfully!")

    except Exception as e:
        print("Error occurred:", e)

if __name__ == "__main__":
    scrape_books()