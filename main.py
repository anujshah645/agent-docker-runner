# from cli import app

# if __name__ == "__main__":
#     app()

import typer
from cli import app as cli_app

app = typer.Typer()
app.add_typer(cli_app)

if __name__ == "__main__":
    app()