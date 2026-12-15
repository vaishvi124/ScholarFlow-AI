import requests
from pathlib import Path
from tools.open_access import find_open_access


def download_pdf(paper):

    folder = Path("papers")
    folder.mkdir(exist_ok=True)

    filename = "".join(
        c for c in paper["title"]
        if c.isalnum() or c in " -_"
    )

    file_path = folder / (filename[:150] + ".pdf")

    if file_path.exists():
        print("PDF already downloaded.")
        return str(file_path)

    urls = []

    if paper["source"] in ["arXiv", "Semantic Scholar"]:
        if paper.get("pdf_url"):
            urls.append(paper["pdf_url"])

    print("Searching for an open-access PDF...")

    open_url = find_open_access(paper.get("doi"))

    if open_url and open_url not in urls:
        urls.append(open_url)

    for url in urls:

        try:
            response = requests.get(url, timeout=60)
            response.raise_for_status()

            if response.content.startswith(b"%PDF-"):

                file_path.write_bytes(response.content)

                print("PDF downloaded successfully.")

                return str(file_path)

        except requests.RequestException:
            continue

    print("No accessible PDF found.")

    return None