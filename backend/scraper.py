import requests
from bs4 import BeautifulSoup

def fetch_website_content():

    url = "https://saintellectsolutions.com/"

    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/124.0.0.0 Safari/537.36"
        )
    }

    try:

        response = requests.get(
            url,
            headers=headers,
            timeout=10
        )

        soup = BeautifulSoup(
            response.text,
            "html.parser"
        )

        # Remove unwanted tags

        for tag in soup(["script", "style"]):
            tag.decompose()

        text = soup.get_text(separator=" ")

        clean_text = " ".join(text.split())

        return clean_text[:12000]

    except Exception as e:

        return f"Website scraping error: {str(e)}"