import os
import requests
from dotenv import load_dotenv

load_dotenv()


def search_ieee(topic, max_results=5):

    url = "https://ieeexploreapi.ieee.org/api/v1/search/articles"

    params = {
        "apikey": os.getenv("IEEE_API_KEY"),
        "querytext": topic,
        "max_records": max_results,
        "format": "json"
    }

    response = requests.get(url, params=params, timeout=30)
    response.raise_for_status()

    data = response.json()

    papers = []

    for article in data.get("articles", []):

        papers.append({
            "title": article.get("title", ""),
            "authors": [
                author.get("full_name", "")
                for author in article.get(
                    "authors", {}
                ).get("authors", [])
            ],
            "abstract": article.get("abstract", ""),
            "url": article.get("abstract_url", ""),
            "pdf_url": article.get("pdf_url", ""),
            "doi": article.get("doi", ""),
            "source": "IEEE"
        })

    return papers