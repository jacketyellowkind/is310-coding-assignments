import csv
import time
import requests
from bs4 import BeautifulSoup

# base establishing stuff

URL = "https://bulbapedia.bulbagarden.net/wiki/List_of_Pok%C3%A9mon_by_National_Pok%C3%A9dex_number"
HEADERS = { "User-Agent": "is310-course-scraper/1.0 (student project; jackm12@illinois.edu)" } 
REQUEST_DELAY = 5

response = requests.get(URL, headers=HEADERS, timeout=30)
time.sleep(REQUEST_DELAY)


if response.status_code == 200:
    soup = BeautifulSoup(response.text, 'html.parser')
    print(soup.title.get_text())
    
else:
    print("Error:", response.status_code)
    raise SystemExit

# vv the thing that finds the thing <3

tables = soup.find_all('tbody')

for table in tables: 
	rows = table.find_all('tr')
	
	for row in rows: 
		each_cell = row.find_all('td')
		
		if any(each_cell.find_all('colspan="2"') for each_cell in each_cell):
			monotype = [each_cell.find_all('colspan="2"') for each_cell in each_cell]
			
		elif any(each_cell.find_all('colspan="1"') for each_cell in each_cell):
			dualtype = [each_cell.find_all('colspan="1"') for each_cell in each_cell]
		
		# ^finds if the pokemon has one or two types!
		
			number_text = monotype[0].replace("#", ""), dualtype[0].replace("#", "")
			if number_text.isdigit():
				number = int(number_text)

				if number < 152:
					monotype[1], dualtype[1] = "Generation I"
				elif number < 252:
					monotype[1], dualtype[1] = "Generation II"
					
				# note to come back here i thinkk and add a second layer that looks at weaknesses and resistances.  which gen has the best coverages :0  
				# im like 83% sure i'd put that second layer here.  it *surely* wouldn't go after the dictionary..
					
pokecatcher = []
# ^creates the empty dictionary 
# reminder that halfway through this i changed my ENTIRE structure for saving data. go back and make sure that everything is uniform

with open("pokecatcher.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow([
        "Pokedex Number",
        "Generation",
        "Name",
        "Primary Type",
        "Secondary Type",
    ])
    writer.writerows(pokecatcher)

gen1_mono = 0
gen2_mono = 0
gen3_mono = 0
for pokemon in monotype:
    if pokemon[1] == "Generation I":
        gen1_mono += 1
    elif pokemon[1] == "Generation II":
        gen2_mono += 1
    elif pokemon[1] == "Generation III":
        gen3_mono += 1
        
gen1_dual = 0
gen2_dual = 0
gen3_dual = 0
for pokemon in dualtype:
    if pokemon[1] == "Generation I":
        gen1_dual += 1
    elif pokemon[1] == "Generation II":
        gen2_dual += 1
    elif pokemon[1] == "Generation III":
        gen3_dual += 1

print("Monotypes:")
print("Gen 1:", gen1_mono)
print("Gen 2:", gen2_mono)
print("Gen 3:", gen3_mono)
print("Dualtypes:")
print("Gen 1:", gen1_dual)
print("Gen 2:", gen2_dual)
print("Gen 3:", gen3_dual)
# if this works first attempt i'll eat my hat.  my ingo one even.  to stay on theme with the pokemon



