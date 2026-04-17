import typer
from dotenv import load_dotenv
from rich.console import Console
from rich.markdown import Markdown
from rich.panel import Panel
from rich.rule import Rule

load_dotenv()

from src.pipeline import Pipeline

app = typer.Typer(help="Claude + Codex integration: Claude plans & reviews, Codex generates code.")
console = Console()


@app.command()
def generate(
    task: str = typer.Argument(..., help="Coding task to perform"),
    show_spec: bool = typer.Option(False, "--show-spec", help="Show the spec Claude generated"),
    show_raw: bool = typer.Option(False, "--show-raw", help="Show raw code before review"),
):
    pipeline = Pipeline()

    with console.status("[bold blue]Claude is planning the spec...", spinner="dots"):
        pipeline.claude  # ensure client initialized
        result_spec = pipeline.claude.plan(task)

    if show_spec:
        console.print(Rule("Spec (Claude)"))
        console.print(Markdown(result_spec))

    with console.status("[bold green]Codex is generating code...", spinner="dots"):
        raw_code = pipeline.codex.generate(result_spec)

    if show_raw:
        console.print(Rule("Raw Code (Codex)"))
        console.print(Markdown(f"```\n{raw_code}\n```"))

    with console.status("[bold blue]Claude is reviewing the code...", spinner="dots"):
        review = pipeline.claude.review(task, raw_code)

    console.print(Rule("Final Review (Claude)"))
    console.print(Markdown(review))


if __name__ == "__main__":
    app()
