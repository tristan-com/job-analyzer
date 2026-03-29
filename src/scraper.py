import requests
from bs4 import BeautifulSoup
import csv

URL = "https://realpython.github.io/fake-jobs/"

response = requests.get(URL)
soup = BeautifulSoup(response.text, "html.parser")

jobs = soup.find_all("div", class_="card-content")

with open("data/jobs.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["Title", "Company", "Description"])

    for job in jobs:
        title = job.find("h2", class_="title").get_text(strip=True)
        company = job.find("h3", class_="company").get_text(strip=True)
        description = job.find("div", class_="content").get_text(strip=True)

        writer.writerow([title, company, description])

print(f"Scraped {len(jobs)} jobs with descriptions.")