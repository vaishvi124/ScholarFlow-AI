from concurrent.futures import ThreadPoolExecutor
from functools import lru_cache
import time

from tools.paper_search import search_papers
from tools.semantic_search import search_semantic

SEMANTIC_ENABLED = True


def safe_search(function, topic):

    start = time.perf_counter()

    try:
        papers = function(topic)
        return papers

    except Exception:
        print("Research source unavailable.")
        return []

    finally:
        elapsed = time.perf_counter() - start
        print(f"{function.__name__}: {elapsed:.2f} seconds")


@lru_cache(maxsize=100)
def cached_search(topic):

    sources = [search_papers]

    if SEMANTIC_ENABLED:
        sources.append(search_semantic)

    with ThreadPoolExecutor(max_workers=2) as executor:

        results = list(
            executor.map(
                lambda source: safe_search(source, topic),
                sources
            )
        )

    unique_papers = []
    seen_titles = set()

    for papers in results:
        for paper in papers:

            title = paper["title"].lower().strip()

            if title not in seen_titles:
                unique_papers.append(paper)
                seen_titles.add(title)

    return unique_papers


def research_agent(topic):

    return cached_search(topic.lower().strip())