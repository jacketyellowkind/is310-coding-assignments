import time
import apikey
import requests
import json

from pathlib import Path
from bs4 import BeautifulSoup
from rich.console import Console


console = Console()
output_file = Path("api-script-data.json")

api_data = []



# LOTR FANDOM WIKI

API_URL = "https://lotr.fandom.com/api.php"
HEADERS = {"User-Agent": "YOUR-ORGANIZATION (https://github.com/YOUR-GITHUB-USERNAME; YOUR@EMAIL)"}

params = {
    "action": "query",
    "list": "categorymembers",
    "cmtitle": "Category:Characters",
    "cmtype": "subcat",
    "cmlimit": "max",
    "format": "json",
}

response = requests.get(API_URL, params=params, headers=HEADERS, timeout=15)

data = response.json()
	
if response.status_code == 200:
	for subcat in data["query"]["categorymembers"]:
		console.print(subcat["title"])
		api_data.append(subcat["title"])
    
else:
    raise RuntimeError(f"API request failed: {response.status_code}")



# THE ONE API

THE_ONE_API_KEY = "API KEY HERE" 
API_URL = "https://the-one-api.dev/v2/character"
AUTHORIZATION_HEADERS = {
    "Authorization": "Bearer " + THE_ONE_API_KEY
}

response = requests.get(API_URL, headers=AUTHORIZATION_HEADERS)

if response.status_code == 200:
	for character in response.json()['docs']:
		if character['name'] == 'Treebeard':
			console.print(character)
			api_data.append(character)
    
else:
    console.print(response.status_code)
    

output_file.write_text(json.dumps(api_data, indent=4), encoding="utf-8")
console.print(f"File saved at {output_file.resolve()}")

