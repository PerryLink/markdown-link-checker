from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from markdown_link_checker.core import LinkStatus

MARKDOWN_SUFFIXES = {".md", ".markdown"}


def find_markdown_files(path: Path, recursive: bool = False) -> list[Path]:
    if not path.exists():
        return []

    if path.is_file():
        return [path] if path.suffix.lower() in MARKDOWN_SUFFIXES else []

    pattern = "**/*" if recursive else "*"
    files = [
        file_path
        for file_path in path.glob(pattern)
        if file_path.is_file() and file_path.suffix.lower() in MARKDOWN_SUFFIXES
    ]
    return sorted(
        files,
        key=lambda file_path: (
            len(file_path.relative_to(path).parts),
            str(file_path.relative_to(path)).lower(),
        ),
    )


def format_result(result: LinkStatus) -> dict[str, Any]:
    return {
        "url": result.url,
        "file": result.source_file,
        "line": result.line_number,
        "status_code": result.status_code,
        "is_valid": result.is_valid,
        "error": result.error_message,
        "response_time": round(result.response_time, 3),
    }


def summarize_results(results: list[LinkStatus]) -> dict[str, Any]:
    total = len(results)
    valid = sum(result.is_valid for result in results)
    invalid = total - valid
    by_status: dict[str, int] = {}

    for result in results:
        key = str(result.status_code) if result.status_code is not None else "error"
        by_status[key] = by_status.get(key, 0) + 1

    failed_links = [format_result(result) for result in results if not result.is_valid]

    return {
        "total": total,
        "valid": valid,
        "invalid": invalid,
        "by_status": by_status,
        "failed_links": failed_links,
        "results": [format_result(result) for result in results],
    }


def write_results(results: list[LinkStatus], output_path: Path) -> None:
    summary = summarize_results(results)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    if output_path.suffix.lower() == ".json":
        output_path.write_text(
            json.dumps(summary, indent=2, ensure_ascii=False),
            encoding="utf-8",
        )
        return

    lines = [
        f"Total: {summary['total']}",
        f"Valid: {summary['valid']}",
        f"Invalid: {summary['invalid']}",
        "",
    ]

    for item in summary["results"]:
        lines.extend(
            [
                f"- {item['url']}",
                f"  file: {item['file']}:{item['line']}",
                f"  status: {item['status_code']}",
                f"  valid: {item['is_valid']}",
                f"  error: {item['error']}",
                "",
            ]
        )

    output_path.write_text("\n".join(lines), encoding="utf-8")
