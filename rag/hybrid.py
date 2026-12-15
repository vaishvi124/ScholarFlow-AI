import re
from rank_bm25 import BM25Okapi
from rag.retriever import retrieve_chunks


def tokenize(text):

    return re.findall(r"\w+", text.lower())


class HybridRetriever:

    def __init__(self, chunks, index):

        self.chunks = chunks
        self.index = index

        corpus = [
            tokenize(chunk["text"])
            for chunk in chunks
        ]

        self.bm25 = BM25Okapi(corpus)

    def search(self, question, top_k=5):

        semantic_results = retrieve_chunks(
            question,
            self.chunks,
            self.index,
            top_k=10
        )

        keyword_scores = self.bm25.get_scores(
            tokenize(question)
        )

        keyword_indices = sorted(
            range(len(keyword_scores)),
            key=lambda i: keyword_scores[i],
            reverse=True
        )[:10]

        scores = {}

        # Semantic ranking
        for rank, result in enumerate(
            semantic_results, start=1
        ):

            chunk_id = result["chunk_id"]

            scores[chunk_id] = (
                scores.get(chunk_id, 0)
                + 1 / (60 + rank)
            )

        # Keyword ranking
        for rank, idx in enumerate(
            keyword_indices, start=1
        ):

            chunk_id = self.chunks[idx]["chunk_id"]

            scores[chunk_id] = (
                scores.get(chunk_id, 0)
                + 1 / (60 + rank)
            )

        ranked_ids = sorted(
            scores,
            key=scores.get,
            reverse=True
        )[:top_k]

        chunk_map = {
            chunk["chunk_id"]: chunk
            for chunk in self.chunks
        }

        return [
            {
                **chunk_map[chunk_id],
                "score": scores[chunk_id]
            }
            for chunk_id in ranked_ids
        ]