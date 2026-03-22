import typer
from core.runner import run_repo

app = typer.Typer()

@app.command()
def run(repo: str):
    """
    Run a GitHub repo using Docker
    """
    run_repo(repo)

if __name__ == "__main__":
    app()