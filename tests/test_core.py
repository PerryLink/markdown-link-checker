from pathlib import Path

import aiohttp
import pytest

from markdown_link_checker.core import (
    LinkReference,
    LinkStatus,
    check_link,
    check_links_batch,
    extract_links,
)
from markdown_link_checker.utils import find_markdown_files, summarize_results


class FakeResponse:
    def __init__(self, status: int):
        self.status = status

    async def __aenter__(self):
        return self

    async def __aexit__(self, exc_type, exc, tb):
        return None


class FakeSession:
    def __init__(self, statuses=None, error=None):
        self.statuses = statuses or {}
        self.error = error

    def head(self, url, timeout=None, allow_redirects=True):
        if self.error is not None:
            raise self.error
        return FakeResponse(self.statuses[url])


def test_extract_links_supports_markdown_and_angle_brackets():
    content = """# Demo
[Google](https://google.com)
Text <https://example.com>
[Local](./docs/guide.md)
"""
    links = extract_links(content, "README.md")

    assert [(item.url, item.line_number) for item in links] == [
        ("https://google.com", 2),
        ("https://example.com", 3),
    ]


@pytest.mark.asyncio
async def test_check_link_marks_successful_response_valid():
    reference = LinkReference("https://example.com", "README.md", 2)
    session = FakeSession(statuses={"https://example.com": 200})

    result = await check_link(reference, session=session, timeout=1)

    assert result.is_valid is True
    assert result.status_code == 200
    assert result.error_message is None


@pytest.mark.asyncio
async def test_check_link_handles_client_error():
    reference = LinkReference("https://example.com", "README.md", 2)
    session = FakeSession(error=aiohttp.ClientError("boom"))

    result = await check_link(reference, session=session, timeout=1)

    assert result.is_valid is False
    assert result.status_code is None
    assert result.error_message == "boom"


@pytest.mark.asyncio
async def test_check_links_batch_runs_multiple_checks():
    references = [
        LinkReference("https://one.example", "a.md", 1),
        LinkReference("https://two.example", "b.md", 2),
    ]

    async def fake_check_link(reference, session, timeout):
        return LinkStatus(
            url=reference.url,
            source_file=reference.source_file,
            line_number=reference.line_number,
            status_code=200,
            is_valid=True,
            error_message=None,
            response_time=0.01,
        )

    monkeypatch = pytest.MonkeyPatch()
    monkeypatch.setattr("markdown_link_checker.core.check_link", fake_check_link)
    try:
        results = await check_links_batch(references, concurrency=2, timeout=1)
    finally:
        monkeypatch.undo()

    assert [result.url for result in results] == [
        "https://one.example",
        "https://two.example",
    ]


def test_find_markdown_files_supports_directory_and_recursive(tmp_path: Path):
    root = tmp_path / "docs"
    root.mkdir()
    nested = root / "nested"
    nested.mkdir()
    (root / "README.md").write_text("# root", encoding="utf-8")
    (nested / "guide.markdown").write_text("# nested", encoding="utf-8")
    (root / "note.txt").write_text("ignore", encoding="utf-8")

    top_level = find_markdown_files(root, recursive=False)
    recursive = find_markdown_files(root, recursive=True)

    assert [path.name for path in top_level] == ["README.md"]
    assert [path.name for path in recursive] == ["README.md", "guide.markdown"]


def test_summarize_results_returns_counts():
    results = [
        LinkStatus("https://ok.example", "a.md", 1, 200, True, None, 0.1),
        LinkStatus("https://bad.example", "a.md", 2, 404, False, "HTTP 404", 0.2),
    ]

    summary = summarize_results(results)

    assert summary["total"] == 2
    assert summary["valid"] == 1
    assert summary["invalid"] == 1
    assert summary["by_status"] == {"200": 1, "404": 1}
    assert summary["failed_links"][0]["url"] == "https://bad.example"
