# GETting Culture Across APIs

For this project, I chose to use the [LOTR Fandom Wiki](https://lotr.fandom.com/api.php) and [The One API](https://the-one-api.dev/), with the specific goal of seeing how each of them categorized the characters.  I was interested in this, because the different ways that data is categorized can indicate how the designers expected the dataset to be used.  

## What did each API require?

The LOTR Fandom Wiki is free to access, and does not have an explicit limit on read requests beyond asking to pretty please be polite and not take the site down.  It also doesn't explicitly require a User Agent, however states that to use one is best practice.  

The One API has some data that is free to access, however for the purposes of this project, it does require an account/API key.  Additionally, for data protected by the API key, requests cannot exceed 100 in 10 minutes.  

## Comparison

The LOTR Fandom Wiki has 40 different categories for sorting characters, including sorting them by race, by specific story, role, and more.  Conversely, The One API only had 11 categories, including name, race, hair, and spouse.  

Almost none of these categories are 1:1 comparable, with the sole exception of race.  To me, this indicates that each database is meant to be used in very different ways.  

The LOTR Fandom Wiki has very detailed categorization.  While it does include other categories, the main chunk of it sorts characters based on what adaptation they're from.  This especially indicates to me that the fandom wiki is designed for people looking for information about one specific version of these characters (whether because they're interested in one particular adaption, or if they're looking to compare characters between adaptations).   

On the other hand, The One API is much more limited in what it collects, primarily focusing on traits that the character possesses (ex: gender or hair).  This makes sense, as while reading through The One API's documentation, it seems like this database is more meant to focus on information about/from the books and movies, rather than information about specific characters.  From reading through The One API's documentation, it looks like the character database is meant to be connected to the book and movie databases, and through those connections, that is where the additional information will come from that the character categories are lacking.  

Something that does interest me is the fact that The One API also documents a character's spouse, which is the only category that draws connections between characters.  Perhaps if The One API also collected data such as parents and children, this might not strike me as being unusual, but the fact that it *only* collects a character's spouse makes this category an outlier.  Unfortunately, my poking around did not reveal why The One API collects this (if there's a formal reason at all).  

One other note about The One API's output is that I couldn't quite figure out how to get *only* the category names with no data attached.  The best I could do is only return one character.  (I chose Treebeard, as I'm extremely biased and enjoy the ents quite a lot.)  However, this shortcoming is only cosmetic, as every character returns all of the categories, even if there's no data for that particular character.  

## Files

`api-script.py`: an API query script that runs in the terminal.

`requirements.txt`: required Python libraries.

`api-script-data.json`: a copy of all data returned from the API query.  

## How to use

Download all project files.  

Prior to running the script, you must update your user credentials.  First, open `api-script.py`, scroll down to line 21, and update your User Agent accordingly.  

Next,  you must sign up for [The One API](https://the-one-api.dev/sign-up) and obtain an access key.  All you need to complete this is a valid email.  

Once you've obtained an access key, return to `api-script.py`, scroll down to line 48, and insert your key .  An example of an edited version might be `THE_ONE_API_KEY = "2jelkdus9ojkm"`.  Save your file.  

Once your user agent and access key has been updated, open the project folder in the terminal.  To install all required libraries, run: 

```
pip install -r requirements.txt
```

To start the script, run: 

```
python3 api-script.py
```

Your data will both be printed in the terminal and saved to an automatically generated .json file, titled `api-script-data.json`.  The path for this file will also print in the terminal.  

## API documentation

LOTR Fandom Wiki: [https://lotr.fandom.com/api.php](https://lotr.fandom.com/api.php)

The One API: [https://the-one-api.dev/documentation](https://the-one-api.dev/documentation)

## AI use

No AI was used for this project. 


