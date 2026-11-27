from urllib.parse import urlparse
import requests
import trafilatura

def fetch_article(url: str) -> str:
    parsed = urlparse(url)
    if parsed.scheme not in ("http", "https") or not parsed.netloc:
        raise ValueError("Enter a valid http/https article URL.")
    downloaded = trafilatura.fetch_url(url)
    if downloaded:
        text = trafilatura.extract(downloaded, include_comments=False, include_tables=False)
        if text and len(text.split()) > 30:
            return text
    # Fallback: request the page and extract visible text with BeautifulSoup.
    from bs4 import BeautifulSoup
    response = requests.get(url, timeout=15, headers={"User-Agent": "Mozilla/5.0 BrieflyAI/1.0"})
    response.raise_for_status()
    soup = BeautifulSoup(response.text, "html.parser")
    for tag in soup(["script", "style", "nav", "footer", "header", "aside"]):
        tag.decompose()
    text = " ".join(soup.stripped_strings)
    if len(text.split()) < 30:
        raise ValueError("The page did not contain enough readable article text. Try pasting the article.")
    return text
