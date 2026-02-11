from __future__ import annotations

import asyncio
from pathlib import Path
from typing import Optional

import typer
from rich.console import Console
from rich.table import Table

from markdown_link_checker.core import LinkReference, check_links_batch, extract_links
from markdown_link_checker.utils import find_markdown_files, summarize_results, write_results

app = typer.Typer(help="Check Markdown files for broken HTTP links")
console = Console()


@app.command()
def main(
    path: Path = typer.Argument(..., exists=True, readable=True, help="Markdown 文件或目录路径"),
    recursive: bool = typer.Option(False, "--recursive", "-r", help="递归检测子目录"),
    concurrency: int = typer.Option(10, "--concurrency", "-c", min=1, help="并发数"),
    timeout: int = typer.Option(10, "--timeout", "-t", min=1, help="超时时间（秒）"),
    output: Optional[Path] = typer.Option(
        None, "--output", "-o", help="输出结果到文件"
    ),
) -> None:
    files = find_markdown_files(path, recursive=recursive)
    if not files:
        console.print("[yellow]未找到 Markdown 文件。[/yellow]")
        raise typer.Exit(code=0)

    references: list[LinkReference] = []
    for file_path in files:
        content = file_path.read_text(encoding="utf-8")
        references.extend(extract_links(content, str(file_path)))

    if not references:
        console.print("[yellow]未找到 HTTP/HTTPS 链接。[/yellow]")
        raise typer.Exit(code=0)

    console.print(f"[cyan]扫描文件数:[/cyan] {len(files)}")
    console.print(f"[cyan]检测链接数:[/cyan] {len(references)}")

    results = asyncio.run(
        check_links_batch(
            references,
            concurrency=concurrency,
            timeout=timeout,
        )
    )

    summary = summarize_results(results)

    console.print(f"[green]有效链接:[/green] {summary['valid']}")
    console.print(f"[red]失效链接:[/red] {summary['invalid']}")

    if summary["failed_links"]:
        table = Table(title="Failed Links")
        table.add_column("URL", style="red")
        table.add_column("File", style="cyan")
        table.add_column("Line", justify="right")
        table.add_column("Error", style="yellow")

        for item in summary["failed_links"]:
            table.add_row(
                item["url"],
                item["file"],
                str(item["line"]),
                item["error"] or str(item["status_code"]),
            )

        console.print(table)

    if output is not None:
        write_results(results, output)
        console.print(f"[green]结果已写入:[/green] {output}")

    if summary["invalid"] > 0:
        raise typer.Exit(code=1)
