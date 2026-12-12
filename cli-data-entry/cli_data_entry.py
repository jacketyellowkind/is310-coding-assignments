"""Collect and save a small, curated audio drama dataset in the terminal."""
# Import required Python modules.
import json
from pathlib import Path
# Import Rich modules for terminal output.
from rich.console import Console
from rich.table import Table

# Create a Rich console for output and define the output file path.
console = Console()
output_file = Path("curated_audio_dramas.json")

# Example records for the user to model their own after!
audio_dramas = [
    {
        "title": "Welcome to Night Vale",
        "release": "2012-present",
        "genre": "surreal comedy",
        "curator_note": "WTNV is perhaps one of the most well known audio dramas, both within and outside of the audio drama community.  It is frequently accredited with setting the bar for what is possible for narrative, production, representation, and more.",
    },
    {
        "title": "The Magnus Archives",
        "release": "2016-2021",
        "genre": "horror",
        "curator_note": "TMA is another audio drama giant, being many people's introduction to the medium.",
    },
]


def display_audio_dramas(audio_drama_records):
    """Display the current audio drama records as a Rich table."""
    # Create a Rich table with columns for title, release, genre, and a curator note.
    table = Table(title="Curated Audio Dramas")
    table.add_column("Title", style="cyan")
    table.add_column("Release", style="yellow")
    table.add_column("Genre", style="magenta")
    table.add_column("Curator Note", style="blue")
    # Add each audio drama record to the table.
    for audio_drama in audio_drama_records:
        table.add_row(
            audio_drama["title"],
            str(audio_drama["release"]),
            audio_drama["genre"],
            audio_drama["curator_note"],
        )

    console.print(table)


def collect_audio_drama():
    """Collect and return one audio drama record."""

    # Ask the user to enter a value for each field in the audio drama record.
    title = console.input("[bold]Audio drama title:[/bold] ").strip()
    release = console.input("[bold]Release:[/bold] ").strip()
    genre = console.input("[bold]Genre:[/bold] ").strip()
    curator_note = console.input(
        "[bold]What makes this audio drama culturally interesting?[/bold] "
    ).strip()

    audio_drama = {
        "title": title,
        "release": release,
        "genre": genre,
        "curator_note": curator_note,
    }

    return audio_drama


def review_audio_drama(audio_drama):
    """Display one audio drama and return whether the user confirms it."""
	# Display the audio drama record and ask the user to confirm it.
    console.print("\n[bold cyan]Please review your entry:[/bold cyan]")
    display_audio_dramas([audio_drama])
    confirmation = console.input("Is this correct? Enter yes or no: ").strip().lower()
    return confirmation in ["yes", "y"]


console.print("[bold cyan]Here's some example entries![/bold cyan]")
display_audio_dramas(audio_dramas)

# A for loop lets the user enter two records. The user can confirm or reject each entry, and they have one chance to replace an incorrect entry.
for entry_number in range(2):
    console.print(f"\n[bold cyan]Adding info for audio drama {entry_number + 1} of 2[/bold cyan]")
    new_audio_drama = collect_audio_drama()
    confirmed = review_audio_drama(new_audio_drama)

    # If the first entry is incorrect, give the user one chance to replace it.
    if confirmed is False:
        console.print("[yellow]Let's try that again![/yellow]\n")
        new_audio_drama = collect_audio_drama()
        confirmed = review_audio_drama(new_audio_drama)

    # Only add a record to the dataset after the user confirms it.
    if confirmed:
        audio_dramas.append(new_audio_drama)
        console.print("[green]Audio drama added.[/green]")
    else:
        console.print("[yellow]This audio drama will not be saved.[/yellow]")

# json.dumps() turns the list of dictionaries into formatted JSON text.
output_file.write_text(json.dumps(audio_dramas, indent=4), encoding="utf-8")

console.print("\n[bold green]Your audio drama data has been saved.[/bold green]")
# Provide a clickable link to the saved file in the terminal.
console.print(f"File saved at {output_file.resolve()}")
