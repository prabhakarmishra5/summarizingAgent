import os

import requests
from bs4 import BeautifulSoup
from dotenv import load_dotenv
from langchain.tools import tool

load_dotenv()


SERPER_API_KEY = os.getenv("SERPER_API_KEY")

SERPER_URL = "https://google.serper.dev/search"


@tool
def search_and_fetch_webpage(query: str) -> str:
    """Search the web using Serper and return the content of the most relevant webpage."""

    if not SERPER_API_KEY:
        return "SERPER_API_KEY is not configured."

    # ---------------------------------------------------------
    # 1. Search Google using Serper
    # ---------------------------------------------------------

    headers = {
        "X-API-KEY": SERPER_API_KEY,
        "Content-Type": "application/json",
    }

    payload = {
        "q": query,
        "num": 5,
    }

    response = requests.post(
        SERPER_URL,
        headers=headers,
        json=payload,
        timeout=30,
    )

    response.raise_for_status()

    search_results = response.json()

    organic_results = search_results.get("organic", [])

    if not organic_results:
        return f"No search results found for: {query}"

    # ---------------------------------------------------------
    # 2. Get the first result URL
    # ---------------------------------------------------------

    url = organic_results[0].get("link")

    if not url:
        return "Search result did not contain a URL."

    # ---------------------------------------------------------
    # 3. Fetch the webpage
    # ---------------------------------------------------------

    page_response = requests.get(
        url,
        headers={
            "User-Agent": (
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 "
                "Chrome/151.0.0.0 Safari/537.36"
            )
        },
        timeout=30,
    )

    page_response.raise_for_status()

    # ---------------------------------------------------------
    # 4. Extract readable text
    # ---------------------------------------------------------

    soup = BeautifulSoup(
        page_response.text,
        "html.parser",
    )

    # Remove elements that usually don't contain useful content
    for element in soup(
        ["script", "style", "nav", "footer", "header", "noscript"]
    ):
        element.decompose()

    text = soup.get_text(
        separator=" ",
        strip=True,
    )

    # ---------------------------------------------------------
    # 5. Limit returned content
    # ---------------------------------------------------------

    max_characters = 15000

    text = text[:max_characters]

    return (
        f"Source URL: {url}\n\n"
        f"Page Content:\n{text}"
    )