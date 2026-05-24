"""CLI interface for Nightowl."""
import typer

app = typer.Typer(help="Nightowl")

@app.command()
def run(host: str = "0.0.0.0", port: int = 8099):
    """Start the server."""
    import uvicorn
    uvicorn.run("nightowl.server:app", host=host, port=port)

@app.command()
def version():
    """Show version."""
    from nightowl import __version__
    typer.echo(f"Nightowl v{__version__}")

if __name__ == "__main__":
    app()
