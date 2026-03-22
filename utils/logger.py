from rich.console import Console

console = Console()

def log(msg):
    console.print(f"[bold cyan]→[/bold cyan] {msg}")

def success(msg):
    console.print(f"[bold green]✓[/bold green] {msg}")

def error(msg):
    console.print(f"[bold red]✗[/bold red] {msg}")