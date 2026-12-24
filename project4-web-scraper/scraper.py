import json
import os
import time
import requests
from bs4 import BeautifulSoup

URL = "https://quotes.toscrape.com/page/{}/"
QUOTE, TEXT, AUTHOR, TAG = ".quote", ".text", ".author", ".tag"

quotes = []

for page in range(1, 3):
    try:
        response = requests.get(URL.format(page), timeout=10)
        response.raise_for_status()
    except requests.RequestException as error:
        print("Request failed:", error)
        break

    soup = BeautifulSoup(response.text, "html.parser")
    for block in soup.select(QUOTE):
        text = block.select_one(TEXT)
        author = block.select_one(AUTHOR)
        if text is None or author is None:
            continue
        tags = [tag.get_text() for tag in block.select(TAG)]
        quotes.append({"text": text.get_text(), "author": author.get_text(), "tags": tags})

    time.sleep(1)

path = os.path.join(os.path.dirname(__file__), "quotes.json")
with open(path, "w", encoding="utf-8") as file:
    json.dump(quotes, file, indent=4, ensure_ascii=False)

print("Saved", len(quotes), "quotes")