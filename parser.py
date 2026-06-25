import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

def fetch_page(url):
    try:
        response = requests.get(url, timeout=5, headers={"User-Agent": "MiniSearchEngineBot/1.0"})

        if response.status_code != 200:
            return None

        return response.text

    except Exception:
        return None


def extract_links(base_url, html):

    soup = BeautifulSoup(html, "html.parser")

    links = []

    for tag in soup.find_all("a", href=True):

        href = tag["href"].strip()

        
        if (
            href.startswith("javascript:")
            or href.startswith("#")
            or href.startswith("mailto:")
            or href.startswith("tel:")
        ):
            continue

        absolute_url = urljoin(base_url, href)

        
        if not (
            absolute_url.startswith("http://")
            or absolute_url.startswith("https://")
        ):
            continue

        links.append(absolute_url)

    return links


def extract_text(html):

    soup = BeautifulSoup(html, "html.parser")

    text = soup.get_text(separator=" ")

    text = " ".join(text.split())
