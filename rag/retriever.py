import numpy as np
from rag.embeddings import generate_embeddings


def retrieve_chunks(question, chunks, index, top_k=5):

    question_embedding = generate_embeddings(
        [question]
    )

    question_embedding = np.asarray(
        question_embedding, dtype="float32"
    )

    scores, indices = index.search(
        question_embedding,
        min(top_k, index.ntotal)
    )

    results = []

    for score, idx in zip(scores[0], indices[0]):

        if idx == -1:
            continue

        results.append({
            "text": chunks[idx]["text"],
            "page": chunks[idx]["page"],
            "chunk_id": chunks[idx]["chunk_id"],
            "score": float(score)
        })

    return results