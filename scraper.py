import requests
from bs4 import BeautifulSoup

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
}

def fetch_site(domain):
    url = f"https://{domain}"
    try:
        response = requests.get(url, headers=HEADERS, timeout=10)
        soup = BeautifulSoup(response.text, "html.parser")
        return {
            "url": url,
            "status": response.status_code,
            "html": response.text,
            "soup": soup,
            "headers": dict(response.headers),
        }
    except Exception as e:
        return {"url": url, "error": str(e)}