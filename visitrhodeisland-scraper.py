import requests
import json
from datetime import datetime, timedelta
from typing import List, Dict
from mysql_connector import insert_to_database
from fetch_token import fetch_token


BASE_URL = "https://www.visitrhodeisland.com"
API_URL = f"{BASE_URL}/includes/rest_v2/plugins_events_events_by_date/find/"

TOKEN = fetch_token()

HEADERS = {
    "User-Agent": "Mozilla/5.0",
    "Accept": "application/json"
}


def build_payload(days_ahead: int = 7, limit: int = 20, skip: int = 0) -> dict:
    """
    Build dynamic date filter payload.
    """

    start_date = datetime.now()
    end_date = start_date + timedelta(days=days_ahead)

    payload = {
        "filter": {
            "dates.eventDate": {
                "$gte": {"$date": start_date.isoformat()},
                "$lte": {"$date": end_date.isoformat()}
            }
        },
        "options": {
            "skip": skip,
            "limit": limit,
            "sort": {"date": 1}
        }
    }

    return payload


def fetch_visitrhodeisland_events(days_ahead: int = 7) -> List[Dict]:
    payload = build_payload(days_ahead=days_ahead)

    params = {
        "json": json.dumps(payload),
        "token": TOKEN
    }

    response = requests.get(API_URL, headers=HEADERS, params=params, timeout=15)
    response.raise_for_status()

    data = response.json()

    events: List[Dict] = []

    for item in data.get("docs", []):

        title = item.get("title", "").strip()
        start_date = item.get("startDate", "")
        end_date = item.get("endDate", "")
        city = item.get("city", "")
        admission = item.get("admission", "")
        url = item.get("url", "")

        event = {
            "source": "Visit Rhode Island",
            "title": title,
            "start_date": start_date,
            "end_date": end_date,
            "city": city,
            "admission": admission,
            "link": f"{BASE_URL}{url}" if url else ""
        }

        events.append(event)

    return events


if __name__ == "__main__":
    events = fetch_visitrhodeisland_events(days_ahead=7)

    print(f"Found {len(events)} events\n")
    #change password
    insert_to_database(events=events, password="2611", host="localhost", user="root", database="visitrhodeisland")
    # for e in events[:10]:
    #     print(e)
