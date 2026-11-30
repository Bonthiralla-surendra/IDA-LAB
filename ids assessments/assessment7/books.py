import requests
from bs4 import BeautifulSoup
import csv
import pandas as pd
import re
import numpy as np
# 1. Web Scraping
book_data = []
for page in range(1, 51):
    url = f"https://books.toscrape.com/catalogue/page-{page}.html"
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")
    books = soup.find_all("article", class_="product_pod")
    for book in books:
        title = book.h3.a["title"]
        price = book.find("p", class_="price_color").text
        book_data.append([title, price])
print("Total books collected:", len(book_data))
# 2. Store Data in CSV File
with open("books_data.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["Book_Name", "Price"])
    writer.writerows(book_data)
print("CSV file created successfully")
# 3. Read CSV using Pandas
df = pd.read_csv("books_data.csv")
print("Total books:", len(df))
print(df.head())
# 4. Convert Price into Number
df["Price"] = (
    df["Price"]
    .astype(str)
    .str.replace(r"[^0-9.]", "", regex=True)
    .astype(float)
)
print(df.head())
# 5. Find DAA/Algorithm Books using Regular Expression
pattern = r"\b(algorithm|algorithms|daa|data structures)\b"

df["DAA_Match"] = df["Book_Name"].apply(
    lambda title: bool(re.search(pattern, title, re.IGNORECASE))
)
# 6. Filter DAA/Algorithm Books

daa_books = df[df["DAA_Match"] == True].copy()

print("Number of DAA/Algorithm books:", len(daa_books))

print(daa_books[["Book_Name", "Price"]])


# 7. Find Lowest Price using NumPy
prices = np.array(daa_books["Price"])

lowest_price = np.min(prices)
print("Lowest DAA/Algorithm book price:", lowest_price)
# 8. Find Cheapest Book
cheapest_book = daa_books.loc[daa_books["Price"].idxmin()]

print("\nCHEAPEST DAA/ALGORITHM BOOK")
print("Book Name:", cheapest_book["Book_Name"])
print("Price: £", cheapest_book["Price"])

print("ONLINE BOOKSTORE - DAA ANALYSIS")

print("Total books collected:", len(df))

print("Total DAA/Algorithm books:", len(daa_books))

print("\nDAA/Algorithm Books:")
print(daa_books[["Book_Name", "Price"]].to_string(index=False))

print("\nCheapest DAA/Algorithm Book:")
print("Book Name:", cheapest_book["Book_Name"])
print("Price: £", cheapest_book["Price"])
print("ANALYSIS COMPLETED")
