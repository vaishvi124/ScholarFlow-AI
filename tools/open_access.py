import os
import requests
from dotenv import load_dotenv

load_dotenv()


def find_open_access(doi):

    if not doi:
        return None

    url = f"https://api.unpaywall.org/v2/{doi}"

    params = {
        "email": os.getenv("UNPAYWALL_EMAIL")
    }

    try:
        response = requests.get(
            url, params=params, timeout=30
        )

        response.raise_for_status()

        data = response.json()

        location = data.get("best_oa_location") or {}

        return location.get("url_for_pdf")

    except requests.RequestException:
        return None