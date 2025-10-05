import sys
import requests
from bs4 import BeautifulSoup

def get_title(url: str) -> str:
    r = requests.get(url, timeout=10)
    r.raise_for_status()
    soup = BeautifulSoup(r.text, "html.parser")
    title = soup.title.string.strip() if soup.title else ""
    return title

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python scrapetitle.py <url>")
        sys.exit(1)
    try:
        print(get_title(sys.argv[1]))
    except Exception as e:
        print("Error:", e)
        sys.exit(2)
