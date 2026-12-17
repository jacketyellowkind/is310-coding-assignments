# Webscraping Project

For this project, I selected Bulbapedia as my site, with the goal of analyzing the distribution of mono- and dualtypes across the generations.  

This topic could be of interest to people looking to see how mono- and dualtype distributions change over the generations.  This data could potentially be combined with other data (such as weaknesses/resistances, or move pools) to indicate how battle mechanic philosophies may have changed across generations.  It could also be interesting to compare this data against professional battles, to see if any particular generation and/or combination of mono vs dualtypes are more commonly used.  

While completing this project, I did run into a pretty significant barrier.  For whatever reason, I simply could not get access to *any* website to scrape it.  To circumvent this, I downloaded my target page (in this case the [list of Pokemon by Pokedex number](https://bulbapedia.bulbagarden.net/wiki/List_of_Pok%C3%A9mon_by_National_Pok%C3%A9dex_number)) as an HTML file.  

Because I am using a locally hosted HTML file, I did not include a `User-Agent`, `time.sleep()`, or `response.status_code`.  To avoid having to download hundreds of HTML files, I also only scraped one level.  For anyone looking to switch back over to using a URL instead, please ensure that you add all of the relevant code so that you don't violate the robots.txt. 

## robots.txt file

In Bulbapedia's [robots.txt file](https://bulbapedia.bulbagarden.net/robots.txt), it outlines the following: 

Allowed:
- wiki pages 


Disallowed: 
- search
- random pages
- shipping
- history

As well as requiring a 5 second crawl delay.  

## Files

`requirements.txt`: required Python libraries.

`wiki_scraping.py`: a script that runs in the terminal.

`type_data.csv`: data produced by the script.

`pokedex-page.html`: an HTML copy of [list of Pokemon by Pokedex number](https://bulbapedia.bulbagarden.net/wiki/List_of_Pok%C3%A9mon_by_National_Pok%C3%A9dex_number).

## How to use

Download the project files, and open the project folder in the terminal.  To install all required libraries, run:

```
pip install -r requirements.txt
```

Next, run: 

```
python3 wiki_scraping.py
```

This will automatically run the script.  It will print out a copy of all monotype Pokemon, followed by all dualtype Pokemon, then a list of each generation with how many pokemon are mono- and dualtypes.  The script will additionally save a file with the entire list of mono- and dualtype Pokemon, titled `type_data.csv` and print out the file path in the terminal.  

## What was measured?

Overall, I found that across all 9 generations of pokemon, 48.7% of pokemon only have one type, with the remaining 51.3% having two types.  Pretty close to a 50/50 split!  This honestly surprised me quite a lot, as I was expecting a majority dualtype split.  

Each generation (not counting the totals) has a standard deviation of 6.87 for both mono- and dualtypes.  Based on this, two notable outliers from this are generations 7 and 9, which have the following distribution: 

|Gene|Monotype|Mono SD|Dualtype|Dual SD|
|---------|----------|------------|----|-|
|Gen 7 | 37.5 |-1.5|62.5|2.1|
|Gen 9|35.8|-1.8|64.2|2.4|

All of the other generations were within 1.1 SDs for monotypes, and 1.3 for dualtypes.  While these numbers aren't *wildly* different, I do still believe that this is an interesting find that could warrant further investigation.  Perhaps it has something to do with that generation's gimmick?  

However, it should be noted that this data has a comparatively very small sample size.  Any conclusions drawn from it are likely to be skewed.  

## AI use
No AI was used in this project.

