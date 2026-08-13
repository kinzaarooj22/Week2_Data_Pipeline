import requests
import pandas as pd

url = "https://jsonplaceholder.typicode.com/posts"

response = requests.get(url)

print("Status Code:", response.status_code)

data = response.json()

print("Total Posts:", len(data))

df = pd.DataFrame(data)

print("\nFirst 5 Posts:")
print(df.head())

df.to_csv("api_posts.csv", index=False)

print("\nAPI data saved successfully to api_posts.csv")