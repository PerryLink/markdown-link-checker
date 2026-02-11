from __future__ import annotations

import asyncio
import re
from dataclasses import dataclass
from time import perf_counter
from typing import Iterable

import aiohttp

MARKDOWN_LINK_PATTERN = re.compile(
    r"\[[^\]]+\]\((https?://[^)\s]+)\)|<(https?://[^>\s]+)>"
)


@dataclass
class LinkReference:
    url: str
    source_file: str
    line_number: int


@dataclass
class LinkStatus:
    url: str
    source_file: str
    line_number: int
    status_code: int | None
    is_valid: bool
    error_message: str | None
    response_time: float


def extract_links(content: str, file_path: str = "") -> list[LinkReference]:
    links: list[LinkReference] = []
    for line_number, line in enumerate(content.splitlines(), start=1):
        for match in MARKDOWN_LINK_PATTERN.finditer(line):
            url = match.group(1) or match.group(2)
            if not url:
                continue
            links.append(
                LinkReference(
                    url=url,
                    source_file=file_path,
                    line_number=line_number,
                )
            )
    return links


async def check_link(
    reference: LinkReference,
    session: aiohttp.ClientSession,
    timeout: int = 10,
) -> LinkStatus:
    start = perf_counter()
    request_timeout = aiohttp.ClientTimeout(total=timeout)

    try:
        async with session.head(
            reference.url,
            timeout=request_timeout,
            allow_redirects=True,
        ) as response:
            elapsed = perf_counter() - start
            is_valid = 200 <= response.status < 400
            return LinkStatus(
                url=reference.url,
                source_file=reference.source_file,
                line_number=reference.line_number,
                status_code=response.status,
                is_valid=is_valid,
                error_message=None if is_valid else f"HTTP {response.status}",
                response_time=elapsed,
            )
    except asyncio.TimeoutError:
        return LinkStatus(
            url=reference.url,
            source_file=reference.source_file,
            line_number=reference.line_number,
            status_code=None,
            is_valid=False,
            error_message="Timeout",
            response_time=perf_counter() - start,
        )
    except aiohttp.ClientError as exc:
        return LinkStatus(
            url=reference.url,
            source_file=reference.source_file,
            line_number=reference.line_number,
            status_code=None,
            is_valid=False,
            error_message=str(exc) or exc.__class__.__name__,
            response_time=perf_counter() - start,
        )


async def check_links_batch(
    references: Iterable[LinkReference],
    concurrency: int = 10,
    timeout: int = 10,
) -> list[LinkStatus]:
    items = list(references)
    semaphore = asyncio.Semaphore(concurrency)
    connector = aiohttp.TCPConnector(limit=concurrency)

    async with aiohttp.ClientSession(connector=connector) as session:
        async def run_check(reference: LinkReference) -> LinkStatus:
            async with semaphore:
                return await check_link(reference, session=session, timeout=timeout)

        tasks = [run_check(reference) for reference in items]
        return await asyncio.gather(*tasks)
