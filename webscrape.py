import requests
from bs4 import BeautifulSoup
import pandas as pd


url = "https://en.wikipedia.org/wiki/List_of_largest_companies_in_the_United_States_by_revenue"

headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) " "AppleWebKit/537.36 (KHTML, like Gecko) "
"Chrome/138.0.0.0 Safari/537.36"
}

response = requests.get(url, headers=headers)

# Step 3: Check response
if response.status_code != 200:
    print(f"Failed to fetch page, status code: {response.status_code}")
    exit()

# Parse HTML
soup = BeautifulSoup(response.text, "html.parser")

# Find table
table = soup.find("table", {"class": "wikitable sortable"})
if table is None:
    print("Table not found! Check the page structure or class name.")
    exit()

# Extract rows
rows = table.find_all("tr")
data = []
for row in rows[1:]:
    cols = row.find_all(["td", "th"])
    if len(cols) >= 6:
        rank = cols[0].text.strip()
        name = cols[1].text.strip()
        industry = cols[2].text.strip()
        revenue = cols[3].text.strip()
        growth = cols[4].text.strip()
        headquarters = cols[5].text.strip()
        data.append([rank, name, industry, revenue, growth, headquarters])

# Saving to DataFrame
df = pd.DataFrame(data, columns=["Rank", "Company", "Industry", "Revenue", "Revenue Growth", "Headquarters"])
df.to_csv("us_companies.csv", index=False)

print("Scraping done! Data saved to us_companies.csv")
print(df.head())
