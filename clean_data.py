import csv

with open("scraped_data.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    with open("cleaned_data.csv", "w", newline="", encoding="utf-8") as output:
        writer = csv.writer(output)

        writer.writerow(["Title", "Heading", "Paragraph"])

        for row in reader:
            title = row["Title"].strip()
            heading = row["Heading"].strip()
            paragraph = row["Paragraph"].strip()

            writer.writerow([title, heading, paragraph])

print("Cleaned data saved successfully to cleaned_data.csv")
