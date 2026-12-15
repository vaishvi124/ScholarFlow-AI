import requests


def search_semantic(topic, max_results=10):

    url = "https://api.semanticscholar.org/graph/v1/paper/search"

    params = {
        "query": topic,
        "limit": max_results,
        "openAccessPdf": "",
        "fields": (
            "title,authors,abstract,url,"
            "externalIds,openAccessPdf,year"
        )
    }

    try:
        response = requests.get(
            url, params=params, timeout=10
        )

        response.raise_for_status()
        data = response.json()

    except requests.RequestException:
        print("Semantic Scholar temporarily unavailable.")
        return []

    papers = []

    for result in data.get("data", []):

        pdf = result.get("openAccessPdf") or {}
        ids = result.get("externalIds") or {}

        if not pdf.get("url"):
            continue

        papers.append({
            "title": result["title"],
            "authors": [
                a["name"]
                for a in result.get("authors", [])
            ],
            "abstract": result.get("abstract") or "",
            "url": result.get("url"),
            "pdf_url": pdf.get("url"),
            "doi": ids.get("DOI"),
            "year": result.get("year"),
            "source": "Semantic Scholar"
        })

    return papers