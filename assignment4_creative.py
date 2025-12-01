# assignment 4 creative task
# Name: Sandra 
# Collaborators: Albert Camus & Sisyphus


# Create something using what we've learned so far.
# BUT YOU HAVE TO USE CLASS :) use the pokemon script as a basis for some cool things you can use!
# check out the rich and pyfiglet libraries


# Requires: rich, pyfiglet  (pip install rich pyfiglet)

from rich.console import Console
from rich.panel import Panel
from rich.text import Text
from pyfiglet import figlet_format
import random
import time

console = Console()

class Sisyphus:
    def __init__(self):
        self.fatigue = 0
        self.hope = 50
        self.revolt = 0
        self.clarity = 0
        self.push_count = 0

    def push_boulder(self, boulder, mountain):
        self.push_count += 1
        self.fatigue += random.randint(5, 12)
        self.hope -= random.randint(1, 3)
        self.revolt += random.randint(3, 7)

        progress = max(1, 20 - boulder.weight - mountain.absurdity)
        slipped = random.random() < (boulder.slipperiness / 10)

        if slipped:
            console.print(Panel("[red]The boulder slips… and rolls all the way down.[/red]", style="red"))
            return False  

        console.print(Panel(f"[bold cyan]Push {self.push_count}: Sisyphus advances {progress} steps up the mountain.[/bold cyan]", style="cyan"))
        return True

    def reflect(self):
        """Reflection after each failure — with diversity."""
        reflections = [
            "He breathes deeply. The weight is real, but so is the act.",
            "He looks at the horizon: the sun is still rising, indifferent.",
            "He feels the absurd, and in the absurd he feels strangely free.",
            "There is no victory, but there is clarity.",
            "The gods can control his fate, but not his heart.",
            "If the struggle is all there is, then the struggle is enough.",
            "The rock rolls down — yet something in him stands taller.",
            "He smiles: revolt is a quiet decision, not a shout.",
            "He realizes: meaning is not given, it is made in motion.",
        ]

        message = random.choice(reflections)

        console.print(Panel(
            f"[bold yellow]Reflection:[/bold yellow]\n{message}",
            style="yellow"
        ))

        # Reset emotional state for the next cycle
        self.fatigue = 0
        self.hope += random.randint(3, 8)
        self.clarity += random.randint(2, 5)

class Boulder:
    def __init__(self):
        self.weight = random.randint(5, 10)
        self.slipperiness = random.randint(2, 5)

class Mountain:
    def __init__(self):
        self.height = 100
        self.absurdity = random.randint(3, 7)

def sisyphus_simulation():
    title = figlet_format("SISYPHUS", font="slant")
    console.print(f"[bold cyan]{title}[/bold cyan]")

    # INTRO MESSAGE TO PLAYER
    intro = """
Sisyphus is condemned to push his boulder for eternity.

But according to Albert Camus, he is not a tragic figure.
He is the image of revolt — of continuing despite the absurdity of existence.

The point is not reaching the top.
The point is that he continues.

If he can endure his fate with dignity,
then we — whose daily burdens are smaller — can endure ours as well.
"""
    console.print(Panel(intro, style="magenta"))

    sisyphus = Sisyphus()
    boulder = Boulder()
    mountain = Mountain()

    # SIMULATION LIMITED TO 10 PUSHES
    while sisyphus.push_count < 10:
        time.sleep(1)

        success = sisyphus.push_boulder(boulder, mountain)

        if not success:
            time.sleep(1)
            sisyphus.reflect()

    # END MESSAGE
    end_title = figlet_format("THE STRUGGLE CONTINUES", font="small")
    console.print(f"[bold green]{end_title}[/bold green]")

    console.print(Panel(
        "Sisyphus will return to the mountain tomorrow.\n\n"
        "And so will you.",
        style="green"
    ))

# RUN
sisyphus_simulation()

