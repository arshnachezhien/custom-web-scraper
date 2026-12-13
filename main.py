import requests
import pandas as pd
from bs4 import BeautifulSoup
from urllib.parse import urljoin
import time

base_url = "https://books.toscrape.com/"
current_url = base_url

book_data = []

while current_url:
    try:
        response = requests.get(current_url, timeout=10)
        response.raise_for_status()
    except requests.exceptions.RequestException as e:
        print("Error:", e)
        break

    time.sleep(1)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    books = soup.find_all("article", class_="product_pod")

    for book in books:
        title = book.h3.a["title"]
        price = book.find("p", class_="price_color").text
        rating = book.find("p", class_="star-rating")["class"][1]
        availability = book.find(
            "p", class_="instock"
        ).text.strip()

        book_data.append({
            "Title": title,
            "Price": price,
            "Rating": rating,
            "Availability": availability
        })

    next_button = soup.select_one("li.next a")

    if next_button:
        current_url = urljoin(current_url, next_button["href"])
        print("Moving to next page...")
    else:
        current_url = None

df = pd.DataFrame(book_data)
df.to_csv("books.csv", index=False)

print("\nScraping completed!")
print("Total books collected:", len(df))
print("Data saved to books.csv")