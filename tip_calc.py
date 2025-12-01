"""
The Gentleman's Ledger - A Premium Tip Calculator
Author: [Your Name/Handle]
Description: A terminal-based tip calculator with a premium feel, using the 'rich' library.
"""

import time
import sys
from rich.console import Console
from rich.panel import Panel
from rich.text import Text
from rich.prompt import FloatPrompt, IntPrompt, Confirm
from rich.progress import Progress, SpinnerColumn, TextColumn
from rich.table import Table
from rich.align import Align
from rich import box

# Initialize the premium console
console = Console()

# --- Configuration & Theme ---
GOLD = "bold #D4AF37"
GREEN = "bold #85BB65"
RED = "bold #FF5555"
WHITE = "bold #F8F8F2"
GRAY = "#6272a4"

def fluid_sleep(seconds=0.5):
    """Adds a small delay to make the UI feel fluid and thoughtful."""
    time.sleep(seconds)

def get_snarky_comment(percentage):
    """Returns a humorous comment based on the generosity."""
    if percentage < 0:
        return "[red]Are you robbing the place?[/red]"
    elif percentage == 0:
        return "[red]Wow. I hope the service was terrible, or your soul is.[/red]"
    elif percentage < 10:
        return "[orange1]Tough times, or just tough love?[/orange1]"
    elif percentage < 15:
        return "[yellow]Acceptable. But the waiter won't name their firstborn after you.[/yellow]"
    elif percentage < 20:
        return "[green]Solid. Respectable. A pillar of society.[/green]"
    elif percentage < 30:
        return "[cyan]Look at you, Mr. Moneybags! The staff loves you.[/cyan]"
    elif percentage < 50:
        return "[magenta]Are you single? asking for the chef.[/magenta]"
    else:
        return "[bold magenta]Are you trying to buy the restaurant?[/bold magenta]"

def show_header():
    """Displays the application header with a premium style."""
    console.clear()
    title = Text(" THE GENTLEMAN'S LEDGER ", style=f"{GOLD} on black")
    console.print(Panel(Align.center(title), style=GOLD, box=box.DOUBLE_EDGE, subtitle=f"[{GRAY}]v2.0 Premium Edition[/]"))
    fluid_sleep(0.8)

def process_calculation():
    """Fake loading bar for premium feel."""
    console.print()
    with Progress(
        SpinnerColumn(style=GOLD),
        TextColumn("[progress.description]{task.description}"),
        transient=True,
    ) as progress:
        task = progress.add_task(f"[{GOLD}]Crunching the numbers...", total=100)
        while not progress.finished:
            progress.update(task, advance=2)
            time.sleep(0.02)
    
    console.print(Align.center(f"[{GREEN}]DONE Calculation Complete[/]"))
    fluid_sleep(0.5)

def print_receipt(bill, tip_pct, tip_amt, total, split, per_person):
    """Prints a receipt-style panel."""
    
    # Create the table for the receipt
    table = Table(box=box.SIMPLE, show_header=False, show_edge=False, pad_edge=False)
    
    table.add_column("Item", justify="left", style="white")
    table.add_column("Value", justify="right", style=GOLD)

    table.add_row("Subtotal", f"Kes {bill:,.2f}")
    table.add_row(f"Gratuity ({tip_pct}%)", f"Kes {tip_amt:,.2f}")
    table.add_row("Tax (Implicit)", "Kes 0.00")
    
    # Divider
    table.add_section()
    
    table.add_row("[bold]TOTAL[/]", f"[{GREEN}]Kes {total:,.2f}[/]")
    
    if split > 1:
        table.add_section()
        table.add_row(f"Split ({split} ways)", f"[{GREEN}]Kes {per_person:,.2f} / each[/]")

    # Snarky footer
    comment = get_snarky_comment(tip_pct)
    
    receipt_panel = Panel(
        Align.center(table),
        title="[bold]RECEIPT[/]",
        subtitle=comment,
        style=GRAY,
        width=50,
        box=box.ROUNDED,
        padding=(1, 2)
    )

    console.print(Align.center(receipt_panel))

def main():
    """Main application loop."""
    try:
        show_header()

        # Input: Bill Amount
        console.print(f"[{GOLD}]Step 1: The Damage[/]")
        bill = FloatPrompt.ask(f"[{WHITE}]Enter the bill amount (Kes)[/]")
        if bill < 0:
            console.print(f"[{RED}]The restaurant pays you? I don't think so.[/]")
            sys.exit()
        fluid_sleep()

        # Input: Tip Percentage
        console.print(f"\n[{GOLD}]Step 2: The Generosity[/]")
        console.print(f"[{GRAY}]Options: 15% (Standard), 20% (Classy), 30% (Baller)[/]")
        tip_percent = FloatPrompt.ask(f"[{WHITE}]Tip Percentage[/]", default=20.0)
        fluid_sleep()

        # Input: Split
        console.print(f"\n[{GOLD}]Step 3: The Crowd[/]")
        split = IntPrompt.ask(f"[{WHITE}]How many people are splitting?[/]", default=1)
        if split < 1:
            split = 1
        fluid_sleep()

        # Calculate
        tip_amount = bill * (tip_percent / 100)
        total_bill = bill + tip_amount
        per_person = total_bill / split

        # Show Output
        process_calculation()
        print_receipt(bill, tip_percent, tip_amount, total_bill, split, per_person)

        # Footer
        console.print()
        if Confirm.ask(f"[{GRAY}]Run another tab?[/]", default=False):
            main()
        else:
            console.print(f"\n[{GOLD}]Stay classy. Goodbye.[/]")
            fluid_sleep(1)

    except KeyboardInterrupt:
        console.print(f"\n[{RED}]Aborted. Diners blocked.[/]")
        sys.exit()

if __name__ == "__main__":
    main()