import requests
from bs4 import BeautifulSoup

# URL of The New York Times homepage
url = "https://www.nytimes.com/"

# Send an HTTP request to the website
response = requests.get(url)

# Parse the HTML content using BeautifulSoup
soup = BeautifulSoup(response.text, "html.parser")

# Find all article titles - NYT uses <h3> and <h2> tags for headlines
titles = soup.find_all(['h2', 'h3'])

# File name to save the titles
filename = "nyt_titles.txt"

# Open the file in write mode ('w' overwrites each time)
with open(filename, "w", encoding = "utf-8") as file:
    file.write("New York Times - Article Titles:\n")

    # Loop through the titles 
    for title in titles:
        text = title.get_text().strip()
        if text:  # make sure it's not empty
            file.write(f"-{text}\n")
        
                     