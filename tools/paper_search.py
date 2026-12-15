import arxiv


def search_papers(topic, max_results=10):

    client = arxiv.Client()

    search = arxiv.Search(
        query=topic,
        max_results=max_results,
        sort_by=arxiv.SortCriterion.Relevance
    )

    papers = []

    for result in client.results(search):

        papers.append({
            "title": result.title,
            "authors": [
                author.name for author in result.authors
            ],
            "abstract": result.summary,
            "url": result.entry_id,
            "pdf_url": result.pdf_url,
            "doi": result.doi,
            "source": "arXiv"
        })

    return papers