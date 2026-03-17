import requests

TOKEN_URL = "https://www.visitrhodeisland.com/plugins/core/get_simple_token/"

def fetch_token()-> str:
    """
    Fetches the current token from visitrhodeisland.com to use it for scraping events.

    Returns:
        str: Current token
    """
    HEADERS = {
        "User-Agent": "Mozilla/5.0",
               }

    response = requests.get(TOKEN_URL, headers=HEADERS, timeout=15)
    response.raise_for_status()
    return response.text

fetch_token()