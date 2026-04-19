"""CLI entry point for headsplit."""

from __future__ import annotations

import json
import sys

import click
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.prompt import Prompt

from . import __version__
from .frameworks import FRAMEWORKS
from .generator import Variant, generate_variants
from .scorer import score_headline

console = Console()

FRAMEWORK_CHOICES = click.Choice(list(FRAMEWORKS.keys()))


def _display_variants(variants: list[Variant]) -> None:
    table = Table(show_header=True, header_style="bold cyan", show_lines=True)
    table.add_column("#", style="dim", width=4)
    table.add_column("Headline", style="white", min_width=30)
    table.add_column("Framework", style="magenta", width=12)
    table.add_column("Score", style="green", width=6)
    table.add_column("E", style="yellow", width=4)
    table.add_column("C", style="blue", width=4)
    table.add_column("L", style="cyan", width=4)
    table.add_column("F", style="red", width=4)

    for i, v in enumerate(variants, 1):
        table.add_row(
            str(i),
            v.headline,
            v.framework_name,
            f"{v.score.composite:.1f}",
            f"{v.score.emotional:.1f}",
            f"{v.score.clarity:.1f}",
            f"{v.score.length:.1f}",
            f"{v.score.framework_adherence:.1f}",
        )

    console.print(table)


def _score_bar(value: float) -> str:
    filled = int(value)
    bar = "\u2588" * filled + "\u2591" * (10 - filled)
    return f"[green]{bar}[/green] {value:.1f}/10"


@click.group()
@click.version_option(version=__version__, prog_name="headsplit")
def main() -> None:
    """headsplit -- Headline & Title A/B Variant Generator.

    Generate scored headline variants across 8 copywriting frameworks.
    """
    pass


@main.command()
@click.option("--topic", "-t", required=True, help="Topic or article summary")
@click.option("--count", "-n", default=10, show_default=True, help="Number of variants")
@click.option("--framework", "-f", type=FRAMEWORK_CHOICES, multiple=True, help="Filter by framework(s)")
@click.option("--json-output", "-j", "json_output", is_flag=True, help="Output as JSON")
@click.option("--min-score", "-m", type=float, default=0.0, help="Minimum composite score filter")
def generate(
    topic: str,
    count: int,
    framework: tuple[str, ...],
    json_output: bool,
    min_score: float,
) -> None:
    """Generate headline variants for a topic."""
    fw_ids = list(framework) if framework else None
    variants = generate_variants(topic, count=count, framework_ids=fw_ids)

    if min_score > 0:
        variants = [v for v in variants if v.score.composite >= min_score]

    if not variants:
        console.print("[yellow]No variants generated matching criteria.[/yellow]")
        sys.exit(1)

    if json_output:
        data = [v.to_dict() for v in variants]
        console.print_json(json.dumps(data, indent=2))
        return

    console.print(Panel(f"[bold]{topic}[/bold]", title="Topic", border_style="cyan"))
    _display_variants(variants)
    console.print(f"\n  [dim]Generated {len(variants)} variants[/dim]")


@main.command()
@click.argument("headline")
@click.option("--framework", "-f", type=FRAMEWORK_CHOICES, default=None, help="Score against a specific framework")
@click.option("--json-output", "-j", "json_output", is_flag=True, help="Output as JSON")
def score(headline: str, framework: str | None, json_output: bool) -> None:
    """Score an existing headline."""
    result = score_headline(headline, framework)

    if json_output:
        console.print_json(json.dumps(result.to_dict(), indent=2))
        return

    console.print(Panel(f"[bold]{headline}[/bold]", title="Headline", border_style="cyan"))
    console.print(f"\n  Emotional Impact:  {_score_bar(result.emotional)}")
    console.print(f"  Clarity:           {_score_bar(result.clarity)}")
    console.print(f"  Length:            {_score_bar(result.length)}")
    console.print(f"  Framework Fit:     {_score_bar(result.framework_adherence)}")
    console.print(f"\n  [bold green]Composite Score: {result.composite:.1f}/10[/bold green]\n")


@main.command()
@click.option("--source", "-s", type=click.Path(exists=True), help="Source markdown file")
@click.option("--count", "-n", default=10, show_default=True, help="Number of variants")
def interactive(source: str | None, count: int) -> None:
    """Interactive headline browsing and selection."""
    if source:
        with open(source) as f:
            topic = f.read().strip().split("\n")[0]
        console.print(f"[dim]Using first line from {source}:[/dim]")
        console.print(f"  [bold]{topic}[/bold]\n")
    else:
        topic = Prompt.ask("[cyan]Enter your topic or article summary[/cyan]")

    variants = generate_variants(topic, count=count)
    _display_variants(variants)

    while True:
        choice = Prompt.ask(
            "\n[cyan]Enter # to see details, 'r' to regenerate, 'q' to quit[/cyan]",
            default="q",
        )
        if choice.lower() == "q":
            break
        if choice.lower() == "r":
            variants = generate_variants(topic, count=count)
            console.print("\n[bold]Regenerated variants:[/bold]\n")
            _display_variants(variants)
            continue
        try:
            idx = int(choice) - 1
            if 0 <= idx < len(variants):
                v = variants[idx]
                console.print(Panel(
                    f"[bold]{v.headline}[/bold]\n\n"
                    f"Framework: {v.framework_name} ({v.framework_id})\n"
                    f"Composite: {v.score.composite:.1f}/10\n"
                    f"Emotional: {v.score.emotional:.1f}  "
                    f"Clarity: {v.score.clarity:.1f}  "
                    f"Length: {v.score.length:.1f}  "
                    f"Framework Fit: {v.score.framework_adherence:.1f}",
                    title=f"Variant #{choice}",
                    border_style="green",
                ))
            else:
                console.print("[red]Invalid number.[/red]")
        except ValueError:
            console.print("[red]Enter a number, 'r', or 'q'.[/red]")


if __name__ == "__main__":
    main()
