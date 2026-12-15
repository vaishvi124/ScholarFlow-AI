from sentence_transformers import CrossEncoder
from functools import lru_cache


@lru_cache(maxsize=1)
def get_model():
    return CrossEncoder(
        "cross-encoder/ms-marco-MiniLM-L-6-v2"
    )


def rerank_chunks(question, chunks, top_k=5):

    if not chunks:
        return []

    pairs = [
        (question, chunk["text"])
        for chunk in chunks
    ]

    scores = get_model().predict(pairs)

    ranked_chunks = []

    for chunk, score in zip(chunks, scores):

        ranked_chunks.append({
            **chunk,
            "rerank_score": float(score)
        })

    ranked_chunks.sort(
        key=lambda x: x["rerank_score"],
        reverse=True
    )

    return ranked_chunks[:top_k]