import requests

HEADERS = {"User-Agent": "is310-course-scraper/1.0 (student project; jackm12@illinois.edu)"}
response = requests.get("https://bulbapedia.bulbagarden.net/wiki/List_of_Pok%C3%A9mon_by_National_Pok%C3%A9dex_number", headers=HEADERS, timeout=10)

print(response.status_code)
print(response.text[:300])

