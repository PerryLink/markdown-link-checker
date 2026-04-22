from pathlib import Path

from typer.testing import CliRunner

from markdown_link_checker import cli
from markdown_link_checker.core import LinkReference, LinkStatus

runner = CliRunner()


def test_cli_reports_success_for_valid_links(monkeypatch, tmp_path: Path):
    markdown_file = tmp_path / "README.md"
    markdown_file.write_text("[Python](https://python.org)", encoding="utf-8")

    async def fake_batch(references, concurrency, timeout):
        return [
            LinkStatus(
                url=references[0].url,
                source_file=references[0].source_file,
                line_number=references[0].line_number,
                status_code=200,
                is_valid=True,
                error_message=None,
                response_time=0.01,
            )
        ]

    monkeypatch.setattr(cli, "check_links_batch", fake_batch)
    result = runner.invoke(cli.app, [str(markdown_file)])

    assert result.exit_code == 0
    assert "有效链接" in result.stdout
    assert "失效链接" in result.stdout


def test_cli_writes_output_file(monkeypatch, tmp_path: Path):
    markdown_file = tmp_path / "README.md"
    output_file = tmp_path / "result.json"
    markdown_file.write_text("[Broken](https://broken.example)", encoding="utf-8")

    async def fake_batch(references, concurrency, timeout):
        return [
            LinkStatus(
                url=references[0].url,
                source_file=references[0].source_file,
                line_number=references[0].line_number,
                status_code=404,
                is_valid=False,
                error_message="HTTP 404",
                response_time=0.01,
            )
        ]

    monkeypatch.setattr(cli, "check_links_batch", fake_batch)
    result = runner.invoke(cli.app, [str(markdown_file), "-o", str(output_file)])

    assert result.exit_code == 1
    assert output_file.exists()
    assert "结果已写入" in result.stdout


def test_cli_handles_directory_without_markdown_files(tmp_path: Path):
    docs_dir = tmp_path / "docs"
    docs_dir.mkdir()
    (docs_dir / "note.txt").write_text("hello", encoding="utf-8")

    result = runner.invoke(cli.app, [str(docs_dir)])

    assert result.exit_code == 0
    assert "未找到 Markdown 文件" in result.stdout
