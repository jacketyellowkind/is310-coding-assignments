import csv
import os
from rich.console import Console
import requests
from bs4 import BeautifulSoup

console = Console()
URL = "pokedex-page.html"

with open("pokedex-page.html", "r", encoding="utf-8") as file:
    soup = BeautifulSoup(file, "html.parser")

print(soup.title.get_text())

monotype = []
dualtype = []

# finds the monotypes
console.print("[bold yellow]MONOTYPES:[/bold yellow]")
tables = soup.find_all('table', class_='roundy')

for table in tables:
    rows = table.find_all('tr')

    for row in rows:
        if row.find_all('td', colspan='2'):
        	monotypes = row.find_all('td')
        	monotype_data = [monotype.get_text(" ", strip=True) for monotype in monotypes]
        	
        	number_text = monotype_data[0].replace("#", "")
        	if number_text.isdigit():
        		number = int(number_text)
        		
        		if number <= 151:
        			monotype_data[1] = "Gen 1"
        		elif number <= 251:
        			monotype_data[1] = "Gen 2"
        		elif number <= 386:
        			monotype_data[1] = "Gen 3"
        		elif number <= 493:
        			monotype_data[1] = "Gen 4"
        		elif number <= 649:
        			monotype_data[1] = "Gen 5"
        		elif number <= 721:
        			monotype_data[1] = "Gen 6"
        		elif number <= 809:
        			monotype_data[1] = "Gen 7"
        		elif number <= 905:
        			monotype_data[1] = "Gen 8"
        		elif number <= 1025:
        			monotype_data[1] = "Gen 9"
        		
        		monotype.append(monotype_data)
        		print(monotype_data)


# finds the dualtypes!!
console.print("[bold cyan]DUALTYPES:[/bold cyan]")
tables = soup.find_all('table', class_='roundy')

for table in tables:
    rows = table.find_all('tr')
    
    for row in rows:
    	if row.find_all('td', colspan='1'):
    		dualtypes = row.find_all('td')
    		dualtype_data = [dualtype.get_text(" ", strip=True) for dualtype in dualtypes]
    		
    		number_text = dualtype_data[0].replace("#", "")
    		if number_text.isdigit():
    			number = int(number_text)
    			
    			if number <= 151:
    				dualtype_data[1] = "Gen 1"
    			elif number <= 251:
    				dualtype_data[1] = "Gen 2"
    			elif number <= 386:
    				dualtype_data[1] = "Gen 3"
    			elif number <= 493:
    				dualtype_data[1] = "Gen 4"
    			elif number <= 649:
    				dualtype_data[1] = "Gen 5"
    			elif number <= 721:
    				dualtype_data[1] = "Gen 6"
    			elif number <= 809:
    				dualtype_data[1] = "Gen 7"
    			elif number <= 905:
    				dualtype_data[1] = "Gen 8"
    			elif number <= 1025:
    				dualtype_data[1] = "Gen 9"
    				
    			dualtype.append(dualtype_data)
    			print(dualtype_data)


# write your file!!!
with open("type_data.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow([
        "Pokedex Number",
        "Generation",
        "Name",
        "Primary Type",
        "Secondary Type",
    ])
    writer.writerow(["Monotypes:"])
    writer.writerows(monotype)
    writer.writerow(["Dualtypes:"])
    writer.writerows(dualtype)


# counts pokemon in each gen + type
gen1_mono = 0
gen2_mono = 0
gen3_mono = 0
gen4_mono = 0
gen5_mono = 0
gen6_mono = 0
gen7_mono = 0
gen8_mono = 0
gen9_mono = 0
for pokemon in monotype:
    if pokemon[1] == "Gen 1":
        gen1_mono += 1
    elif pokemon[1] == "Gen 2":
        gen2_mono += 1
    elif pokemon[1] == "Gen 3":
        gen3_mono += 1
    elif pokemon[1] == "Gen 4":
        gen4_mono += 1
    elif pokemon[1] == "Gen 5":
        gen5_mono += 1
    elif pokemon[1] == "Gen 6":
        gen6_mono += 1
    elif pokemon[1] == "Gen 7":
        gen7_mono += 1
    elif pokemon[1] == "Gen 8":
        gen8_mono += 1
    elif pokemon[1] == "Gen 9":
        gen9_mono += 1
