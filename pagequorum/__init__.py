"""pagequorum: accurate web-page extraction for RAG.

    import pagequorum as pq

    doc = pq.scrape("https://example.com/article")
    print(doc.markdown)
    for chunk in doc.chunks(max_tokens=512):
        print(chunk.heading_path, chunk.citation_url)
"""

__version__ = "0.1.0"

import warnings  # noqa: E402

with warnings.catch_warnings():
    # trafilatura looks for urllib3's optional SOCKS support when it loads, and urllib3
    # warns when PySocks is missing. pagequorum fetches with httpx, never through
    # trafilatura's downloader, so the warning would only be noise on every run.
    warnings.filterwarnings("ignore", message="SOCKS support in urllib3")
    import trafilatura  # noqa: E402, F401

from .crawl import CrawlEvent, crawl  # noqa: E402
from .extract import ExtractOptions, explain, extract, extract_explained  # noqa: E402
from .fetch import Fetcher, FetchResult  # noqa: E402
from .models import Chunk, Document  # noqa: E402
from .scrape import ScrapeError, scrape, scrape_explained  # noqa: E402

__all__ = [
    "Chunk", "CrawlEvent", "Document", "ExtractOptions", "FetchResult", "Fetcher",
    "ScrapeError", "crawl", "explain", "extract", "extract_explained", "scrape", "scrape_explained",
    "__version__",
]
