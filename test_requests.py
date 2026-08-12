import requests
from bs4 import BeautifulSoup
import csv

url = "https://example.com"

response = requests.get(url)

soup = BeautifulSoup(response.text, "html.parser")

title = soup.title.text
heading = soup.find("h1").text
paragraph = soup.find("p").text

print("Page Title:", title)
print("Heading:", heading)
print("Paragraph:", paragraph)

# Save data to CSV
with open("scraped_data.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)

    writer.writerow(["Title", "Heading", "Paragraph"])
    writer.writerow([title, heading, paragraph])

print("Data saved successfully to scraped_data.csv")