import requests
from bs4 import BeautifulSoup
import csv

URL = "https://quotes.toscrape.com/"

response = requests.get(URL)

if response.status_code == 200:
    html_content = response.text
else:
    print("Failed to retrieve the webpage")
    exit()

soup = BeautifulSoup(html_content, "html.parser")

quotes_html = soup.find_all("div", class_="quote")

data = []
for index, quote in enumerate(quotes_html, start=1):
    text = quote.find("span", class_="text").get_text(strip=True)
    author = quote.find("small", class_="author").get_text(strip=True)
    data.append({"S.No": index, "Quote": text, "Author": author})

CSV_FILE = "quotes.csv"
with open(CSV_FILE, "w", newline="", encoding="utf-8") as file:
    fieldnames = ["S.No", "Quote", "Author"]
    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    for row in data:
        writer.writerow(row)

print(f"Scraping completed! {len(data)} quotes saved to {CSV_FILE}.")