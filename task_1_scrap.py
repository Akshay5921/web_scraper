import requests
from bs4 import BeautifulSoup
import csv

# 1. Fetch webpage content
def fetch_page(url):
    try:
        response = requests.get(url)
        response.raise_for_status()   # error if page is down
        return response.text
    except Exception as e:
        print("Error fetching page:", e)
        return None


# 2. Parse the webpage and extract data
def parse_books(html):
    soup = BeautifulSoup(html, "html.parser")
    books = []

    items = soup.select("article.product_pod")

    for item in items:
        title = item.h3.a["title"]
        price = item.select_one(".price_color").text
        availability = item.select_one(".availability").text.strip()

        books.append([title, price, availability])

    return books


# 3. Save data into CSV
def save_to_csv(data, filename="books.csv"):
    with open(filename, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["Title", "Price", "Availability"])
        writer.writerows(data)

    print(f"CSV saved successfully as {filename}")


# Main function
def main():
    url = "http://books.toscrape.com/"
    html = fetch_page(url)

    if html:
        books = parse_books(html)
        save_to_csv(books)


if __name__ == "__main__":
    main()
