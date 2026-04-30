"""KDP factory CLI."""

from __future__ import annotations

from pathlib import Path

import click

from .generators import generate_prompts
from .render import render_journal_pdf


@click.group()
def cli() -> None:
    """Low-content KDP book factory."""


@cli.command()
@click.option("--title", required=True)
@click.option("--theme", required=True)
@click.option("--audience", default="adults", show_default=True)
@click.option("--pages", type=int, default=120, show_default=True)
@click.option("--out", type=click.Path(path_type=Path), required=True)
def journal(title: str, theme: str, audience: str, pages: int, out: Path) -> None:
    """Generate a 6x9 prompt journal PDF (low-content KDP product)."""
    click.echo(f"generating {pages} prompts on '{theme}' for {audience}...")
    prompts = generate_prompts(theme=theme, count=pages, audience=audience)
    click.echo(f"got {len(prompts)} prompts; rendering PDF...")
    p = render_journal_pdf(title=title, prompts=prompts, out_path=out)
    click.echo(f"wrote {p}")


if __name__ == "__main__":
    cli()
