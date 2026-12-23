"""Fetch a webpage and extract its main readable text."""

from dataclasses import dataclass
from urllib.parse import urlparse

import requests
from bs4 import BeautifulSoup


@dataclass
class WebsiteContent:
    """The useful text extracted from a single webpage."""

    url: str
    title: str
    text: str


def validate_url(url: str) -> None:
    """Check that the input is an absolute HTTP or HTTPS URL."""
    parsed = urlparse(url)

    if parsed.scheme not in {"http", "https"}:
        raise ValueError("URL must start with http:// or https://.")

    if not parsed.netloc:
        raise ValueError("Please provide a valid website URL.")


def extract_website_content(html: str, url: str) -> WebsiteContent:
    """Extract a page title and readable text from an HTML string."""
    soup = BeautifulSoup(html, "html.parser")

    # Remove elements that usually do not contain useful page content.
    for element in soup(
        ["script", "style", "noscript", "svg", "nav", "footer", "header"]
    ):
        element.decompose()

    title = soup.title.get_text(" ", strip=True) if soup.title else "Untitled page"

    main_content = soup.find("main") or soup.find("article") or soup.body or soup
    text = " ".join(main_content.stripped_strings)

    if not text:
        raise ValueError("No readable text was found on this webpage.")

    return WebsiteContent(url=url, title=title, text=text)


def fetch_website(url: str, timeout: int = 15) -> WebsiteContent:
    """Download one webpage and extract its readable content."""
    validate_url(url)

    headers = {
        "User-Agent": "EducationalBrochureGenerator/0.1 (learning project)"
    }

    response = requests.get(url, headers=headers, timeout=timeout)
    response.raise_for_status()

    content_type = response.headers.get("Content-Type", "")
    if "text/html" not in content_type.lower():
        raise ValueError("The supplied URL did not return an HTML webpage.")

    return extract_website_content(response.text, url)
