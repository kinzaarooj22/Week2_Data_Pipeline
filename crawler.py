import requests
from bs4 import BeautifulSoup
import pandas as pd

base_url = "https://quotes.toscrape.com"
url = base_url

posts = []

while url:

    print("Scraping:", url)

    response = requests.get(url)

    if response.status_code != 200:
        print("Failed to fetch:", url)
        break

    soup = BeautifulSoup(response.text, "html.parser")

    for quote in soup.select(".quote"):

        text = quote.select_one(".text")
        author = quote.select_one(".author")

        post_text = text.get_text(strip=True) if text else ""
        post_author = author.get_text(strip=True) if author else ""

        # Missing text handle
        if not post_text:
            continue

        posts.append({
            "Text": post_text,
            "Author": post_author
        })

    # Find next page
    next_page = soup.select_one("li.next a")

    if next_page:
        url = base_url + next_page["href"]
    else:
        url = None

# Convert to DataFrame
df = pd.DataFrame(posts)

# Remove duplicate posts
df = df.drop_duplicates(subset=["Text"])

# Save dataset
df.to_csv("forum_posts.csv", index=False)

print("\nCrawling completed!")
print("Total unique posts:", len(df))
print("Data saved successfully to forum_posts.csv")