mono_total = gen1_mono + gen2_mono + gen3_mono + gen4_mono + gen5_mono + gen6_mono + gen7_mono + gen8_mono + gen9_mono
        
gen1_dual = 0
gen2_dual = 0
gen3_dual = 0
gen4_dual = 0
gen5_dual = 0
gen6_dual = 0
gen7_dual = 0
gen8_dual = 0
gen9_dual = 0
for pokemon in dualtype:
    if pokemon[1] == "Gen 1":
        gen1_dual += 1
    elif pokemon[1] == "Gen 2":
        gen2_dual += 1
    elif pokemon[1] == "Gen 3":
        gen3_dual += 1
    elif pokemon[1] == "Gen 4":
        gen4_dual += 1
    elif pokemon[1] == "Gen 5":
        gen5_dual += 1
    elif pokemon[1] == "Gen 6":
        gen6_dual += 1
    elif pokemon[1] == "Gen 7":
        gen7_dual += 1
    elif pokemon[1] == "Gen 8":
        gen8_dual += 1
    elif pokemon[1] == "Gen 9":
        gen9_dual += 1
dual_total = gen1_dual + gen2_dual + gen3_dual + gen4_dual + gen5_dual + gen6_dual + gen7_dual + gen8_dual + gen9_dual

#show your data :D
console.print("[bold yellow]Monotypes:[/bold yellow]")
print("Gen 1:", gen1_mono, ",", round((gen1_mono / (gen1_mono + gen1_dual)) * 100, 1), "%")
print("Gen 2:", gen2_mono, ",", round((gen2_mono / (gen2_mono + gen2_dual)) * 100, 1), "%")
print("Gen 3:", gen3_mono, ",", round((gen3_mono / (gen3_mono + gen3_dual)) * 100, 1), "%")
print("Gen 4:", gen4_mono, ",", round((gen4_mono / (gen4_mono + gen4_dual)) * 100, 1), "%")
print("Gen 5:", gen5_mono, ",", round((gen5_mono / (gen5_mono + gen5_dual)) * 100, 1), "%")
print("Gen 6:", gen6_mono, ",", round((gen6_mono / (gen6_mono + gen6_dual)) * 100, 1), "%")
print("Gen 7:", gen7_mono, ",", round((gen7_mono / (gen7_mono + gen7_dual)) * 100, 1), "%")
print("Gen 8:", gen8_mono, ",", round((gen8_mono / (gen8_mono + gen8_dual)) * 100, 1), "%")
print("Gen 9:", gen9_mono, ",", round((gen9_mono / (gen9_mono + gen9_dual)) * 100, 1), "%")
print("Total Monotypes:", mono_total, ",", round((mono_total / (mono_total + dual_total)) * 100, 1), "%")

console.print("[bold cyan]Dualtypes:[/bold cyan]")
print("Gen 1:", gen1_dual, ",", round((gen1_dual / (gen1_mono + gen1_dual)) * 100, 1), "%")
print("Gen 2:", gen2_dual, ",", round((gen2_dual / (gen2_mono + gen2_dual)) * 100, 1), "%")
print("Gen 3:", gen3_dual, ",", round((gen3_dual / (gen3_mono + gen3_dual)) * 100, 1), "%")
print("Gen 4:", gen4_dual, ",", round((gen4_dual / (gen4_mono + gen4_dual)) * 100, 1), "%")
print("Gen 5:", gen5_dual, ",", round((gen5_dual / (gen5_mono + gen5_dual)) * 100, 1), "%")
print("Gen 6:", gen6_dual, ",", round((gen6_dual / (gen6_mono + gen6_dual)) * 100, 1), "%")
print("Gen 7:", gen7_dual, ",", round((gen7_dual / (gen7_mono + gen7_dual)) * 100, 1), "%")
print("Gen 8:", gen8_dual, ",", round((gen8_dual / (gen8_mono + gen8_dual)) * 100, 1), "%")
print("Gen 9:", gen9_dual, ",", round((gen9_dual / (gen9_mono + gen9_dual)) * 100, 1), "%")
print("Total Dualtypes:", dual_total, ",", round((dual_total / (mono_total + dual_total)) * 100, 1), "%")

print(f"File saved at", os.getcwd())

